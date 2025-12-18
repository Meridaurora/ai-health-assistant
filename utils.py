import numpy as np
import pandas as pd

# Modelde kullanılacak özellikler
FEATURES = ["age","height_cm","weight_kg","steps_per_day","sleep_hours","water_ml","bmi"]

def add_engineered_features(df: pd.DataFrame) -> pd.DataFrame:
    """BMI gibi türetilmiş özellikleri ekler."""
    df = df.copy()
    h_m = df["height_cm"] / 100.0
    df["bmi"] = df["weight_kg"] / np.maximum(h_m**2, 1e-6)
    return df

def simple_recommendations(row: pd.Series) -> list[str]:
    """Basit kural tabanlı öneriler üretir."""
    recs = []
    if row.get("sleep_hours", 0) < 7:
        recs.append("Bugün en az 7 saat uyumayı hedefle.")
    if row.get("steps_per_day", 0) < 6000:
        recs.append("20–30 dakika tempolu yürüyüş ekle.")
    if row.get("water_ml", 0) < 2000:
        recs.append("Su tüketimini 2 litre üzerine çıkar.")
    if row.get("bmi", 0) >= 25:
        recs.append("Haftada 3 gün hafif/orta egzersiz planla.")
    if not recs:
        recs.append("Rutinini koru — denge iyi görünüyor!")
    return recs
