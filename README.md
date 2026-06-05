<<<<<<< HEAD
# AI 6G Digital Twin

## Project Overview

This project is an AI-powered telecom digital twin for intelligent handover prediction and KPI visualization. It integrates a 3D frontend with a Python-based ML backend, enabling real-time prediction of gNB assignment and confidence.

## Architecture

### Frontend
- `viewer.html`: Main dashboard UI with Three.js 3D visualization, Chart.js SINR chart, and KPI panel.
- `frontend/app.js`: ML backend integration logic that polls the FastAPI `/predict` endpoint and attaches prediction results to user objects.

### Backend
- `backend/api.py`: FastAPI server that
  - serves `viewer.html` at `/`
  - serves frontend assets from `/frontend`
  - exposes `POST /predict` for model inference
  - lazy-loads `backend/model.h5` when predictions are requested
- `backend/train_model.py`: TensorFlow training script that trains a small classifier on the telecom KPI dataset and saves `backend/model.h5`.
- `backend/requirements.txt`: Python dependencies required for the ML backend.

### Dataset
- `dataset/telecom_kpi_sample.csv`: Synthetic telecom KPI data used for model training.

### Optional / Legacy
- `main.py`: A separate simulator that generates `live_data.json` from user movement and KPI calculations. This is not required for the current ML frontend/backend flow.
- `src/`: Existing simulator module folder, not directly integrated into the current ML-enabled dashboard.

## Key Functionality

### Prediction Flow
1. The browser UI sends a payload of telecom KPIs to the backend.
2. FastAPI receives the request and loads `backend/model.h5` if available.
3. TensorFlow model predicts the best gNB index and confidence.
4. The frontend updates each user's `predictedGnb` and `predictionConfidence`.

### Visualization
- 3D user nodes change color based on SINR.
- Prediction labels display above users with `gNB:<n>` and confidence.
- Connection lines show current user-to-gNB assignments.
- Handover arrows appear when assignments change.
- SINR chart plots average SINR over time with second-based x-axis labels.
- KPI panel displays average SINR, throughput, latency, handovers, packet loss, and model status.

## File Summary

| File | Purpose |
|------|---------|
| `viewer.html` | Frontend 3D dashboard and UI logic |
| `frontend/app.js` | API polling and prediction integration |
| `backend/api.py` | FastAPI backend and prediction endpoint |
| `backend/train_model.py` | TensorFlow model training script |
| `backend/model.h5` | Saved trained TensorFlow model (generated after training) |
| `backend/requirements.txt` | Backend Python dependencies |
| `dataset/telecom_kpi_sample.csv` | Training dataset for the ML model |
| `main.py` | Legacy simulation script for `live_data.json` |
| `live_data.json` | Output from `main.py`, not required for ML flow |

## Run Instructions

### 1. Install dependencies
```powershell
python -m pip install -r backend/requirements.txt
```

### 2. Train the model
```powershell
python backend/train_model.py
```
This creates `backend/model.h5`.

### 3. Start the API + frontend server
```powershell
python -m uvicorn backend.api:app --reload
```

### 4. Open the UI
- Visit: `http://127.0.0.1:8000/`

## Notes

- `main.py` is optional and separate from the main ML-enabled workflow.
- The backend uses CORS to allow the frontend to call `/predict`.
- If `backend/model.h5` is missing, `/predict` returns a model-unavailable message and the UI falls back to heuristics.

## Future Enhancements
- Add additional prediction outputs such as future SINR, congestion risk, and packet loss.
- Integrate real telecom datasets such as DeepMIMO or O-RAN KPI traces.
- Add a reinforcement learning agent for handover optimization.
- Improve label placement and UI performance for larger user counts.

## Summary

This repo demonstrates a complete AI-backed 6G digital twin prototype, including a TensorFlow prediction backend and a real-time Three.js dashboard. It is built for resume-focused telecom AI / research projects and showcases end-to-end ML integration in a digital twin environment.
=======
🚀 AI-Driven 6G Network Digital Twin

This project simulates a real-time AI-native 6G network environment, modeling user mobility, signal conditions, and key network KPIs with live visualization.

🧠 Key Features
Real-time network simulation
Intelligent base station assignment
SINR-based modeling
KPI tracking & prediction
3D visualization (WebGL)
Dynamic handover simulation
📊 Metrics Modeled
📶 SINR (Signal-to-Interference-plus-Noise Ratio)
📡 Throughput (Shannon Capacity)
⏱ Latency (Load-aware model)
🔁 Handover events
📉 Packet loss estimation
📊 Cell load distribution
🔮 Predicted SINR (AI-inspired model)
🏗 System Architecture
Users → Signal Calculation → SINR → KPI Engine
        ↓                    ↓
   gNB Assignment      Throughput / Latency
        ↓                    ↓
   Handover Logic       KPI Aggregation
        ↓
   Real-Time JSON Output → 3D Dashboard
⚙️ How It Works
Simulates multiple users and base stations
Calculates signal strength + interference
Assigns best gNB dynamically
Computes KPIs in real time
Streams data to a live dashboard
▶️ Run the Simulation
python main.py

Then open:

viewer.html
📈 Output Example
Avg Throughput: ~30 Mbps
Avg Latency: ~10–12 ms
Dynamic handovers based on mobility
Real-time SINR fluctuations
🎯 Use Cases
AI-native network research
6G system modeling
Network optimization studies
Digital twin simulations
🚀 Future Improvements
Reinforcement learning for handover optimization
Integration with Sionna-based PHY simulation
Multi-cell interference modeling
Real AI-based prediction models
👨‍💻 Author

Nithish J
M.Tech – AI-native 6G Networks
>>>>>>> 6290d18100c2409c61a641982905e92fdd9e28e6
