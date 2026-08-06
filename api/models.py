"""Pydantic models for API"""
from pydantic import BaseModel
from typing import Optional, List


class ClaimRequest(BaseModel):
    """Request model for claim analysis"""

    claim_id: str
    claimant_name: str
    claim_amount: float
    claim_type: str = "AUTO"
    service_provider: str
    provider_address: str
    doctor_name: Optional[str] = None
    adjuster_id: str


class ClaimResponse(BaseModel):
    """Response model for claim analysis"""

    claim_id: str
    fraud_risk: float
    fraud_ring_detected: bool
    ring_size: int
    related_claims: List[str]
    leakage_amount: float
    recommendation: str
    explanation: Optional[str] = None


class InvestigationRequest(BaseModel):
    """Request to start investigation"""

    claim_id: str
    include_related_claims: bool = True


class InvestigationMessage(BaseModel):
    """Investigation chat message"""

    question: str
    session_id: str


class ChatRequest(BaseModel):
    """Chat message request"""

    message: str
    session_id: Optional[str] = None


class ChatResponse(BaseModel):
    """Chat message response"""

    session_id: str
    response: str
    message: str


class AnalyzeTextRequest(BaseModel):
    """Request for raw text analysis"""
    
    text: str


class AnalyzeTextResponse(BaseModel):
    """Response for raw text analysis"""
    
    extracted_entities: dict
    fraud_risk_score: float
    risk_category: str
    explanation: str
    claim_id: Optional[str] = None


class HealthResponse(BaseModel):
    """Health check response"""

    status: str
    version: str
    models_loaded: bool
