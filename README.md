# 🩺 Diyabet Risk Değerlendirme Sistemi

Diyabet riskini 8 tıbbi değer ile hesaplayan makine öğrenmesi tabanlı uygulama.

🔗 **Canlı Uygulama:** [diyabet-asistani.streamlit.app](https://diyabet-asistani.streamlit.app)

---

## 📋 Özellikler

- 8 tıbbi değer ile risk hesaplama
- Random Forest makine öğrenmesi modeli
- %76 model doğruluğu
- Tahmin güven seviyesi göstergesi

---

## 📝 Formda Girilen Değerler

| Alan | Normal Değer |
|------|--------------|
| Hamilelik Sayısı | - |
| Glukoz (Kan Şekeri) | 70-99 |
| Kan Basıncı | 120/80 altı |
| Cilt Kalınlığı | - |
| İnsülin Seviyesi | 80-100 |
| Vücut Kitle İndeksi (VKİ) | 18.5-24.9 |
| Soy Ağacı Etkisi | 0-2 |
| Yaş | - |

---

## 🛠️ Teknolojiler

Python, Streamlit, Scikit-learn, Pandas, NumPy, Joblib

---

## 📊 Veri Seti

PIMA Indians Diabetes Dataset (768 hasta, 8 özellik)

---

## 🚀 Çalıştırma

```bash
git clone https://github.com/uludaghamza98-web/diyabet-asistani.git
cd diyabet-asistani
pip install -r requirements.txt
streamlit run app.py
```

⚠️ Uyarı
Yapay zeka asistanıdır, doktor değildir. Kesin teşhis için doktora danışın.
👨‍💻 Hazırlayan
Hamza Uludağ
Makine Öğrenmesi Dersi Projesi

📜 Lisans
MIT License - Kullanımı serbesttir.

