
import pandas as pd
import tensorflow as tf
from sklearn.model_selection import train_test_split
from pathlib import Path

# Resolve paths relative to this script so it can be run from any cwd
ROOT = Path(__file__).resolve().parent.parent
DATASET = ROOT / 'dataset' / 'telecom_kpi_sample.csv'
OUT_MODEL = Path(__file__).resolve().parent / 'model.h5'

if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")

df = pd.read_csv(DATASET)

X = df[[
    'distance',
    'sinr',
    'throughput',
    'latency',
    'packet_loss',
    'load'
]]

y = df['best_gnb']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(6,)),
    tf.keras.layers.Dense(32, activation='relu'),
    tf.keras.layers.Dense(16, activation='relu'),
    tf.keras.layers.Dense(3, activation='softmax')
])

model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])

model.fit(X_train, y_train, epochs=20, validation_data=(X_test, y_test))

model.save(OUT_MODEL)

print(f'Model trained and saved to {OUT_MODEL}')
