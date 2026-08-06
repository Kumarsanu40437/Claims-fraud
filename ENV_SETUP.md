# 🔐 Environment Setup Guide

## Overview
This document explains how to set up your `.env` file with all required API keys and configuration.

---

## 📋 Step-by-Step Setup

### Step 1: Create `.env` File from Template
```bash
cd /home/labuser/Downloads/Insurance_fraud-detection-main
cp .env.example .env
```

### Step 2: Get Your Gemini API Key

#### Option A: Free Tier (Recommended)
1. Visit: **https://ai.google.dev/**
2. Click **"Get API Key"** button
3. Select or create a Google Cloud project
4. Generate API key
5. Copy the key (it looks like: `AIzaSy...`)

#### Option B: Google Cloud Console
1. Go to: **https://console.cloud.google.com/**
2. Create a new project
3. Enable "Generative Language API"
4. Create API credentials (API Key type)
5. Copy the key

### Step 3: Edit `.env` File

**Option 1: Using nano (recommended)**
```bash
nano .env
```

**Option 2: Using vim**
```bash
vim .env
```

**Option 3: Using VS Code**
```bash
code .env
```

### Step 4: Add Your Gemini API Key

Find these lines in the `.env` file:
```bash
GEMINI_API_KEY=your-gemini-api-key-here
REACT_APP_GEMINI_API_KEY=your-gemini-api-key-here
```

Replace `your-gemini-api-key-here` with your actual key:
```bash
GEMINI_API_KEY=AIzaSyDg5...your-actual-key...
REACT_APP_GEMINI_API_KEY=AIzaSyDg5...your-actual-key...
```

### Step 5: Save and Verify

1. Save the file:
   - **nano/vim:** Press `Ctrl+X` (nano) or `:wq` (vim)
   - **VS Code:** Press `Ctrl+S`

2. Verify it was saved:
```bash
cat .env | grep GEMINI_API_KEY
```

You should see:
```
GEMINI_API_KEY=AIzaSyDg5...
REACT_APP_GEMINI_API_KEY=AIzaSyDg5...
```

---

## ⚙️ Configuration Reference

### Required Settings

| Variable | Type | Description | Example |
|----------|------|-------------|---------|
| **GEMINI_API_KEY** | String | Google Gemini AI API key | `AIzaSy...` |
| **REACT_APP_GEMINI_API_KEY** | String | Same key for React frontend | `AIzaSy...` |
| **API_PORT** | Integer | Backend API port | `8000` |
| **REACT_APP_API_URL** | URL | Frontend API endpoint | `http://localhost:8000` |

### Optional Settings

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| API_HOST | String | `0.0.0.0` | API server host |
| DEBUG | Boolean | `False` | Enable debug mode |
| DATA_DIR | String | `./data` | Data directory path |
| FRAUD_THRESHOLD | Float | `0.70` | Fraud risk threshold |
| RING_THRESHOLD | Float | `0.75` | Fraud ring threshold |

---

## 🚀 Using the `.env` File

### Method 1: Python (Automatic)
The application automatically loads `.env` using `python-dotenv`:

```python
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
```

### Method 2: Command Line (Manual)
Before running scripts, load environment variables:

```bash
# Load and export all variables
export $(cat .env | xargs)

# Then run your script
python scripts/start_api.py
```

### Method 3: Docker (if using Docker)
```bash
docker run --env-file .env your-image
```

---

## ✅ Verification Checklist

After setting up `.env`, verify everything:

```bash
# 1. Check file exists
ls -la .env

# 2. Check file content (careful with API keys!)
cat .env | head -20

# 3. Verify Gemini key is set
grep "GEMINI_API_KEY=" .env

# 4. Test Python can load it
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('✓ API Key loaded' if os.getenv('GEMINI_API_KEY') else '✗ API Key missing')"

# 5. Test API server with key
python scripts/start_api.py

# 6. In another terminal, test health check
curl http://localhost:8000/health
```

---

## 🔒 Security Best Practices

### DO:
- ✅ Keep `.env` in `.gitignore` (already done)
- ✅ Never commit `.env` to git
- ✅ Use strong, unique API keys
- ✅ Rotate keys periodically
- ✅ Keep backup of keys in secure location
- ✅ Use environment-specific keys (dev, staging, prod)

### DON'T:
- ❌ Share `.env` file publicly
- ❌ Commit `.env` to version control
- ❌ Hardcode API keys in source code
- ❌ Log API keys in debug output
- ❌ Use same key for multiple environments

---

## 🐛 Troubleshooting

### Error: "GEMINI_API_KEY not set"

**Cause:** Environment variable not loaded

**Solution:**
```bash
# 1. Check file exists
ls -la .env

# 2. Check it has content
cat .env | grep GEMINI_API_KEY

# 3. Reload environment
source venv/bin/activate
export $(cat .env | xargs)

# 4. Verify it's set
echo $GEMINI_API_KEY
```

### Error: "Invalid API Key"

**Cause:** Wrong key format or key is invalid

**Solution:**
1. Go to https://ai.google.dev/
2. Check your API key is correct
3. Verify it hasn't been disabled
4. Generate a new key if needed
5. Update `.env` with new key

### Error: "API Key not found in request"

**Cause:** Key not being passed to Gemini

**Solution:**
```bash
# Test that Python can read it
python << 'EOF'
from dotenv import load_dotenv
import os
load_dotenv()
key = os.getenv("GEMINI_API_KEY")
print(f"Key found: {key[:20]}..." if key else "Key NOT found")
EOF
```

### Error: "403 Forbidden" from Gemini API

**Cause:** Invalid or disabled API key

**Solution:**
1. Verify key is correct in `.env`
2. Check key hasn't been revoked
3. Verify API is enabled in Google Cloud Console
4. Try generating new key

---

## 📝 Example `.env` File (Filled Out)

```bash
# ===== CRITICAL: API KEYS =====
GEMINI_API_KEY=AIzaSyDg5Vn0N6_1a2b3c4d5e6f7g8h9i0j1k2l3m
REACT_APP_GEMINI_API_KEY=AIzaSyDg5Vn0N6_1a2b3c4d5e6f7g8h9i0j1k2l3m

# ===== API SERVER CONFIGURATION =====
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=False

# ===== REACT FRONTEND CONFIGURATION =====
REACT_APP_API_URL=http://localhost:8000
REACT_APP_API_TIMEOUT=30000

# ===== DATA PATHS =====
DATA_DIR=./data
SIMULATED_DATA_PATH=./data/simulated/claims.csv
GNN_MODEL_PATH=./data/models/gnn_fraud_detector.pt
LGB_MODEL_PATH=./data/models/lgb_leakage_model.pkl

# ===== TRAINING PARAMETERS =====
NUM_EPOCHS=50
BATCH_SIZE=32
LEARNING_RATE=0.001
FRAUD_RATE=0.08

# ===== FRAUD DETECTION THRESHOLDS =====
FRAUD_THRESHOLD=0.70
RING_THRESHOLD=0.75
MAX_RING_SIZE=20

# ===== LOGGING =====
LOG_LEVEL=INFO
LOG_FILE=./logs/fraud_detection.log
```

---

## 🔄 Updating API Keys

### To Update Gemini Key:

```bash
# 1. Get new key from https://ai.google.dev/
# 2. Edit .env
nano .env

# 3. Update both lines:
GEMINI_API_KEY=new-key-here
REACT_APP_GEMINI_API_KEY=new-key-here

# 4. Save (Ctrl+X)
# 5. Restart server
python scripts/start_api.py
```

### To Test New Key:

```bash
# Set it temporarily
export GEMINI_API_KEY=new-key-here

# Test it
python -c "
import google.generativeai as genai
from dotenv import load_dotenv
import os
load_dotenv()
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))
print('✓ API key is valid!')
"
```

---

## 💡 Tips & Tricks

### Load environment in Python script:
```python
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Access variables
api_key = os.getenv("GEMINI_API_KEY")
api_port = int(os.getenv("API_PORT", 8000))
```

### Load environment in bash script:
```bash
set -a
source .env
set +a

echo "API Key: $GEMINI_API_KEY"
echo "Port: $API_PORT"
```

### Load environment in Docker:
```dockerfile
# In Dockerfile
COPY .env .env
RUN export $(cat .env | xargs)
```

### Multiple environments:
```bash
# Development
cp .env.dev .env

# Staging
cp .env.staging .env

# Production
cp .env.prod .env
```

---

## 📞 Support

- **Gemini API Issues:** https://ai.google.dev/
- **Google Cloud Help:** https://cloud.google.com/support
- **Project Issues:** See SETUP_GUIDE.md

---

## ✨ Summary

| Step | Action | Status |
|------|--------|--------|
| 1 | Copy `.env.example` to `.env` | ✅ |
| 2 | Get Gemini API key | ✅ |
| 3 | Edit `.env` with your key | ✅ |
| 4 | Verify key is set | ✅ |
| 5 | Start API server | ✅ |
| 6 | Run frontend | ✅ |

**You're all set!** 🎉

---

**Created:** August 6, 2026  
**Last Updated:** August 6, 2026  
**Status:** ✅ Complete
