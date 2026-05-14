from pydantic import BaseModel

class SensorData(BaseModel):
    temperature: float
    ambient_temp: float
    pressure: float
    load: float
    vibration: float
    rpm: float


class PredictionResponse(BaseModel):
    failure_prediction: int
    failure_probability: float