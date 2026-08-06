"""Configuration and constants"""
import os
from dotenv import load_dotenv

load_dotenv()

# API
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# Paths
DATA_DIR = os.getenv("DATA_DIR", "./data")
SIMULATED_DATA_PATH = os.getenv("SIMULATED_DATA_PATH", f"{DATA_DIR}/simulated/claims.csv")
MODEL_DIR = f"{DATA_DIR}/models"
GNN_MODEL_PATH = os.getenv("GNN_MODEL_PATH", f"{MODEL_DIR}/gnn_fraud_detector.pt")
LGB_MODEL_PATH = os.getenv("LGB_MODEL_PATH", f"{MODEL_DIR}/lgb_leakage_model.pkl")

# Claude API
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

# Training
NUM_EPOCHS = int(os.getenv("NUM_EPOCHS", 50))
BATCH_SIZE = int(os.getenv("BATCH_SIZE", 32))
LEARNING_RATE = float(os.getenv("LEARNING_RATE", 0.001))
FRAUD_RATE = float(os.getenv("FRAUD_RATE", 0.08))
RANDOM_SEED = 42

# Inference
FRAUD_THRESHOLD = float(os.getenv("FRAUD_THRESHOLD", 0.70))
RING_THRESHOLD = float(os.getenv("RING_THRESHOLD", 0.75))
MAX_RING_SIZE = int(os.getenv("MAX_RING_SIZE", 20))

# Data Generation
NUM_CLAIMS = 10000
NUM_CLAIMANTS = 3000
NUM_DOCTORS = 800
NUM_ADJUSTERS = 400
NUM_REPAIR_SHOPS = 600
NUM_FRAUD_RINGS = 50  # Number of organized fraud rings
RING_SIZE_RANGE = (3, 8)  # Min and max members per ring

# Feature Engineering
NUM_FEATURES = 150

# Ensure directories exist
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(f"{DATA_DIR}/simulated", exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(f"{DATA_DIR}/datasets", exist_ok=True)
