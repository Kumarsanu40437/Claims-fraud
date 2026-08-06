"""Data loading and preprocessing utilities"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from src import config


class DataLoader:
    """Load and preprocess insurance claims data"""

    def __init__(self, filepath=config.SIMULATED_DATA_PATH):
        self.filepath = filepath
        self.df = None
        self.scaler = StandardScaler()
        self.label_encoders = {}

    def load_data(self):
        """Load claims data from CSV"""
        self.df = pd.read_csv(self.filepath)
        print(f"Loaded {len(self.df)} claims from {self.filepath}")
        return self.df

    def preprocess(self):
        """Preprocess data for model training"""
        if self.df is None:
            self.load_data()

        df = self.df.copy()

        # Handle missing values
        df = df.fillna({"doctor_name": "UNKNOWN"})

        # Convert dates
        df["claim_date"] = pd.to_datetime(df["claim_date"])
        df["days_since_claim"] = (pd.Timestamp.now() - df["claim_date"]).dt.days

        # Encode categorical variables
        categorical_cols = ["claim_type"]
        for col in categorical_cols:
            le = LabelEncoder()
            df[col + "_encoded"] = le.fit_transform(df[col])
            self.label_encoders[col] = le

        return df

    def split_data(self, test_size=0.2):
        """Split data into train and test sets"""
        if self.df is None:
            self.load_data()

        # Stratify by fraud label
        from sklearn.model_selection import train_test_split

        train_df, test_df = train_test_split(
            self.df, test_size=test_size, random_state=config.RANDOM_SEED, stratify=self.df["is_fraud"]
        )

        return train_df, test_df

    def get_features_and_labels(self, df=None):
        """Extract features and labels"""
        if df is None:
            df = self.preprocess()

        feature_cols = [
            "claim_amount",
            "relationship_score",
            "leakage_amount",
            "claim_type_encoded",
            "days_since_claim",
        ]

        X = df[feature_cols].values
        y = df["is_fraud"].values

        # Normalize features
        X = self.scaler.fit_transform(X)

        return X, y, df[["claim_id", "claimant_name", "service_provider"]]
