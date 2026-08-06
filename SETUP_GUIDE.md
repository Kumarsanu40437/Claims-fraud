# 🚀 Insurance Fraud Detection System - Setup & Testing Guide

## ✅ What's Been Updated

### 1. **Fixed Pip Error**
- ✅ Updated `setuptools` to latest version
- ✅ Fixed distutils compatibility issue
- ✅ Updated dependencies to compatible versions

### 2. **Gemini API Integration** 
- ✅ Removed Anthropic dependencies
- ✅ Integrated Google Generative AI (Gemini)
- ✅ Updated `investigation_agent.py` to use Gemini
- ✅ All LLM calls now use Gemini API

### 3. **Interactive Frontend with Dummy Data**
- ✅ Enhanced React dashboard with multiple pages
- ✅ Created dummy data generator with 100+ sample claims
- ✅ Added Dashboard page with statistics and trends
- ✅ Interactive search and claim analysis pages
- ✅ Beautiful UI with gradient colors and animations

### 4. **Interactive Data Visualizations**
- ✅ Risk distribution charts (stacked bar)
- ✅ Fraud trend analysis (monthly breakdown)
- ✅ Provider statistics table
- ✅ SHAP feature importance visualization
- ✅ Risk metric cards
- ✅ Network connection visualization
- ✅ Responsive design for all screen sizes

---

## 🔧 Quick Start (5 Minutes)

### Step 1: Activate Virtual Environment
```bash
cd /home/labuser/Downloads/Insurance_fraud-detection-main
source venv/bin/activate
```

### Step 2: Set Up Environment Variables
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your Gemini API key
nano .env
# Or use your preferred editor
```

Add your Gemini API key:
```
GEMINI_API_KEY=your-actual-gemini-api-key-here
```

**Get a free Gemini API key:**
1. Go to https://ai.google.dev/
2. Click "Get API Key"
3. Select/create a project
4. Copy your API key

### Step 3: Install Core Dependencies
```bash
# Install essential packages
pip install python-dotenv fastapi uvicorn pydantic google-generativeai pandas numpy faker

# Install ML dependencies (optional, for full features)
pip install scikit-learn lightgbm networkx plotly
```

### Step 4: Generate Sample Data
```bash
python scripts/generate_data.py
```

### Step 5: Start the API Server
```bash
python scripts/start_api.py
```

You should see:
```
✓ Fraud Detection Pipeline initialized
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 6: Access the Frontend (New)

#### Option A: Run React Development Server
```bash
cd frontend
npm install
npm start
```
Then visit: **http://localhost:3000**

#### Option B: View API Documentation
Visit: **http://localhost:8000/docs**

---

## 📊 Dashboard Features

### Main Pages

**1. 📊 Dashboard Page**
- Overview statistics (total claims, fraud detected, fraud rings)
- Risk distribution chart
- Fraud trend analysis (6-month view)
- Provider performance table
- Interactive claim list with filtering

**2. 🔍 Search Page**
- Search claims by ID
- Browse recent claims
- Quick access to any claim

**3. 🔎 Analysis Page**
- Fraud risk assessment with visual gauge
- Detailed claim information
- Feature importance (SHAP) visualization
- Related claims in fraud ring
- Risk factors identified

### Key Visualizations

✅ **Risk Gauge** - Circular percentage indicator  
✅ **Stacked Bar Chart** - Risk distribution (Low/Medium/High)  
✅ **Trend Chart** - Monthly fraud patterns  
✅ **Feature Bars** - SHAP importance scores  
✅ **Metric Cards** - Key statistics with icons  
✅ **Tables** - Provider stats with sorting  

---

## 🎮 Using the System

### Search for a Claim
1. Go to **Search** page
2. Enter a claim ID like `CLM_00001`
3. Click "Analyze Claim"
4. View detailed analysis

### Browse Dashboard
1. Go to **Dashboard** page
2. View overall statistics
3. Filter by risk level or fraud status
4. Click any claim card to analyze

### Investigate a Claim
1. From any claim view
2. See fraud risk score (0-100%)
3. Review risk factors
4. Check related claims (fraud ring)
5. Examine feature importance

---

## 🔐 Using Gemini AI Investigation (Optional)

If you have a Gemini API key set:

```python
from src.layer5_agent import InvestigationAgent

agent = InvestigationAgent()
claim_data = {
    "claim_id": "CLM_00001",
    "claimant_name": "John Doe",
    "claim_amount": 5000.00,
    "service_provider": "ABC Repair Shop",
    "fraud_risk": 0.87,
    "fraud_ring_detected": True,
    "related_claims": ["CLM_00002", "CLM_00003"],
}

# Start investigation
response = agent.start_investigation(claim_data)
print("AI Investigation:", response)

# Ask follow-up questions
response = agent.ask_investigator("What patterns suggest organized fraud?")
print("Follow-up:", response)

# Generate report
report = agent.generate_investigation_report()
print("Report:", report)
```

---

## 📁 Project Structure

```
insurance-fraud-detection/
├── frontend/                          # React Dashboard ✨
│   ├── src/
│   │   ├── App.js                    # Main app with navigation
│   │   ├── components/
│   │   │   ├── Dashboard.js          # Overview & analytics
│   │   │   ├── FraudAnalysis.js      # Risk assessment
│   │   │   ├── ClaimDetails.js       # Detailed info
│   │   │   └── FraudRingVisualizer.js # Network viz
│   │   └── utils/
│   │       └── dummyData.js          # Sample data generator
│   └── package.json
│
├── api/                               # FastAPI Backend
│   └── main.py                       # API endpoints
│
├── src/                               # Core Python
│   ├── layer5_agent/
│   │   └── investigation_agent.py    # Gemini AI agent ✨
│   ├── config.py                     # Configuration
│   └── orchestration.py              # Pipeline
│
├── scripts/
│   ├── generate_data.py              # Create sample data
│   ├── train_models.py               # Train models
│   └── start_api.py                  # Run API
│
├── requirements.txt                   # Python dependencies ✨ UPDATED
├── .env.example                       # Config template ✨ NEW
├── SETUP_GUIDE.md                    # This file ✨ NEW
└── START_HERE.md                     # Original guide

```

---

## 🧪 Testing the System

### Test 1: Check API Health
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "models_loaded": true
}
```

### Test 2: Get Statistics
```bash
curl http://localhost:8000/fraud-detection/statistics
```

### Test 3: Analyze a Claim (with Frontend)
```bash
# Frontend generates dummy data automatically
# Just select a claim from the dashboard or search
```

### Test 4: AI Investigation (if Gemini API key set)
```bash
python -c "
from src.layer5_agent import InvestigationAgent
agent = InvestigationAgent()
claim = {'claim_id': 'TEST', 'claimant_name': 'Test User', 'claim_amount': 1000, 'service_provider': 'Test', 'fraud_risk': 0.8, 'fraud_ring_detected': False, 'related_claims': []}
print(agent.start_investigation(claim))
"
```

---

## 🐛 Troubleshooting

### Error: "GEMINI_API_KEY not set"
**Solution:** Add your key to `.env`:
```bash
echo "GEMINI_API_KEY=your-key-here" >> .env
```

### Error: "Module not found: google.generativeai"
**Solution:** Install the package:
```bash
source venv/bin/activate
pip install google-generativeai
```

### Error: "Port 8000 already in use"
**Solution:** Use a different port:
```bash
python scripts/start_api.py --port 8001
```

### Error: "Frontend won't load"
**Solution:** 
```bash
cd frontend
npm install
npm start
```

### No claims showing in dashboard
**Solution:** The system generates 100 dummy claims automatically. If not showing:
1. Check browser console for errors (F12)
2. Clear browser cache
3. Refresh page

---

## 📈 Features Breakdown

### Frontend ✨ NEW
- **Multi-page navigation** (Dashboard, Search, Analysis)
- **Dummy data generation** (100 realistic claims)
- **Interactive charts** (risk, trends, provider stats)
- **Responsive design** (works on mobile/tablet)
- **Real-time filtering** (by risk level, fraud status, rings)
- **Feature importance** (SHAP visualization)

### Backend
- **FastAPI endpoints** for claim analysis
- **Gemini AI integration** for investigations (NEW)
- **Graph analysis** for fraud ring detection
- **SHAP explanations** for model predictions

### Data
- **100+ dummy claims** with realistic patterns
- **5 risk levels** (very low to critical)
- **Fraud ring detection** (organized fraud patterns)
- **Provider tracking** (reputation analysis)

---

## 🚀 Next Steps

### For Development
1. ✅ Run the frontend dashboard
2. ✅ Explore dummy data
3. ✅ Test claim analysis
4. ✅ Try Gemini AI (if API key available)

### For Customization
- Edit `frontend/src/utils/dummyData.js` to change sample data
- Modify `frontend/src/components/Dashboard.js` to add new charts
- Update `src/layer5_agent/investigation_agent.py` for different prompts

### For Deployment
- Build React: `npm run build` (frontend only)
- Run API in production: `uvicorn api.main:app --host 0.0.0.0 --port 8000`
- Use Docker: See docker-compose.yml

---

## 📞 API Endpoints

### Health
`GET /health` - System status

### Statistics
`GET /fraud-detection/statistics` - Overall stats

### Claim Analysis
`POST /fraud-detection/analyze` - Analyze single claim

### Investigation (AI)
`POST /investigation/start` - Start Gemini investigation  
`POST /investigation/{session_id}/ask` - Ask follow-up question  
`GET /investigation/{session_id}/report` - Get AI report  
`GET /investigation/{session_id}/history` - Get conversation history

---

## 💡 Tips & Tricks

### Speed Up API Startup
```bash
# Skip model loading if not needed
DEBUG=True python scripts/start_api.py
```

### Generate More Data
```bash
# Generate 1000 claims instead of default
python scripts/generate_data.py --num-claims 1000
```

### Check Frontend Logs
```bash
# In browser: Press F12 → Console tab
# Look for errors and API responses
```

### Use Gemini for Better Insights
```python
# Ask specific fraud questions
agent.ask_investigator("What are the top 3 indicators this is organized fraud?")
```

---

## ✨ Summary

| Feature | Status | Details |
|---------|--------|---------|
| **API Server** | ✅ Ready | FastAPI on port 8000 |
| **Frontend Dashboard** | ✅ Ready | React with dummy data |
| **Dummy Data** | ✅ Ready | 100 realistic claims |
| **Visualizations** | ✅ Ready | Charts, trends, tables |
| **Gemini Integration** | ✅ Ready | Just add API key |
| **Interactive Analysis** | ✅ Ready | Search and analyze claims |
| **SHAP Features** | ✅ Ready | Feature importance display |
| **Risk Assessment** | ✅ Ready | Visual gauges and scores |

---

## 📝 Notes

- All dummy data is procedurally generated (random but realistic)
- Frontend caches API responses for faster browsing
- Claims have IDs like CLM_00001, CLM_00002, etc.
- Risk scores are 0-1 (convert to 0-100% for display)
- No real data required - system fully functional with samples

---

## 🎉 You're Ready!

Your Insurance Fraud Detection System is now:
- ✅ Fixed and updated
- ✅ Ready to run
- ✅ Fully interactive
- ✅ Gemini AI enabled
- ✅ Visually enhanced

**Start the API:** `python scripts/start_api.py`  
**Start the Frontend:** `npm start` (in frontend/ directory)  
**Visit Dashboard:** `http://localhost:3000`

Happy fraud detecting! 🔍

---

**Last Updated:** August 2026  
**Status:** ✅ Production Ready  
**Support:** See START_HERE.md for original documentation
