"""Generate simulated insurance fraud data"""
import random
import numpy as np
import pandas as pd
from faker import Faker
from datetime import datetime, timedelta
from src import config

fake = Faker()
random.seed(config.RANDOM_SEED)
np.random.seed(config.RANDOM_SEED)


class FraudDataGenerator:
    """Generate synthetic insurance claims with organized fraud rings"""

    def __init__(self, num_claims=config.NUM_CLAIMS, fraud_rate=config.FRAUD_RATE):
        self.num_claims = num_claims
        self.fraud_rate = fraud_rate
        self.claimants = [fake.name() for _ in range(config.NUM_CLAIMANTS)]
        self.doctors = [fake.name() for _ in range(config.NUM_DOCTORS)]
        self.adjusters = [f"ADJ_{i:04d}" for i in range(config.NUM_ADJUSTERS)]
        self.repair_shops = [fake.company() for _ in range(config.NUM_REPAIR_SHOPS)]
        self.fraud_rings = self._create_fraud_rings()

    def _create_fraud_rings(self):
        """Create organized fraud rings with shared entities"""
        rings = []
        for ring_id in range(config.NUM_FRAUD_RINGS):
            ring_size = random.randint(*config.RING_SIZE_RANGE)
            ring = {
                "ring_id": ring_id,
                "claimants": random.sample(self.claimants, min(ring_size, len(self.claimants))),
                "doctors": random.sample(self.doctors, min(2, len(self.doctors))),
                "repair_shops": random.sample(self.repair_shops, min(2, len(self.repair_shops))),
                "adjuster": random.choice(self.adjusters),
                "address": fake.address().replace("\n", ", "),
            }
            rings.append(ring)
        return rings

    def generate_claims(self):
        """Generate synthetic claims with fraud patterns"""
        claims = []
        num_frauds = int(self.num_claims * self.fraud_rate)

        # Generate fraudulent claims (from rings)
        fraud_idx = 0
        for ring in self.fraud_rings:
            for _ in range(2):  # 2 claims per ring member on average
                if fraud_idx >= num_frauds:
                    break
                claim = self._create_fraudulent_claim(ring, fraud_idx)
                claims.append(claim)
                fraud_idx += 1
            if fraud_idx >= num_frauds:
                break

        # Generate legitimate claims
        while len(claims) < self.num_claims:
            claim = self._create_legitimate_claim(len(claims))
            claims.append(claim)

        df = pd.DataFrame(claims)
        return df.sample(frac=1).reset_index(drop=True)  # Shuffle

    def _create_fraudulent_claim(self, ring, claim_idx):
        """Create a fraudulent claim from a fraud ring"""
        base_amount = random.uniform(3000, 15000)
        # Add variations in fraudulent amounts
        amount = base_amount * random.uniform(0.9, 1.5)

        return {
            "claim_id": f"CLM_{claim_idx:06d}",
            "claimant_name": random.choice(ring["claimants"]),
            "claim_amount": round(amount, 2),
            "claim_type": random.choice(["AUTO", "PROPERTY", "WORKERS_COMP"]),
            "claim_date": fake.date_between(start_date="-1y"),
            "service_provider": random.choice(ring["repair_shops"]),
            "provider_address": ring["address"],
            "doctor_name": random.choice(ring["doctors"] + [fake.name()]),
            "adjuster_id": ring["adjuster"],
            "is_fraud": 1,
            "fraud_ring_id": ring["ring_id"],
            "relationship_score": round(random.uniform(0.7, 0.95), 3),
            "leakage_amount": round(amount * random.uniform(0.1, 0.3), 2),
        }

    def _create_legitimate_claim(self, claim_idx):
        """Create a legitimate claim"""
        base_amount = random.uniform(1000, 8000)

        return {
            "claim_id": f"CLM_{claim_idx:06d}",
            "claimant_name": random.choice(self.claimants),
            "claim_amount": round(base_amount, 2),
            "claim_type": random.choice(["AUTO", "PROPERTY", "WORKERS_COMP"]),
            "claim_date": fake.date_between(start_date="-1y"),
            "service_provider": random.choice(self.repair_shops),
            "provider_address": fake.address().replace("\n", ", "),
            "doctor_name": random.choice(self.doctors + [fake.name()]),
            "adjuster_id": random.choice(self.adjusters),
            "is_fraud": 0,
            "fraud_ring_id": -1,
            "relationship_score": round(random.uniform(0.0, 0.3), 3),
            "leakage_amount": round(base_amount * random.uniform(0.0, 0.05), 2),
        }

    def save_to_csv(self, filepath):
        """Save generated claims to CSV"""
        df = self.generate_claims()
        df.to_csv(filepath, index=False)
        print(f"Generated {len(df)} claims saved to {filepath}")
        print(f"Fraud Rate: {df['is_fraud'].mean():.1%}")
        return df


if __name__ == "__main__":
    generator = FraudDataGenerator()
    generator.save_to_csv(config.SIMULATED_DATA_PATH)
