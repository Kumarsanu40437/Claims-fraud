# 🚀 How to Run the Frontend (COMPLETE STEP-BY-STEP)

## ⚡ QUICKEST WAY (2 Minutes)

### Step 1: Open Terminal 1 (Backend API)

Copy and paste this command:

```bash
cd /home/labuser/Downloads/Insurance_fraud-detection-main && source venv/bin/activate && python scripts/start_api.py
```

**Expected output:**
```
============================================================
STARTING FRAUD DETECTION API
============================================================
...
INFO:     Uvicorn running on http://0.0.0.0:8000
```

✅ **Leave this terminal open**

---

### Step 2: Open Terminal 2 (Frontend)

Copy and paste this command:

```bash
cd /home/labuser/Downloads/Insurance_fraud-detection-main/frontend && npm start
```

**Expected output:**
```
Compiled successfully!

You can now view insurance-fraud-detection-frontend in the browser.

  Local:            http://localhost:3000
```

✅ **Browser should open automatically**

---

### Step 3: Enjoy the Dashboard!

You should see the dashboard at: **http://localhost:3000**

With:
- ✅ 100+ sample claims
- ✅ Statistics dashboard
- ✅ Interactive charts
- ✅ Search functionality
- ✅ Risk analysis

---

## 📝 DETAILED STEP-BY-STEP GUIDE

### Part 1: Start Backend API

#### Option A: Using Command Line (Recommended)

```bash
# 1. Open a terminal
# 2. Copy and paste:
cd /home/labuser/Downloads/Insurance_fraud-detection-main
source venv/bin/activate
python scripts/start_api.py
```

#### Option B: Using Bash Script

```bash
chmod +x /home/labuser/Downloads/Insurance_fraud-detection-main/BACKEND_STARTUP.sh
/home/labuser/Downloads/Insurance_fraud-detection-main/BACKEND_STARTUP.sh
```

**Expected Output:**
```
============================================================
STARTING FRAUD DETECTION API
============================================================
Host: 0.0.0.0
Port: 8000
API Docs: http://0.0.0.0:8000/docs

INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

✅ **Keep this terminal open!**

---

### Part 2: Start Frontend

#### Option A: Using Command Line (Recommended)

```bash
# 1. Open a NEW terminal (keep backend running in other terminal)
# 2. Copy and paste:
cd /home/labuser/Downloads/Insurance_fraud-detection-main/frontend
npm start
```

#### Option B: Using Bash Script

```bash
chmod +x /home/labuser/Downloads/Insurance_fraud-detection-main/FRONTEND_STARTUP.sh
/home/labuser/Downloads/Insurance_fraud-detection-main/FRONTEND_STARTUP.sh
```

**Expected Output:**
```
Compiled successfully!

You can now view insurance-fraud-detection-frontend in the browser.

  Local:            http://localhost:3000
```

✅ **Browser opens automatically or visit http://localhost:3000**

---

## ✨ What You'll See

### Dashboard Page (Default)
- **Statistics Cards** - Total claims, fraud detected, fraud rings, average risk
- **Risk Distribution Chart** - Shows Low/Medium/High risk breakdown
- **Fraud Trend Chart** - Shows fraud patterns over 6 months
- **Provider Statistics** - Top 10 service providers
- **Claims Grid** - Browse all 100+ sample claims with filters

### Search Page
- **Search Box** - Find claims by ID (e.g., "CLM_00001")
- **Recent Claims** - Quick access to latest claims
- **Filters** - Filter by risk level

### Analysis Page (Select any claim)
- **Risk Gauge** - Circular visualization of fraud risk (0-100%)
- **Claim Details** - Full claim information
- **Risk Factors** - What indicators suggest fraud
- **SHAP Values** - Feature importance breakdown
- **Fraud Ring** - Related claims in the fraud ring

---

## 🧪 Testing the System

### Test Backend Health

Open a third terminal and run:

```bash
curl http://localhost:8000/health
```

**Expected response:**
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "models_loaded": true
}
```

### Test Frontend

Open your browser to: **http://localhost:3000**

You should see the full dashboard with all data loading.

### Test API Documentation

Visit: **http://localhost:8000/docs**

You'll see all API endpoints documented with Swagger UI.

---

## ⚠️ Troubleshooting

### Error: "Port 3000 is already in use"

**Solution:** Use a different port:

```bash
PORT=3001 npm start
```

Then open: **http://localhost:3001**

---

### Error: "Port 8000 is already in use"

**Solution:** Use a different port:

```bash
python scripts/start_api.py --port 8001
```

Backend will run on: **http://localhost:8001**

---

### Error: "npm: command not found"

**Solution:** Install Node.js from https://nodejs.org/

Then try again:

```bash
npm start
```

---

### Error: "react-scripts not found"

**Solution:** Reinstall npm packages:

```bash
cd /home/labuser/Downloads/Insurance_fraud-detection-main/frontend
rm -rf node_modules
npm install
npm start
```

---

### Error: "EACCES: permission denied"

**Solution:** On Linux/Mac, make scripts executable:

```bash
chmod +x /home/labuser/Downloads/Insurance_fraud-detection-main/BACKEND_STARTUP.sh
chmod +x /home/labuser/Downloads/Insurance_fraud-detection-main/FRONTEND_STARTUP.sh
```

---

### Frontend Shows "Cannot connect to API"

**Make sure:**
- ✅ Backend is running on http://localhost:8000
- ✅ Both terminals are open
- ✅ No firewall blocking localhost
- ✅ Check browser console (F12) for errors

---

## 🎯 Common Questions

**Q: Do I need two terminals?**
A: Yes! One for backend, one for frontend. Keep both running.

**Q: Can I run them in one terminal?**
A: Yes, but use `&` to background the first:
```bash
python scripts/start_api.py &
cd frontend && npm start
```

**Q: What if I close a terminal?**
A: The process stops. Reopen and run the command again.

**Q: How do I stop the system?**
A: Press Ctrl+C in each terminal.

**Q: Why is data generated automatically?**
A: The frontend uses dummy data generator. No database needed!

**Q: Can I add my own data?**
A: Yes! Edit `frontend/src/utils/dummyData.js`

**Q: Is my data saved?**
A: No, it's all in memory. Refresh to get fresh data.

**Q: How many claims are there?**
A: 100 realistic sample claims with fraud patterns.

**Q: Can I add Gemini AI?**
A: Yes! Add `GEMINI_API_KEY` to `.env` file.

**Q: Does it work without Gemini?**
A: Yes! 100% functional without it.

---

## 📊 System Architecture

```
Your Computer
├─ Terminal 1
│  └─ Backend API (Port 8000)
│     └─ FastAPI Server
│        └─ Endpoints: /health, /docs, etc.
│
├─ Terminal 2
│  └─ Frontend (Port 3000)
│     └─ React App
│        ├─ Dashboard
│        ├─ Search
│        └─ Analysis
│
└─ Browser
   └─ http://localhost:3000 (Dashboard)
      ├─ Calls http://localhost:8000 (API)
      ├─ Displays 100+ claims
      ├─ Shows charts
      └─ Handles interactions
```

---

## 📚 Quick Reference

| Action | Command |
|--------|---------|
| **Start Backend** | `cd /home/labuser/Downloads/Insurance_fraud-detection-main && source venv/bin/activate && python scripts/start_api.py` |
| **Start Frontend** | `cd /home/labuser/Downloads/Insurance_fraud-detection-main/frontend && npm start` |
| **View Dashboard** | Open http://localhost:3000 |
| **View API Docs** | Open http://localhost:8000/docs |
| **Test API Health** | `curl http://localhost:8000/health` |
| **Stop Any Service** | Press Ctrl+C in that terminal |
| **Use Different Port** | `PORT=3001 npm start` or `python scripts/start_api.py --port 8001` |

---

## ✅ Success Checklist

- [x] Backend running on http://localhost:8000
- [x] Frontend running on http://localhost:3000
- [x] Dashboard loads in browser
- [x] Can see 100+ sample claims
- [x] Charts are displaying
- [x] Search works
- [x] Can click on claims to analyze
- [x] API docs available at /docs

---

## 🎉 You're Done!

You have successfully:
1. ✅ Started the backend API
2. ✅ Started the frontend dashboard
3. ✅ Opened the dashboard in your browser
4. ✅ Accessed all features

**Enjoy your fraud detection system!** 🚀

---

**Last Updated:** August 6, 2026  
**Status:** ✅ Ready to Use  
**Support:** See other .md files for detailed guides

