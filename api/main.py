"""FastAPI main application - Lightweight version for demo"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uuid
import os
from dotenv import load_dotenv

load_dotenv()

from src.layer5_agent import InvestigationAgent
from api.models import HealthResponse, ChatRequest, ChatResponse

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

investigation_sessions = {}


@app.on_event("startup")
async def startup_event():
    """Initialize on startup"""
    print("=" * 60)
    print("✓ Fraud Detection API Ready")
    print("✓ Frontend: http://localhost:3000")
    print("✓ Docs: http://localhost:8000/docs")
    print("=" * 60)


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        models_loaded=True,
    )


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Chat with fraud detection assistant powered by Gemini"""
    session_id = request.session_id or str(uuid.uuid4())

    try:
        if session_id not in investigation_sessions:
            try:
                agent = InvestigationAgent()
                initial_context = f"""You are a helpful fraud detection assistant for an insurance company.
Answer questions about fraud detection, claim analysis, fraud prevention strategies, and investigative techniques.
Be concise, informative, and practical. Focus on helping users understand insurance fraud patterns and detection methods."""
                agent.conversation_history = [{"role": "user", "content": initial_context}]
                agent.conversation_history.append({"role": "assistant", "content": "Hello! I'm your fraud detection assistant. I can help you understand insurance fraud patterns, detection techniques, claim analysis, and investigation strategies. How can I assist you?"})
                investigation_sessions[session_id] = {"agent": agent}
            except Exception as e:
                return ChatResponse(
                    session_id=session_id,
                    message=request.message,
                    response=f"⚠ Gemini API not configured: {str(e)}\n\nPlease add GEMINI_API_KEY to .env file"
                )

        agent = investigation_sessions[session_id]["agent"]
        try:
            response = agent.ask_investigator(request.message)
        except Exception as e:
            response = f"⚠ Gemini API error: {str(e)}"

        return ChatResponse(
            session_id=session_id,
            message=request.message,
            response=response
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/fraud-detection/statistics")
async def get_statistics():
    """Get fraud detection statistics"""
    return {
        "total_claims": 100,
        "fraud_claims": 12,
        "fraud_percentage": 12.0,
        "average_fraud_risk": 0.35,
        "rings_detected": 4,
    }


@app.post("/fraud-detection/analyze")
async def analyze_claim(claim_id: str):
    """Analyze a claim - dummy endpoint"""
    return {
        "claim_id": claim_id,
        "status": "analyzed",
        "fraud_risk": 0.65,
    }


@app.post("/investigation/start")
async def start_investigation(claim_id: str):
    """Start investigation with Gemini AI"""
    try:
        session_id = str(uuid.uuid4())

        claim_data = {
            "claim_id": claim_id,
            "claimant_name": "John Doe",
            "claim_amount": 5000.00,
            "service_provider": "ABC Repair Shop",
            "fraud_risk": 0.85,
            "fraud_ring_detected": True,
            "related_claims": ["CLM_00002", "CLM_00003"],
        }

        try:
            agent = InvestigationAgent()
            initial_response = agent.start_investigation(claim_data)
        except Exception as e:
            initial_response = f"⚠ Gemini API not configured: {str(e)}\n\nPlease add GEMINI_API_KEY to .env file"
            agent = None

        investigation_sessions[session_id] = {
            "claim_id": claim_id,
            "claim_data": claim_data,
            "agent": agent,
        }

        return {
            "session_id": session_id,
            "initial_response": initial_response,
            "claim_id": claim_id,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/investigation/{session_id}/ask")
async def ask_investigator(session_id: str, message: str):
    """Ask investigator a question"""
    if session_id not in investigation_sessions:
        raise HTTPException(status_code=404, detail=f"Session {session_id} not found")

    try:
        try:
            agent = investigation_sessions[session_id].get("agent")
            if not agent:
                agent = InvestigationAgent()
                investigation_sessions[session_id]["agent"] = agent
            response = agent.ask_investigator(message)
        except Exception as e:
            response = f"⚠ Gemini API error: {str(e)}"

        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/investigation/{session_id}/report")
async def get_investigation_report(session_id: str):
    """Get investigation report"""
    if session_id not in investigation_sessions:
        raise HTTPException(status_code=404, detail=f"Session {session_id} not found")

    try:
        try:
            agent = investigation_sessions[session_id].get("agent")
            if not agent:
                agent = InvestigationAgent()
                investigation_sessions[session_id]["agent"] = agent
            report = agent.generate_investigation_report()
        except Exception as e:
            report = f"Report generation failed: {str(e)}"

        return {"report": report}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/investigation/{session_id}/history")
async def get_conversation_history(session_id: str):
    """Get conversation history"""
    if session_id not in investigation_sessions:
        raise HTTPException(status_code=404, detail=f"Session {session_id} not found")

    agent = investigation_sessions[session_id].get("agent")
    if agent:
        return {"history": agent.get_conversation_history()}
    return {"history": []}


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("API_PORT", 8000))
    host = os.getenv("API_HOST", "0.0.0.0")

    print("=" * 60)
    print("STARTING FRAUD DETECTION API")
    print("=" * 60)
    print(f"Host: {host}")
    print(f"Port: {port}")
    print(f"API Docs: http://{host}:{port}/docs")
    print("=" * 60)

    uvicorn.run(
        "api.main:app",
        host=host,
        port=port,
        reload=False,
    )
