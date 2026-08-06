# 🚀 Quick Start Guide — New Features

## 30-Second Setup

### Terminal 1: Start Backend
```bash
cd /home/labuser/Downloads/insurance-fraud-detection-main
source venv/bin/activate
python scripts/start_api.py
```
✅ API running at `http://localhost:8000`

### Terminal 2: Start Frontend
```bash
cd /home/labuser/Downloads/insurance-fraud-detection-main/frontend
npm install  # (first time only)
npm start
```
✅ App running at `http://localhost:3000`

---

## What's New

### 1️⃣ Minimizable AI Chatbot (Bottom-Right)
- **Click** the purple chat bubble to open
- **Type** your fraud detection questions
- **Minimize** with the "−" button to collapse to icon
- **Close** with "✕" to hide completely

**Without Gemini API**: Responds with smart fallback answers
**With Gemini API**: Real AI responses (add `GEMINI_API_KEY` to `.env`)

---

### 2️⃣ Interactive 3D Visualization
- **Navigate to**: Dashboard → "3D Visualization" tab
- **Drag** with mouse to rotate the 3D point cloud
- **Scroll** to zoom in/out
- **Right-drag** to pan
- **Hover** over points to see claim details (ID, risk %, amount)

🟢 Green points = Low risk  
🟡 Yellow points = Medium risk  
🔴 Red points = High risk

---

### 3️⃣ Fraud Ring Network Graph
- **Navigate to**: Dashboard → "Fraud Ring" tab
- **Interactive Layout**: Nodes push away from each other (physics simulation)
- **Drag nodes** to reposition them
- **Hover over nodes** to highlight all connections
- **See animated particles** flowing along edges when hovering

Shows the suspect claim (red) and related claims (orange) in its network.

---

### 4️⃣ Interactive Charts on Dashboard
- **Risk Distribution**: Pie chart showing breakdown of low/medium/high risk
- **Fraud Trend**: Stacked bar chart of fraud vs. safe claims by month
- **Provider Analysis**: Top 10 providers ranked by claims and fraud rate
- **Hover** any chart element to see exact values in a tooltip

All charts are fully responsive and themed with the app's purple gradient.

---

## Enable Real Gemini AI (Optional)

### Get API Key
1. Go to https://ai.google.dev/
2. Click "Get API Key" and create a free key

### Add to Project
```bash
cd /home/labuser/Downloads/insurance-fraud-detection-main

# Create .env file
cp .env.example .env

# Edit .env and add your key:
# GEMINI_API_KEY=your-key-here

# Restart the API
# (Ctrl+C the running server and run `python scripts/start_api.py` again)
```

Now the chatbot and investigation agent use real Gemini AI responses.

---

## Test Each Feature

### Test Chatbot
1. Open `http://localhost:3000`
2. Click the purple chat bubble (bottom-right)
3. Type: "What are fraud indicators?"
4. See response (fallback or real AI depending on Gemini key)
5. Click "−" to minimize, "✕" to close, chat bubble to reopen

### Test 3D Visualization
1. Click "3D Visualization" in navigation
2. Drag mouse to rotate the 3D cloud
3. Scroll to zoom
4. Hover over any point to see claim details

### Test Fraud Ring Network
1. Click "Fraud Ring" in navigation
2. You'll see a central claim (red) with related claims (orange)
3. Drag nodes to rearrange
4. Hover over nodes to highlight connections

### Test Dashboard Charts
1. Click "Dashboard" in navigation
2. Scroll to see interactive charts:
   - Pie chart (risk distribution)
   - Bar chart (fraud trend by month)
   - Dual-axis bar chart (provider stats)
3. Hover over any chart element to see tooltips

---

## Common Tasks

### Restart Backend Only
```bash
# In backend terminal
Ctrl+C  # Stop current server
python scripts/start_api.py  # Restart
```

### Restart Frontend Only
```bash
# In frontend terminal
Ctrl+C  # Stop dev server
npm start  # Restart
```

### View API Documentation
- Open `http://localhost:8000/docs` in browser
- Interactive Swagger UI for testing endpoints
- Try POST `/api/chat` to test the new chatbot endpoint

### Check Backend Logs
```bash
curl http://localhost:8000/health  # Health check
curl http://localhost:8000/api/chat -X POST \
  -H "Content-Type: application/json" \
  -d '{"message": "test"}'  # Test chat
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| API won't start | Run `source venv/bin/activate` first |
| Port 8000 in use | `lsof -ti:8000 \| xargs kill -9` |
| Port 3000 in use | `lsof -ti:3000 \| xargs kill -9` |
| npm packages missing | Run `npm install` in `frontend/` directory |
| Chatbot not responding | Check browser console (F12) for errors |
| 3D visualization blank | Try different browser (Chrome/Firefox) |
| Charts not rendering | Refresh browser (Ctrl+R or Cmd+R) |

---

## Full Documentation
See `IMPLEMENTATION_COMPLETE.md` for detailed technical docs and file changes.

---

**Ready to go!** 🎉  
Start both terminals and open `http://localhost:3000` in your browser.
