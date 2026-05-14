import streamlit as st
import joblib
import numpy as np

st.set_page_config(page_title="Diyabet Teşhis Asistanı", page_icon="🩺")

st.title("🩺 Diyabet Teşhis Asistanı")
st.markdown("Aşağıdaki bilgileri gir, diyabet riskini öğren.")

@st.cache_resource
def load_model():
    return joblib.load('diyabet_model.pkl')

model = load_model()

st.subheader("📊 Bilgilerini Gir")

col1, col2 = st.columns(2)

with col1:
    hamilelik = st.number_input("Hamilelik Sayısı", min_value=0, max_value=20, value=0)
    glukoz = st.number_input("Glukoz (Kan Şekeri)", min_value=0, max_value=200, value=100)
    tansiyon = st.number_input("Kan Basıncı (Büyük)", min_value=0, max_value=150, value=70)
    cilt = st.number_input("Cilt Kalınlığı (mm)", min_value=0, max_value=100, value=20)

with col2:
    insulin = st.number_input("İnsülin Seviyesi", min_value=0, max_value=900, value=80)
    vki = st.number_input("Vücut Kitle İndeksi (VKİ)", min_value=0.0, max_value=70.0, value=25.0, step=0.1)
    soy_agaci = st.number_input("Soy Ağacı Etkisi", min_value=0.0, max_value=3.0, value=0.5, step=0.1)
    yas = st.number_input("Yaş", min_value=0, max_value=120, value=30)

if st.button("🔍 Teşhis Al", type="primary"):
    input_data = np.array([[
        hamilelik, glukoz, tansiyon, cilt, insulin, vki, soy_agaci, yas
    ]])
    
    prediction = model.predict(input_data)[0]
    
    if prediction == 1:
        st.error("⚠️ **Dikkat:** Yüksek diyabet riski tespit edildi. Bir doktora görünmen önerilir.")
    else:
        st.success("✅ **İyi haber:** Düşük diyabet riski tespit edildi.")
    
    st.info("💡 Bu tahmin yapay zeka modeli tarafından yapılmıştır. Kesin teşhis için doktora danışın.")