# AI-Based Personal Health Assistant (Midterm Report)

**Student:** <Your Name>  
**Course / Term:** <Course Code> / <Term>  
**Supervisor:** <Supervisor Name>  

## 1. Objective
Design a lightweight ML system that predicts a user’s wellness level from simple daily inputs and provides actionable recommendations.

## 2. Motivation
Wearables ve kapsamlı sağlık verisi olmadan da kısa dönüt sağlayan yazılım tabanlı bir yaklaşım. Hızlı prototip + ileride gerçek veriye geçiş.

## 3. Data & Labels
Inputs: age, height_cm, weight_kg, steps_per_day, sleep_hours, water_ml.  
Engineered: BMI.  
Labels: Heuristic score -> qcut ile üç sınıf (Low / Needs-Improvement / Balanced).

## 4. Methodology
- Preprocessing: Standardization (mean-variance).
- Models: Logistic Regression (baseline) + RandomForest (benchmark).
- Split: 80/20 stratified.
- Metrics: Accuracy, Macro-F1, Macro ROC-AUC (OvR).
- UI: Streamlit app with probability outputs and rule-based recommendations.

## 5. Results (Expected)
- Baseline ACC ≈ 0.80+, Macro-F1 ≈ 0.80 civarı (sentetik veri).
- Confusion Matrix ve ROC-AUC görselleri (assets/).

## 6. Deliverables
- Source code + saved model (`model.joblib`).
- Metrics CSV + figures.
- Streamlit demo screenshots.

## 7. Limitations
Heuristik etiketler genelleme problemi yaratabilir. Kişisel sağlık tavsiyesi değildir (disclaimer).

## 8. Future Work
Gerçek dataset entegrasyonu, model kalibrasyonu, özellik ablation, trend analizi (haftalık/aylık).

## 9. Tools
Python, scikit-learn, pandas, Streamlit, joblib, matplotlib.
