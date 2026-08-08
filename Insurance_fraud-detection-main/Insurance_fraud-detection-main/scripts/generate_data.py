#!/usr/bin/env python
"""Generate simulated fraud data"""
import sys
import argparse

sys.path.insert(0, ".")

from src.layer1_data import FraudDataGenerator
from src import config


def main():
    parser = argparse.ArgumentParser(description="Generate simulated insurance fraud data")
    parser.add_argument(
        "--num-claims",
        type=int,
        default=config.NUM_CLAIMS,
        help=f"Number of claims to generate (default: {config.NUM_CLAIMS})",
    )
    parser.add_argument(
        "--fraud-rate",
        type=float,
        default=config.FRAUD_RATE,
        help=f"Fraud rate (0-1, default: {config.FRAUD_RATE})",
    )
    parser.add_argument(
        "--output",
        type=str,
        default=config.SIMULATED_DATA_PATH,
        help=f"Output path (default: {config.SIMULATED_DATA_PATH})",
    )

    args = parser.parse_args()

    print("=" * 60)
    print("GENERATING SIMULATED FRAUD DATA")
    print("=" * 60)
    print(f"Number of Claims: {args.num_claims}")
    print(f"Fraud Rate: {args.fraud_rate:.1%}")
    print(f"Output Path: {args.output}")
    print()

    generator = FraudDataGenerator(num_claims=args.num_claims, fraud_rate=args.fraud_rate)
    generator.save_to_csv(args.output)

    print("\nData generation complete!")


if __name__ == "__main__":
    main()
