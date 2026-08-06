"""SHAP-based explainability for model predictions"""
import shap
import numpy as np


class SHAPExplainer:
    """Generate SHAP-based explanations for fraud predictions"""

    def __init__(self, model, X_background):
        self.model = model
        self.X_background = X_background
        self.explainer = shap.KernelExplainer(model.predict, X_background)

    def explain_prediction(self, X_instance):
        """Generate SHAP explanation for a single instance"""
        shap_values = self.explainer.shap_values(X_instance)
        base_value = self.explainer.expected_value

        return {
            "base_value": base_value,
            "shap_values": shap_values,
            "prediction": self.model.predict(X_instance)[0],
        }

    def get_feature_importance(self, X_data, feature_names=None):
        """Get feature importance based on SHAP values"""
        shap_values = self.explainer.shap_values(X_data)
        mean_abs_shap = np.mean(np.abs(shap_values), axis=0)

        if feature_names is None:
            feature_names = [f"feature_{i}" for i in range(len(mean_abs_shap))]

        importance = sorted(
            zip(feature_names, mean_abs_shap), key=lambda x: x[1], reverse=True
        )
        return importance

    def generate_text_explanation(self, X_instance, feature_names=None, top_features=3):
        """Generate human-readable explanation"""
        shap_result = self.explain_prediction(X_instance)
        shap_values = shap_result["shap_values"][0]

        if feature_names is None:
            feature_names = [f"feature_{i}" for i in range(len(shap_values))]

        # Get top contributing features
        abs_values = np.abs(shap_values)
        top_indices = np.argsort(abs_values)[-top_features:][::-1]

        explanation = f"Fraud Risk: {shap_result['prediction']:.2%}\n"
        explanation += f"Base Risk: {shap_result['base_value']:.2%}\n\n"
        explanation += "Top Contributing Factors:\n"

        for idx in top_indices:
            direction = "increases" if shap_values[idx] > 0 else "decreases"
            explanation += (
                f"- {feature_names[idx]}: {direction} risk by {abs(shap_values[idx]):.2%}\n"
            )

        return explanation


class LGBExplainer:
    """LightGBM feature importance explainer"""

    def __init__(self, model):
        self.model = model

    def get_feature_importance(self, top_n=10):
        """Get feature importance from LightGBM model"""
        if hasattr(self.model, "feature_importance"):
            importance = self.model.feature_importance()
            feature_names = self.model.feature_names or [
                f"feature_{i}" for i in range(len(importance))
            ]
            return sorted(
                zip(feature_names, importance), key=lambda x: x[1], reverse=True
            )[:top_n]
        return []

    def explain_leakage_prediction(self, leakage_amount, feature_names=None):
        """Generate explanation for leakage prediction"""
        if feature_names is None:
            feature_names = self.model.feature_names or [
                f"feature_{i}" for i in range(len(self.model.feature_names or []))
            ]

        importance = self.get_feature_importance()
        explanation = f"Predicted Leakage Amount: ${leakage_amount:.2f}\n\n"
        explanation += "Top Factors Driving Leakage:\n"

        for feat, imp in importance[:5]:
            explanation += f"- {feat}: importance={imp:.4f}\n"

        return explanation
