"""Inference pipeline orchestrating all layers"""
import numpy as np
import pandas as pd
from src.layer1_data import DataLoader
from src.layer2_graph import EntityResolver, GraphBuilder, GraphUtils
from src.layer3_ml import GNNFraudDetector, LGBLeakagePredictor
from src.layer4_explainability import SHAPExplainer, GraphExplainer, LGBExplainer
from src import config


class FraudDetectionPipeline:
    """End-to-end fraud detection pipeline"""

    def __init__(self):
        self.data_loader = DataLoader()
        self.entity_resolver = EntityResolver()
        self.graph_builder = GraphBuilder()
        self.gnn_model = None
        self.lgb_model = None
        self.shap_explainer = None
        self.graph_explainer = None

        self.df = None
        self.resolved_df = None
        self.graph = None

    def initialize(self):
        """Initialize pipeline with data and models"""
        print("Initializing pipeline...")

        # Load data
        self.df = self.data_loader.load_data()

        # Resolve entities
        self.resolved_df = self.entity_resolver.resolve_entities(self.df)

        # Build graph
        self.graph = self.graph_builder.build_graph(self.resolved_df)

        # Load models
        try:
            self.gnn_model = GNNFraudDetector()
            self.gnn_model.load(config.GNN_MODEL_PATH)
        except:
            print("Warning: GNN model not found. Using untrained model.")
            self.gnn_model = GNNFraudDetector()

        try:
            self.lgb_model = LGBLeakagePredictor()
            self.lgb_model.load(config.LGB_MODEL_PATH)
        except:
            print("Warning: LGB model not found. Using untrained model.")
            self.lgb_model = LGBLeakagePredictor()

        print("Pipeline initialized successfully")

    def detect_fraud(self, claim_id):
        """Detect fraud for a single claim"""
        if self.df is None:
            self.initialize()

        # Find claim
        claim_row = self.df[self.df["claim_id"] == claim_id]
        if claim_row.empty:
            return {"error": f"Claim {claim_id} not found"}

        claim_data = claim_row.iloc[0]
        resolved_claim = self.resolved_df[self.resolved_df["claim_id"] == claim_id].iloc[0]

        # Extract features
        X = np.array(
            [
                [
                    claim_data["claim_amount"],
                    claim_data["relationship_score"],
                    claim_data["leakage_amount"],
                    0,  # claim_type_encoded
                    0,  # days_since_claim
                ]
            ]
        )

        # GNN prediction
        fraud_prob = self.gnn_model.predict(X)[0] if self.gnn_model else 0.5

        # LGB leakage prediction
        leakage_amount = self.lgb_model.predict(X)[0] if self.lgb_model else claim_data["leakage_amount"]

        # Find fraud ring
        claimant_node = f"claimant_{resolved_claim['claimant_id']}"
        fraud_ring = self.graph_builder.find_fraud_rings(claimant_node)
        related_claims = self._get_related_claims(fraud_ring)

        # Generate explanations
        shap_explanation = ""
        graph_explanation = {}

        if self.shap_explainer:
            shap_result = self.shap_explainer.explain_prediction(X)
            shap_explanation = self.shap_explainer.generate_text_explanation(X)

        if self.graph_explainer:
            graph_explanation = self.graph_explainer.explain_fraud_ring(claimant_node)

        return {
            "claim_id": claim_id,
            "fraud_risk": float(fraud_prob),
            "fraud_ring_detected": len(fraud_ring) > 1,
            "ring_size": len(fraud_ring),
            "related_claims": related_claims,
            "leakage_amount": float(leakage_amount),
            "recommendation": self._get_recommendation(fraud_prob),
            "shap_explanation": shap_explanation,
            "graph_explanation": graph_explanation,
        }

    def batch_detect_fraud(self, claim_ids):
        """Detect fraud for multiple claims"""
        results = []
        for claim_id in claim_ids:
            result = self.detect_fraud(claim_id)
            results.append(result)
        return results

    def _get_related_claims(self, fraud_ring, max_related=5):
        """Get related claims from fraud ring"""
        related = []
        for node in fraud_ring[:max_related]:
            # Extract claim IDs from graph edges
            for neighbor in self.graph.neighbors(node):
                edges = self.graph.get_edge_data(node, neighbor)
                if isinstance(edges, dict):
                    for edge_key, attrs in edges.items():
                        if "claim_id" in attrs:
                            related.append(attrs["claim_id"])
        return list(set(related))[:max_related]

    @staticmethod
    def _get_recommendation(fraud_prob):
        """Get investigation recommendation"""
        if fraud_prob > config.FRAUD_THRESHOLD:
            if fraud_prob > 0.85:
                return "IMMEDIATE_INVESTIGATION"
            return "INVESTIGATE"
        return "LOW_RISK"

    def get_fraud_statistics(self):
        """Get fraud detection statistics"""
        if self.df is None:
            self.initialize()

        fraud_counts = self.df["is_fraud"].value_counts()
        return {
            "total_claims": len(self.df),
            "fraud_claims": int(fraud_counts.get(1, 0)),
            "legitimate_claims": int(fraud_counts.get(0, 0)),
            "fraud_rate": float(self.df["is_fraud"].mean()),
            "total_leakage": float(self.df["leakage_amount"].sum()),
        }


if __name__ == "__main__":
    pipeline = FraudDetectionPipeline()
    pipeline.initialize()

    # Get statistics
    stats = pipeline.get_fraud_statistics()
    print("Fraud Statistics:", stats)

    # Detect fraud for first few claims
    claim_ids = pipeline.df["claim_id"].head(5).tolist()
    results = pipeline.batch_detect_fraud(claim_ids)
    for result in results:
        print("\n" + "=" * 60)
        print(f"Claim: {result['claim_id']}")
        print(f"Fraud Risk: {result['fraud_risk']:.2%}")
        print(f"Ring Size: {result['ring_size']}")
        print(f"Recommendation: {result['recommendation']}")
