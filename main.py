from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import joblib
import utils

app = FastAPI(title="ALHA ML Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modeli yükle
model = joblib.load("model.joblib")

# 🔹 FRONTEND ile UYUMLU ama UTILS'e uygun input
class HealthInput(BaseModel):
    age: int
    height_cm: float
    weight_kg: float
    steps_per_day: int
    sleep_hours: float
    water_ml: int

@app.post("/predict")
def predict_health(data: HealthInput):
    import pandas as pd

    # 1. JSON → DataFrame
    df = pd.DataFrame([data.dict()])

    # 2. BMI ekle
    df = utils.add_engineered_features(df)

    # 3. Modele gidecek X
    X = df[utils.FEATURES].values

    # 4. Predict (HATA VARSA JSON OLARAK DÖN)
    try:
        pred = model.predict(X)[0]
    except Exception as e:
        return {
            "ERROR": str(e),
            "SHAPE": X.shape,
            "COLUMNS": list(df.columns)
        }

    label_map = {
        0: "Low",
        1: "Needs Improvement",
        2: "Balanced"
    }

    return {
        "prediction": label_map.get(int(pred), str(pred))
    }
