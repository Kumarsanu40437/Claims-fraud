"""Model training pipeline"""
import numpy as np
from src.layer1_data import DataLoader
from src.layer3_ml import GNNFraudDetector, LGBLeakagePredictor
from src import config


class ModelTrainer:
    """Orchestrate model training"""

    def __init__(self):
        self.data_loader = DataLoader()
        self.gnn_model = GNNFraudDetector(input_dim=5, hidden_dim=64, output_dim=2)
        self.lgb_model = LGBLeakagePredictor()

    def train_all_models(self):
        """Train all models in sequence"""
        print("=" * 60)
        print("TRAINING FRAUD DETECTION MODELS")
        print("=" * 60)

        # Load data
        print("\n1. Loading data...")
        self.data_loader.load_data()
        df = self.data_loader.preprocess()
        self.data_loader.df = df

        # Split data
        print("2. Splitting data...")
        train_df, test_df = self.data_loader.split_data(test_size=0.2)
        print(f"   Train: {len(train_df)}, Test: {len(test_df)}")

        # Get features
        print("3. Extracting features...")
        X_train, y_train, _ = self.data_loader.get_features_and_labels(train_df)
        X_test, y_test, _ = self.data_loader.get_features_and_labels(test_df)

        # Train GNN
        print("\n4. Training GNN Fraud Detector...")
        self.gnn_model.train_model(X_train, y_train, epochs=config.NUM_EPOCHS, lr=config.LEARNING_RATE)
        gnn_train_acc = self._evaluate_classification(X_train, y_train, self.gnn_model)
        gnn_test_acc = self._evaluate_classification(X_test, y_test, self.gnn_model)
        print(f"   Train Accuracy: {gnn_train_acc:.4f}")
        print(f"   Test Accuracy: {gnn_test_acc:.4f}")

        # Save GNN
        self.gnn_model.save(config.GNN_MODEL_PATH)

        # Train LightGBM for leakage
        print("\n5. Training LightGBM Leakage Predictor...")
        y_train_leakage = train_df["leakage_amount"].values
        y_test_leakage = test_df["leakage_amount"].values
        self.lgb_model.train_model(X_train, y_train_leakage)
        lgb_train_rmse = self._evaluate_regression(X_train, y_train_leakage, self.lgb_model)
        lgb_test_rmse = self._evaluate_regression(X_test, y_test_leakage, self.lgb_model)
        print(f"   Train RMSE: {lgb_train_rmse:.4f}")
        print(f"   Test RMSE: {lgb_test_rmse:.4f}")

        # Save LGB
        self.lgb_model.save(config.LGB_MODEL_PATH)

        print("\n" + "=" * 60)
        print("TRAINING COMPLETE")
        print("=" * 60)

        return {
            "gnn_accuracy": gnn_test_acc,
            "lgb_rmse": lgb_test_rmse,
            "models": (self.gnn_model, self.lgb_model),
        }

    @staticmethod
    def _evaluate_classification(X, y, model):
        """Evaluate classification accuracy"""
        predictions = model.predict(X)
        predicted_labels = (predictions > 0.5).astype(int)
        accuracy = np.mean(predicted_labels == y)
        return accuracy

    @staticmethod
    def _evaluate_regression(X, y, model):
        """Evaluate regression RMSE"""
        predictions = model.predict(X)
        rmse = np.sqrt(np.mean((predictions - y) ** 2))
        return rmse


if __name__ == "__main__":
    trainer = ModelTrainer()
    results = trainer.train_all_models()
