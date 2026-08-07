# Insurance Fraud Detection System

This repository contains a demo-style insurance fraud detection application with a layered ML pipeline, a FastAPI backend, and a React frontend. The project combines simulated claim data, graph-based fraud ring analysis, explainability, and an AI chat assistant.

## What is in this repo

- A Python-based fraud detection pipeline under [src](src)
- A FastAPI backend in [api](api)
- A React dashboard in [frontend](frontend)
- Training and startup scripts in [scripts](scripts)
- Generated data and model artifacts under [data](data)

## Project structure

```text
.
├── api/
│   ├── main.py
│   ├── models.py
│   └── __init__.py
├── data/
│   ├── models/
│   └── simulated/
├── frontend/
│   ├── package.json
│   ├── public/
│   └── src/
│       ├── App.js
│       ├── components/
│       ├── index.js
│       └── utils/
├── scripts/
│   ├── generate_data.py
│   ├── start_api.py
│   └── train_models.py
├── src/
│   ├── config.py
│   ├── layer1_data/
│   ├── layer2_graph/
│   ├── layer3_ml/
│   ├── layer4_explainability/
│   ├── layer5_agent/
│   └── orchestration/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── setup.py
└── README.md
```

## Main components

- [src/layer1_data](src/layer1_data): data generation and loading for claims
- [src/layer2_graph](src/layer2_graph): graph construction and entity resolution
- [src/layer3_ml](src/layer3_ml): GNN fraud detection and LightGBM leakage prediction
- [src/layer4_explainability](src/layer4_explainability): SHAP and graph explainability helpers
- [src/layer5_agent](src/layer5_agent): investigation agent logic
- [src/orchestration](src/orchestration): inference pipeline orchestration
- [api/main.py](api/main.py): FastAPI endpoints for chat, analysis, and claims data
- [frontend/src/components](frontend/src/components): dashboard, 3D visualization, fraud ring graph, and chatbot UI

## Setup

### Prerequisites

- Python 3.10+
- Node.js 18+
- A Gemini API key if you want the AI chat features to work

### 1. Backend

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in the project root with at least:

```bash
GEMINI_API_KEY=your-key-here
API_HOST=0.0.0.0
API_PORT=8000
```

Start the API:

```bash
python scripts/start_api.py
```

The API will be available at http://localhost:8000 and the Swagger docs at http://localhost:8000/docs.

### 2. Frontend

```bash
cd frontend
npm install
npm start
```

The frontend will be available at http://localhost:3000.

## Training the models

If you want to regenerate the simulated data and train the ML models:

```bash
python scripts/train_models.py --generate-data
```

## Useful endpoints

- `GET /health`
- `GET /api/claims`
- `POST /api/chat`
- `GET /fraud-detection/statistics`
- `POST /fraud-detection/analyze`
- `POST /api/analyze-text`

## Notes

- The current project uses simulated insurance claim data and a demo-oriented setup.
- Some features, especially the AI assistant, depend on a valid Gemini API key.
- The repository is organized around the layered architecture shown above rather than a single monolithic module.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
