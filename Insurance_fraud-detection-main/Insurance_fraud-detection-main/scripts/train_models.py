#!/usr/bin/env python
"""Train all fraud detection models"""
import sys
import argparse

sys.path.insert(0, ".")

from src.layer1_data import FraudDataGenerator
from src.layer3_ml.model_trainer import ModelTrainer
from src import config


def main():
    parser = argparse.ArgumentParser(description="Train fraud detection models")
    parser.add_argument(
        "--epochs",
        type=int,
        default=config.NUM_EPOCHS,
        help=f"Number of training epochs (default: {config.NUM_EPOCHS})",
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=config.BATCH_SIZE,
        help=f"Batch size (default: {config.BATCH_SIZE})",
    )
    parser.add_argument(
        "--generate-data",
        action="store_true",
        help="Generate training data first",
    )

    args = parser.parse_args()

    print("=" * 60)
    print("TRAINING FRAUD DETECTION MODELS")
    print("=" * 60)

    # Generate data if needed
    if args.generate_data:
        print("\n1. Generating training data...")
        generator = FraudDataGenerator(num_claims=config.NUM_CLAIMS, fraud_rate=config.FRAUD_RATE)
        generator.save_to_csv(config.SIMULATED_DATA_PATH)

    # Train models
    trainer = ModelTrainer()
    results = trainer.train_all_models()

    print("\n" + "=" * 60)
    print("TRAINING RESULTS")
    print("=" * 60)
    print(f"GNN Accuracy: {results['gnn_accuracy']:.4f}")
    print(f"LGB RMSE: {results['lgb_rmse']:.4f}")
    print("\nModels saved to:")
    print(f"  - {config.GNN_MODEL_PATH}")
    print(f"  - {config.LGB_MODEL_PATH}")


if __name__ == "__main__":
    main()
