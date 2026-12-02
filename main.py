from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()
model = joblib.load("regression.joblib")

class Features(BaseModel):
    taille: float
    chambres: int
    jardin: int

@app.post("/predict")
def predict(features: Features):
    X = np.array([[features.taille, features.chambres, features.jardin]])
    prediction = model.predict(X)
    return {"y_pred": float(prediction[0])}