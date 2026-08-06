# ⚡ Quick Start - 3 Minutes

## 1️⃣ Setup Environment
```bash
cd /home/labuser/Downloads/Insurance_fraud-detection-main
source venv/bin/activate

# Copy & edit config
cp .env.example .env
# Add your Gemini API key to .env
```

## 2️⃣ Install Dependencies
```bash
pip install python-dotenv fastapi uvicorn pydantic google-generativeai pandas numpy faker
```

## 3️⃣ Start API Server
```bash
python scripts/start_api.py
```

## 4️⃣ Start Frontend (in another terminal)
```bash
cd frontend
npm install
npm start
```

## 5️⃣ Access System
- **Dashboard:** http://localhost:3000
- **API Docs:** http://localhost:8000/docs

---

## 🎯 What You'll See

✅ **Dashboard with 100 dummy claims**  
✅ **Interactive charts & statistics**  
✅ **Risk assessment for each claim**  
✅ **Fraud ring detection**  
✅ **Feature importance visualization**  
✅ **Search & filter capabilities**  

---

## 🔑 Get Gemini API Key

1. Visit: https://ai.google.dev/
2. Click "Get API Key"
3. Select your project
4. Copy key to `.env`

```
GEMINI_API_KEY=your-key-here
```

---

## 📝 Test It

```bash
# Check API is running
curl http://localhost:8000/health

# Open browser to see dashboard
# Search for a claim like: CLM_00001
```

---

## 🆘 Issues?

| Problem | Solution |
|---------|----------|
| Port 8000 in use | `python scripts/start_api.py --port 8001` |
| npm not found | `npm install -g npm` |
| No claims showing | Refresh browser, check console (F12) |
| API key error | Make sure key is in `.env` |

---

**Done! Now explore the dashboard.** 🎉

See `SETUP_GUIDE.md` for detailed documentation.
