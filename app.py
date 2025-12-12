

import streamlit as st
import numpy as np, joblib, pandas as pd
from src.utils import add_engineered_features, simple_recommendations, FEATURES
st.markdown("### 🤖 ALHA 2.0 — AI Agent (MCP-style)")
st.caption("Frontend: Streamlit • Backend: Agent Server • Model: ML")


@st.cache_resource
def load_model():
    bundle = joblib.load("model.joblib")
    return bundle["model"], list(bundle["classes"])

st.set_page_config(page_title="AI Health Assistant", page_icon="🩺", layout="centered")
st.title("🧠 AI-Based Personal Health Assistant")
st.write("Günlük verilerini gir; wellness level tahmini ve kişisel öneriler al.")

col1, col2 = st.columns(2)
with col1:
    age = st.number_input("Age", 18, 90, 22)
    height = st.number_input("Height (cm)", 140, 210, 170)
    weight = st.number_input("Weight (kg)", 40, 180, 70)
with col2:
    steps  = st.number_input("Steps / day", 0, 30000, 5000, step=500)
    sleep  = st.number_input("Sleep (hours)", 0.0, 16.0, 7.0, step=0.5)
    water  = st.number_input("Water (ml)", 0, 6000, 1500, step=100)

if st.button("🔮 Predict"):
    row = pd.DataFrame([{
        "age": age, "height_cm": height, "weight_kg": weight,
        "steps_per_day": steps, "sleep_hours": sleep, "water_ml": water
    }])
    row = add_engineered_features(row)
    X = row[FEATURES].values

    try:
        model, classes = load_model()
        proba = model.predict_proba(X)[0]
        pred_idx = int(np.argmax(proba))
        pred = classes[pred_idx]

        st.subheader(f"Prediction: **{pred}**")
        st.write({c: f"{p*100:.1f}%" for c, p in zip(classes, proba)})

        st.markdown("### ✅ Recommendations")
        st.success("Analysis completed by Zerda AI Agent")

        for tip in simple_recommendations(row.iloc[0]):
            st.write(f"• {tip}")
    except FileNotFoundError:
        st.error("model.joblib bulunamadı. Önce `python src/train.py` çalıştır.")
