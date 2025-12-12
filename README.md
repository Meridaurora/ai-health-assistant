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
