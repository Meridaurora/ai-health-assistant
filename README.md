# AI-Based Personal Health Assistant

**Amaç:** Basit günlük girdilerden (age, height, weight, steps, sleep, water) kullanıcının *wellness level* durumunu (Low / Needs-Improvement / Balanced) tahmin etmek ve davranışa göre kısa öneriler sunmak.

## Hızlı Başlangıç
```bash
pip install -r requirements.txt
python src/train.py          # modeli eğitir ve model.joblib üretir
streamlit run app.py         # arayüzü başlatır
```

## Yapı
- `src/train.py` — veri oluşturma/yükleme, eğitim, metrikler ve confusion matrix görselleri
- `src/utils.py` — özellik mühendisliği (BMI) ve öneri kuralları
- `app.py` — Streamlit arayüz (tahmin + olasılıklar + öneriler)
- `assets/` — metrik CSV ve görseller
- `data/health_sample.csv` — yoksa sentetik veri otomatik üretilir

## Notlar
- Etiketler heuristikten türetilir; gerçek veriyle değiştirilebilir.
- Baseline Logistic Regression; karşılaştırma için RandomForest metrikleri de verilir.
- Gelecek işler: gerçek dataset, model kalibrasyonu, feature ablation, trend analizi.

# AI Health Assistant (ALHA)

AI Health Assistant (ALHA) is an educational prototype designed to analyze general lifestyle indicators 
using machine learning and rule-based logic.

## Project Purpose
This project was developed for educational and research purposes only.  
It does **not** provide medical advice, diagnosis, or treatment.

## Features
- Machine learning–based lifestyle classification
- Feature engineering including BMI calculation
- Rule-based general lifestyle recommendations
- FastAPI backend serving RESTful prediction endpoints
- Web-based frontend built with HTML, CSS, and JavaScript

## Technologies
- Python, scikit-learn, Pandas, NumPy
- FastAPI
- HTML, CSS, JavaScript

## Data & Ethics
- Uses anonymized, non-sensitive sample data
- No real patient data is included
- Fully compliant with ethical and legal standards

## Disclaimer
This project is for **informational purposes only** and should not be used as a substitute 
for professional medical advice or diagnosis.
