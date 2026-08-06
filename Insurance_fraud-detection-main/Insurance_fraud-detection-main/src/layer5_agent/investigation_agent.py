"""Claude LLM-based investigation agent for fraud claims"""
import json
from typing import Optional
from src import config

try:
    from anthropic import Anthropic
except ImportError:
    Anthropic = None


class InvestigationAgent:
    """Claude agent for interactive claim investigation"""

    def __init__(self, api_key: Optional[str] = None):
        if Anthropic is None:
            raise ImportError("anthropic package not installed. Install with: pip install anthropic")

        self.api_key = api_key or config.ANTHROPIC_API_KEY
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not set in .env or constructor")

        self.client = Anthropic()
        self.conversation_history = []
        self.investigation_data = {}

    def start_investigation(self, claim_data: dict) -> str:
        """Start investigation for a claim"""
        self.investigation_data = claim_data
        self.conversation_history = []

        system_prompt = """You are an expert fraud investigator for an insurance company.
You analyze claims to detect organized fraud rings and suspicious patterns.
You have access to claim details, network relationships, and ML predictions.
Your goal is to provide investigative insights and recommendations.
Be analytical, thorough, and suspicious of patterns that suggest fraud.
Provide clear reasoning for your conclusions."""

        investigation_summary = f"""
Investigating Claim: {claim_data.get('claim_id', 'UNKNOWN')}
Claimant: {claim_data.get('claimant_name', 'UNKNOWN')}
Amount: ${claim_data.get('claim_amount', 0):.2f}
Provider: {claim_data.get('service_provider', 'UNKNOWN')}

Fraud Risk Score: {claim_data.get('fraud_risk', 0):.2%}
Related Claims: {len(claim_data.get('related_claims', []))}
Ring Detection: {'YES' if claim_data.get('fraud_ring_detected') else 'NO'}

Please begin your investigation and provide initial assessment.
"""

        response = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1000,
            system=system_prompt,
            messages=[{"role": "user", "content": investigation_summary}],
        )

        assistant_response = response.content[0].text
        self.conversation_history.append({"role": "user", "content": investigation_summary})
        self.conversation_history.append({"role": "assistant", "content": assistant_response})

        return assistant_response

    def ask_investigator(self, question: str) -> str:
        """Ask investigator a follow-up question"""
        if not self.conversation_history:
            raise ValueError("Investigation not started. Call start_investigation first.")

        self.conversation_history.append({"role": "user", "content": question})

        response = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1000,
            system="""You are an expert fraud investigator analyzing insurance claims.
Provide detailed, analytical responses based on the claim data and investigation context.
Focus on patterns, relationships, and red flags that suggest organized fraud.""",
            messages=self.conversation_history,
        )

        assistant_response = response.content[0].text
        self.conversation_history.append({"role": "assistant", "content": assistant_response})

        return assistant_response

    def generate_investigation_report(self) -> str:
        """Generate final investigation report"""
        if not self.conversation_history:
            raise ValueError("No investigation to report on.")

        conversation_summary = "\n".join(
            [f"{msg['role'].upper()}: {msg['content'][:200]}..." for msg in self.conversation_history[-4:]]
        )

        report_prompt = f"""Based on the investigation so far, generate a formal fraud investigation report.

Investigation Summary:
{conversation_summary}

Provide a structured report with:
1. Initial Assessment
2. Key Findings
3. Red Flags Identified
4. Recommended Actions
5. Risk Level (Low/Medium/High/Critical)"""

        response = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=2000,
            system="You are an expert fraud investigator. Generate professional, thorough investigation reports.",
            messages=self.conversation_history + [{"role": "user", "content": report_prompt}],
        )

        return response.content[0].text

    def analyze_fraud_ring(self, ring_data: dict) -> str:
        """Analyze a potential fraud ring"""
        analysis_prompt = f"""Analyze this potential fraud ring:

Ring Size: {len(ring_data.get('members', []))} members
Members: {', '.join(ring_data.get('members', [])[:5])}
Shared Entities: {json.dumps(ring_data.get('shared_entities', {}), indent=2)}
Common Patterns: {', '.join(ring_data.get('patterns', []))}

Provide:
1. Risk Assessment
2. Organized Fraud Indicators
3. Recommended Investigation Targets
4. Evidence Collection Priorities"""

        response = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1500,
            system="""You are a forensic fraud analyst specializing in organized fraud rings.
Analyze network patterns and provide expert assessments.""",
            messages=[{"role": "user", "content": analysis_prompt}],
        )

        return response.content[0].text

    def get_conversation_history(self) -> list:
        """Get conversation history"""
        return self.conversation_history

    def reset_investigation(self):
        """Reset investigation state"""
        self.conversation_history = []
        self.investigation_data = {}


if __name__ == "__main__":
    # Example usage
    if config.ANTHROPIC_API_KEY:
        agent = InvestigationAgent()

        claim_data = {
            "claim_id": "CLM_000001",
            "claimant_name": "John Doe",
            "claim_amount": 5000.00,
            "service_provider": "ABC Repair Shop",
            "fraud_risk": 0.87,
            "fraud_ring_detected": True,
            "related_claims": ["CLM_000002", "CLM_000003"],
        }

        print("Starting Investigation...")
        response = agent.start_investigation(claim_data)
        print("Agent Response:", response)
    else:
        print("ANTHROPIC_API_KEY not set. Skipping example.")
