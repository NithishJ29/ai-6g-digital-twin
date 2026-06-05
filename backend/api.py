from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import tensorflow as tf
import numpy as np
from pathlib import Path

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Project root
ROOT = Path(__file__).resolve().parent.parent
FRONTEND_DIR = ROOT / 'frontend'
MODEL_PATH = Path(__file__).resolve().parent / 'model.h5'

# Serve the frontend folder at /frontend and viewer.html at /
if FRONTEND_DIR.exists():
    app.mount('/frontend', StaticFiles(directory=str(FRONTEND_DIR)), name='frontend')


@app.get('/')
def index():
    # serve the top-level viewer.html so opening http://host:port/ loads the UI
    p = ROOT / 'viewer.html'
    if p.exists():
        return FileResponse(p)
    return {"error": "viewer.html not found"}


model = None


def load_model_if_available():
    global model
    if model is None and MODEL_PATH.exists():
        try:
            model = tf.keras.models.load_model(str(MODEL_PATH))
            print('Loaded model:', MODEL_PATH)
        except Exception as e:
            print('Failed to load model:', e)


class KPI(BaseModel):
    distance: float
    sinr: float
    throughput: float
    latency: float
    packet_loss: float
    load: float


@app.post('/predict')
def predict(data: KPI):
    load_model_if_available()

    x = np.array([[
        data.distance,
        data.sinr,
        data.throughput,
        data.latency,
        data.packet_loss,
        data.load
    ]], dtype=np.float32)

    if model is None:
        return {"error": "model not available; train model and restart or place model.h5 in backend/"}

    pred = model.predict(x)
    best_gnb = int(np.argmax(pred, axis=1)[0])
    confidence = float(np.max(pred))

    return {"best_gnb": best_gnb, "confidence": confidence}
