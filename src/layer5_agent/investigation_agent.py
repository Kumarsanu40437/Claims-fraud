"""Gemini LLM-based investigation agent for fraud claims"""
import json
from typing import Optional
from src import config

try:
    import google.generativeai as genai
except ImportError:
    genai = None


class InvestigationAgent:
    """Gemini agent for interactive claim investigation"""

    def __init__(self, api_key: Optional[str] = None, graph_builder = None):
        if genai is None:
            raise ImportError("google-generativeai package not installed. Install with: pip install google-generativeai")

        self.api_key = api_key or config.GEMINI_API_KEY
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not set in .env or constructor")

        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel("gemini-flash-lite-latest")
        self.conversation_history = []
        self.investigation_data = {}
        self.graph_builder = graph_builder

    def start_investigation(self, claim_data: dict) -> str:
        """Start investigation for a claim"""
        self.investigation_data = claim_data
        self.conversation_history = []

        investigation_summary = f"""You are an expert fraud investigator for an insurance company.
Analyze claims to detect organized fraud rings and suspicious patterns.
You have access to claim details, network relationships, and ML predictions.
Your goal is to provide investigative insights and recommendations.
Be analytical, thorough, and suspicious of patterns that suggest fraud.

Investigating Claim: {claim_data.get('claim_id', 'UNKNOWN')}
Claimant: {claim_data.get('claimant_name', 'UNKNOWN')}
Amount: ${claim_data.get('claim_amount', 0):.2f}
Provider: {claim_data.get('service_provider', 'UNKNOWN')}

Fraud Risk Score: {claim_data.get('fraud_risk', 0):.2%}
Related Claims: {len(claim_data.get('related_claims', []))}
Ring Detection: {'YES' if claim_data.get('fraud_ring_detected') else 'NO'}

Please begin your investigation and provide initial assessment."""

        response = self.model.generate_content(investigation_summary)
        assistant_response = response.text
        self.conversation_history.append({"role": "user", "content": investigation_summary})
        self.conversation_history.append({"role": "assistant", "content": assistant_response})

        return assistant_response

    def ask_investigator(self, question: str) -> str:
        """Ask investigator a follow-up question"""
        if not self.conversation_history:
            raise ValueError("Investigation not started. Call start_investigation first.")

        self.conversation_history.append({"role": "user", "content": question})

        history_text = "\n".join([f"{msg['role'].upper()}: {msg['content']}" for msg in self.conversation_history[:-1]])
        full_prompt = f"""You are an expert fraud investigator analyzing insurance claims.
Provide detailed, analytical responses based on the claim data and investigation context.
Focus on patterns, relationships, and red flags that suggest organized fraud.

Previous conversation:
{history_text}

User question: {question}"""

        response = self.model.generate_content(full_prompt)
        assistant_response = response.text
        self.conversation_history.append({"role": "assistant", "content": assistant_response})

        return assistant_response

    def generate_investigation_report(self) -> str:
        """Generate final investigation report"""
        if not self.conversation_history:
            raise ValueError("No investigation to report on.")

        conversation_summary = "\n".join(
            [f"{msg['role'].upper()}: {msg['content'][:200]}..." for msg in self.conversation_history[-4:]]
        )

        report_prompt = f"""You are an expert fraud investigator. Generate professional, thorough investigation reports.

Based on the investigation so far, generate a formal fraud investigation report.

Investigation Summary:
{conversation_summary}

Provide a structured report with:
1. Initial Assessment
2. Key Findings
3. Red Flags Identified
4. Recommended Actions
5. Risk Level (Low/Medium/High/Critical)"""

        response = self.model.generate_content(report_prompt)
        return response.text

    def analyze_fraud_ring(self, ring_data: dict) -> str:
        """Analyze a potential fraud ring"""
        analysis_prompt = f"""You are a forensic fraud analyst specializing in organized fraud rings.
Analyze network patterns and provide expert assessments.

Analyze this potential fraud ring:

Ring Size: {len(ring_data.get('members', []))} members
Members: {', '.join(ring_data.get('members', [])[:5])}
Shared Entities: {json.dumps(ring_data.get('shared_entities', {}), indent=2)}
Common Patterns: {', '.join(ring_data.get('patterns', []))}

Provide:
1. Risk Assessment
2. Organized Fraud Indicators
3. Recommended Investigation Targets
4. Evidence Collection Priorities"""

        response = self.model.generate_content(analysis_prompt)
        return response.text

    def analyze_raw_text(self, text: str) -> dict:
        """Analyze raw claim text and extract structured information and fraud risk."""
        analysis_prompt = f"""You are an expert fraud investigator and data extractor.
Analyze the following claim narrative or related text. Extract key entities and determine the fraud risk.

Text to analyze:
"{text}"

Please provide your analysis in a valid JSON format with the following structure exactly (no markdown formatting, just raw JSON):
{{
  "extracted_entities": {{
    "claimant": "Name if found, else null",
    "doctor": "Name if found, else null",
    "location": "Location if found, else null",
    "vehicles": ["vehicle1", "vehicle2"],
    "amount": "Numeric amount if found, else null"
  }},
  "fraud_risk_score": 0.0 to 100.0 (float),
  "risk_category": "Low" or "Medium" or "High",
  "explanation": "Brief explanation of why this risk score was given, highlighting any red flags or normal patterns."
}}"""

        response = self.model.generate_content(analysis_prompt)
        response_text = response.text.strip()
        
        # Try to parse the JSON, handle potential markdown blocks
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.startswith("```"):
            response_text = response_text[3:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]
            
        try:
            result = json.loads(response_text.strip())
            
            # Cross-reference with Knowledge Graph (KG)
            if self.graph_builder and isinstance(result, dict):
                extracted = result.get("extracted_entities") or {}
                if not isinstance(extracted, dict):
                    extracted = {}
                claimant_name = extracted.get("claimant")
                doctor_name = extracted.get("doctor")
                
                flags = []
                
                # Check claimant in graph
                if claimant_name:
                    found_claimant = self._find_graph_entity(claimant_name, "claimant")
                    if found_claimant:
                        node_id, real_name = found_claimant
                        rings = self.graph_builder.find_fraud_rings(node_id)
                        if len(rings) > 1:
                            flags.append(f"Claimant '{real_name}' is connected to a known fraud ring of size {len(rings)}.")
                            result["fraud_risk_score"] = min(100.0, max(result.get("fraud_risk_score", 50.0), 85.0))
                            result["risk_category"] = "High"
                
                # Check doctor in graph
                if doctor_name:
                    found_doctor = self._find_graph_entity(doctor_name, "doctor")
                    if found_doctor:
                        node_id, real_name = found_doctor
                        neighbors = self.graph_builder.get_entity_neighbors(node_id)
                        fraud_claims = [n for n, attrs in neighbors if attrs.get("is_fraud")]
                        if len(fraud_claims) > 0:
                            flags.append(f"Doctor '{real_name}' has treated claimants linked to {len(fraud_claims)} fraudulent claims.")
                            result["fraud_risk_score"] = min(100.0, max(result.get("fraud_risk_score", 50.0), 75.0))
                            result["risk_category"] = "High" if result.get("fraud_risk_score", 50.0) > 70.0 else "Medium"
                        
                if flags:
                    explanation = result.get("explanation", "")
                    if explanation is None:
                        explanation = ""
                    result["explanation"] = explanation + "\n\n[Knowledge Graph Match]: " + " ".join(flags)
                    
            return result
        except json.JSONDecodeError as e:
            # Fallback if Gemini didn't return valid JSON
            return {
                "extracted_entities": {
                    "claimant": None,
                    "doctor": None,
                    "location": None,
                    "vehicles": [],
                    "amount": None
                },
                "fraud_risk_score": 50.0,
                "risk_category": "Medium",
                "explanation": f"Failed to parse AI response as JSON. Raw output: {response_text[:200]}..."
            }

    def _find_graph_entity(self, name: str, entity_type: str):
        """Helper to look up a name in the knowledge graph nodes"""
        if not self.graph_builder or not name:
            return None
            
        graph = self.graph_builder.graph
        for node, attrs in graph.nodes(data=True):
            if attrs.get("type") == entity_type:
                node_name = attrs.get("name", "")
                if name.lower() in node_name.lower() or node_name.lower() in name.lower():
                    return node, node_name
        return None

    def get_conversation_history(self) -> list:
        """Get conversation history"""
        return self.conversation_history

    def reset_investigation(self):
        """Reset investigation state"""
        self.conversation_history = []
        self.investigation_data = {}


if __name__ == "__main__":
    # Example usage
    if config.GEMINI_API_KEY:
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
        print("GEMINI_API_KEY not set. Skipping example.")
