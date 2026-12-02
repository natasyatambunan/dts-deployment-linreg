import pickle
from pathlib import Path
import streamlit as st

st.title("Prediksi Biaya Asuransi")

@st.cache_resource
def load_model():
    with open(Path(__file__).parent / "model.pkl", "rb") as f:
        return pickle.load(f, encoding="bytes")

model = load_model()

age = st.number_input("Usia", min_value=0, max_value=120, value=20, step=1)
sex = st.selectbox("Jenis Kelamin", ["Laki-laki", "Perempuan"])
smoker = st.selectbox("Perokok", ["Ya", "Tidak"])

if st.button("Prediksi Sekarang"):
    sex_enc = [0, 1] if sex == "Laki-laki" else [1, 0]
    smoker_enc = [0, 1] if smoker == "Ya" else [1, 0]
    data = [int(age)] + sex_enc + smoker_enc
    cost = round(model.predict([data])[0], 2)
    st.success(f"Estimasi biaya asuransi Anda adalah USD {cost}")
    st.write(f"Usia: {age} tahun | Jenis kelamin: {sex} | Perokok: {smoker}")