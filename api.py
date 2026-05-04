from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pickle
import pandas as pd

app = FastAPI()

# ✅ CORS FIX (IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# LOAD FILES
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

cols = ["amount","device_trust_score","velocity_last_24h","cardholder_age"]

# FUNCTION
def fraud_prediction(data):
    df = pd.DataFrame([data])

    df[cols] = scaler.transform(df[cols])

    prob = model.predict_proba(df)[0][1]

    if prob > 0.7:
        result = "🚨 High Risk - Block Transaction"
    elif prob > 0.3:
        result = "⚠ Suspicious - Verify User"
    else:
        result = "✅ Legitimate Transaction"

    return prob, result

# API ROUTE
@app.post("/predict")
def predict(data: dict):

    prob, result = fraud_prediction(data)

    return {
        "probability": float(prob),
        "result": result
    }