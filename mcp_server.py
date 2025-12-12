# mcp_server.py
# MCP-style lightweight agent server (no external MCP dependency)

from flask import Flask, request, jsonify
import numpy as np
import pandas as pd
import joblib

from src.utils import add_engineered_features, FEATURES, simple_recommendations

app = Flask(__name__)

@app.route("/predict_health", methods=["POST"])
def predict_health():
    data = request.json

    bundle = joblib.load("model.joblib")
    model = bundle["model"]
    classes = bundle["classes"]

    df = pd.DataFrame([data])
    df = add_engineered_features(df)
    X = df[FEATURES].values

    proba = model.predict_proba(X)[0]
    pred_idx = int(np.argmax(proba))
    pred = classes[pred_idx]

    recs = simple_recommendations(df.iloc[0])

    return jsonify({
        "prediction": pred,
        "probabilities": {c: float(p) for c, p in zip(classes, proba)},
        "recommendations": recs
    })

if __name__ == "__main__":
    app.run(port=3333)
