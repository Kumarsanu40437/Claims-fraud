"""FastAPI main application"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uuid

from src.orchestration import FraudDetectionPipeline
from src.layer5_agent import InvestigationAgent
from src import config
from api.models import ClaimRequest, ClaimResponse, InvestigationRequest, HealthResponse

app = FastAPI(
    title="Insurance Fraud Detection System",
    description="ML-powered fraud detection with explainability",
    version="1.0.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global pipeline
pipeline = FraudDetectionPipeline()
investigation_sessions = {}


@app.on_event("startup")
async def startup_event():
    """Initialize pipeline on startup"""
    try:
        pipeline.initialize()
        print("✓ Fraud Detection Pipeline initialized")
    except Exception as e:
        print(f"⚠ Pipeline initialization warning: {e}")


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        models_loaded=pipeline.gnn_model is not None,
    )


@app.post("/fraud-detection/analyze", response_model=ClaimResponse)
async def analyze_claim(claim: ClaimRequest):
    """Analyze a claim for fraud"""
    try:
        # Add to temporary dataframe if not in original data
        result = pipeline.detect_fraud(claim.claim_id)
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        return ClaimResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/fraud-detection/statistics")
async def get_statistics():
    """Get fraud detection statistics"""
    try:
        stats = pipeline.get_fraud_statistics()
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/investigation/start")
async def start_investigation(request: InvestigationRequest):
    """Start investigation for a claim"""
    try:
        session_id = str(uuid.uuid4())

        # Get claim data
        claim_row = pipeline.df[pipeline.df["claim_id"] == request.claim_id]
        if claim_row.empty:
            raise HTTPException(status_code=404, detail=f"Claim {request.claim_id} not found")

        claim_data = claim_row.iloc[0].to_dict()

        # Add fraud detection results
        fraud_result = pipeline.detect_fraud(request.claim_id)
        claim_data.update(fraud_result)

        # Initialize agent
        agent = InvestigationAgent()
        initial_response = agent.start_investigation(claim_data)

        investigation_sessions[session_id] = {"agent": agent, "claim_data": claim_data}

        return {
            "session_id": session_id,
            "initial_response": initial_response,
            "claim_id": request.claim_id,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/investigation/{session_id}/ask")
async def ask_investigator(session_id: str, message: str):
    """Ask investigator a question"""
    if session_id not in investigation_sessions:
        raise HTTPException(status_code=404, detail=f"Session {session_id} not found")

    try:
        agent = investigation_sessions[session_id]["agent"]
        response = agent.ask_investigator(message)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/investigation/{session_id}/report")
async def get_investigation_report(session_id: str):
    """Get investigation report"""
    if session_id not in investigation_sessions:
        raise HTTPException(status_code=404, detail=f"Session {session_id} not found")

    try:
        agent = investigation_sessions[session_id]["agent"]
        report = agent.generate_investigation_report()
        return {"report": report}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/investigation/{session_id}/history")
async def get_conversation_history(session_id: str):
    """Get conversation history"""
    if session_id not in investigation_sessions:
        raise HTTPException(status_code=404, detail=f"Session {session_id} not found")

    agent = investigation_sessions[session_id]["agent"]
    history = agent.get_conversation_history()
    return {"history": history}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host=config.API_HOST, port=config.API_PORT)
