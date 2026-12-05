import streamlit as st
from datetime import datetime

st.title("🌾 Zakat Fitrah")

if "riwayat" not in st.session_state:
    st.session_state["riwayat"] = []

KG_PER_JIWA = 2.5  # takaran beras per jiwa

jumlah = st.number_input("Jumlah anggota keluarga (jiwa)", min_value=1, value=4, step=1)
harga = st.number_input("Harga beras per kg (Rp)", min_value=0, value=15000, step=500)

if st.button("Hitung Zakat Fitrah"):
    total_beras = jumlah * KG_PER_JIWA
    total_uang = total_beras * harga

    st.success(f"Total zakat fitrah: *Rp {total_uang:,.0f}*")
    st.write(f"Setara beras: *{total_beras:g} kg* ({KG_PER_JIWA} kg × {jumlah} jiwa)")
    st.write(f"Per jiwa: Rp {KG_PER_JIWA * harga:,.0f}")

    st.session_state["riwayat"].append({
        "Waktu": datetime.now().strftime("%d-%m-%Y %H:%M"),
        "Jenis": "Zakat Fitrah",
        "Keterangan": f"{jumlah} jiwa, beras Rp {harga:,.0f}/kg",
        "Nominal (Rp)": float(total_uang),
    })
