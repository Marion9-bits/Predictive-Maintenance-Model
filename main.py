from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
from model_loader import load_model
from ml.features import create_features

app = FastAPI()
model = load_model()

class SensorData(BaseModel):
    temperature: float
    ambient_temp: float
    pressure: float
    load: float
    vibration: float
    rpm: float

@app.post("/predict")
def predict(data: SensorData):
    df = pd.DataFrame([data.dict()])
    df = create_features(df)

    prediction = model.predict(df)[0]
    probability = model.predict_proba(df)[0][1]

    return {
        "failure_prediction": int(prediction),
        "failure_probability": float(probability)
    }