"""LightGBM-based leakage prediction model"""
import lightgbm as lgb
import numpy as np
import pickle


class LGBLeakagePredictor:
    """LightGBM model for predicting claim leakage amount"""

    def __init__(self):
        self.model = None
        self.feature_names = None

    def train_model(self, X_train, y_train, feature_names=None, num_leaves=31, learning_rate=0.05):
        """Train LightGBM model for leakage prediction"""
        self.feature_names = feature_names or [f"feature_{i}" for i in range(X_train.shape[1])]

        # Create LightGBM dataset
        train_data = lgb.Dataset(X_train, label=y_train, feature_name=self.feature_names)

        # Parameters
        params = {
            "objective": "regression",
            "metric": "rmse",
            "num_leaves": num_leaves,
            "learning_rate": learning_rate,
            "verbose": -1,
        }

        # Train
        self.model = lgb.train(
            params,
            train_data,
            num_boost_round=100,
            callbacks=[lgb.early_stopping(10), lgb.log_evaluation(10)],
        )

        return self

    def predict(self, X):
        """Predict leakage amount"""
        if self.model is None:
            raise ValueError("Model not trained yet")
        return self.model.predict(X)

    def predict_proba(self, X):
        """Predict leakage probability (binary classification)"""
        leakage_amount = self.predict(X)
        # Convert to binary: > median = leakage
        return (leakage_amount > np.median(leakage_amount)).astype(int)

    def get_feature_importance(self, top_n=10):
        """Get feature importance scores"""
        if self.model is None:
            raise ValueError("Model not trained yet")

        importance = self.model.feature_importance()
        importance_df = sorted(
            zip(self.feature_names, importance), key=lambda x: x[1], reverse=True
        )
        return importance_df[:top_n]

    def save(self, filepath):
        """Save model to file"""
        if self.model is None:
            raise ValueError("No model to save")
        self.model.save_model(filepath)
        # Also save feature names
        with open(filepath + ".features", "wb") as f:
            pickle.dump(self.feature_names, f)
        print(f"Model saved to {filepath}")

    def load(self, filepath):
        """Load model from file"""
        self.model = lgb.Booster(model_file=filepath)
        with open(filepath + ".features", "rb") as f:
            self.feature_names = pickle.load(f)
        print(f"Model loaded from {filepath}")
        return self


if __name__ == "__main__":
    # Test
    X_dummy = np.random.randn(100, 20)
    y_dummy = np.random.rand(100) * 5000

    model = LGBLeakagePredictor()
    model.train_model(X_dummy, y_dummy, num_boost_round=10)
    predictions = model.predict(X_dummy[:10])
    print("Predictions:", predictions)
    print("Feature Importance:", model.get_feature_importance())
