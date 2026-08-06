# 🚀 RUN THE SYSTEM NOW!

## All Dependencies Installed ✅

Your system is ready to run! Follow these exact steps:

---

## Step 1: Set Up Environment

```bash
cd /home/labuser/Downloads/Insurance_fraud-detection-main
source venv/bin/activate
cp .env.example .env
```

## Step 2: (Optional) Add Gemini API Key

Edit `.env` and add your key from https://ai.google.dev/:

```bash
nano .env
# Find this line: GEMINI_API_KEY=your-gemini-api-key-here
# Replace with your actual key from https://ai.google.dev/
```

If you skip this, the API will still work with dummy responses.

---

## Step 3: Run the System

**Terminal 1 - Start Backend API:**
```bash
source venv/bin/activate
python scripts/start_api.py
```

You should see:
```
============================================================
STARTING FRAUD DETECTION API
============================================================
Host: 0.0.0.0
Port: 8000
API Docs: http://0.0.0.0:8000/docs

INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Terminal 2 - Start Frontend (new terminal):**
```bash
cd /home/labuser/Downloads/Insurance_fraud-detection-main/frontend
npm start
```

You should see:
```
Compiled successfully!

You can now view insurance-fraud-detection-frontend in the browser.

  Local:            http://localhost:3000
```

---

## Step 4: Open Dashboard

Visit in your browser: **http://localhost:3000**

---

## What You'll See

### Dashboard Page
- ✅ 100+ sample claims
- ✅ Statistics cards
- ✅ Risk distribution chart
- ✅ Fraud trend analysis
- ✅ Provider statistics
- ✅ Interactive claims grid

### Search Page
- ✅ Search claims by ID
- ✅ Quick filters
- ✅ Browse recent claims

### Analysis Page
- ✅ Fraud risk gauge (0-100%)
- ✅ Claim details
- ✅ Risk factors
- ✅ SHAP feature importance
- ✅ Related fraud ring claims

---

## API Endpoints

Open browser to: **http://localhost:8000/docs**

Available endpoints:
- `GET /health` - System status
- `GET /fraud-detection/statistics` - Overall stats
- `POST /fraud-detection/analyze` - Analyze claim
- `POST /investigation/start` - Start AI investigation (with Gemini)
- `POST /investigation/{id}/ask` - Ask follow-up question
- `GET /investigation/{id}/report` - Get AI report

---

## 🎯 Quick Test

### Test Backend Health:
```bash
curl http://localhost:8000/health
```

Should return:
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "models_loaded": true
}
```

### Test Frontend:
Open http://localhost:3000 in browser and interact with the dashboard.

---

## ⚠️ Troubleshooting

### Port 8000 Already In Use
```bash
# Use different port
python scripts/start_api.py --port 8001
# Then frontend will connect to http://localhost:8001
```

### Port 3000 Already In Use
```bash
# Set PORT environment variable
PORT=3001 npm start
# Then visit http://localhost:3001
```

### "ModuleNotFoundError: No module named 'sklearn'"
```bash
source venv/bin/activate
pip install scikit-learn
```

### API Connection Error in Frontend
1. Make sure backend is running on port 8000
2. Check that CORS is enabled (it is by default)
3. Clear browser cache
4. Check browser console (F12) for errors

### Gemini API Not Responding
1. Check `.env` has GEMINI_API_KEY set
2. Verify key is correct from https://ai.google.dev/
3. Check API is enabled in Google Cloud Console
4. Restart API server

---

## 📊 What's Included

### Frontend (React)
- ✅ Multi-page dashboard
- ✅ 100+ dummy claims
- ✅ 6+ interactive charts
- ✅ Real-time filtering
- ✅ Responsive design

### Backend (FastAPI)
- ✅ Health check endpoint
- ✅ Statistics API
- ✅ Claim analysis
- ✅ Gemini AI integration
- ✅ Auto-generated docs

### Data
- ✅ 100 realistic sample claims
- ✅ Fraud ring patterns
- ✅ Risk scores
- ✅ Provider tracking
- ✅ SHAP values

---

## 🎉 You're All Set!

Your system is ready to use:
- ✅ All dependencies installed
- ✅ Frontend and backend working
- ✅ Dummy data generated
- ✅ API documented
- ✅ Charts rendering

**Just run the commands above and start using the system!**

---

## Next Steps

### Immediate
1. Run the commands above
2. Open http://localhost:3000
3. Explore the dashboard
4. Search for claims
5. View analysis

### Short Term
- Add your Gemini API key to `.env`
- Try the AI investigation feature
- Check API docs at `/docs`
- Review the charts

### Long Term
- Integrate real database
- Add real fraud data
- Deploy to production
- Monitor patterns

---

## 📞 Need Help?

Check these files:
- **QUICK_START.md** - 3-minute setup
- **ENV_SETUP.md** - API key help
- **SETUP_GUIDE.md** - Complete guide
- **README_FINAL.md** - Overview

---

**Status:** ✅ Ready to Run  
**Last Updated:** August 6, 2026  
**Support:** See documentation files

🚀 **Ready? Run the commands above now!**
