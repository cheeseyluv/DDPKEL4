import streamlit as st
import pandas as pd
from datetime import datetime

st.title("📊 Riwayat & Infaq Tambahan")

if "riwayat" not in st.session_state:
    st.session_state["riwayat"] = []

# ---------- Kalkulator Infaq ----------
st.subheader("Kalkulator Infaq Tambahan")
col1, col2 = st.columns(2)
with col1:
    penghasilan = st.number_input("Penghasilan per bulan (Rp)", min_value=0, value=0, step=100000)
with col2:
    persen = st.slider("Persentase infaq (%)", 1, 20, 5)

if st.button("Hitung & Catat Infaq"):
    infaq = penghasilan * persen / 100
    st.success(f"Infaq {persen}% dari penghasilan: *Rp {infaq:,.0f}*")
    st.session_state["riwayat"].append({
        "Waktu": datetime.now().strftime("%d-%m-%Y %H:%M"),
        "Jenis": "Infaq",
        "Keterangan": f"{persen}% dari Rp {penghasilan:,.0f}",
        "Nominal (Rp)": float(infaq),
    })

st.divider()

# ---------- Rekap ----------
st.subheader("Rekap Perhitungan")
if st.session_state["riwayat"]:
    df = pd.DataFrame(st.session_state["riwayat"])
    st.dataframe(df, use_container_width=True)

    st.write("*Total per jenis:*")
    st.bar_chart(df.groupby("Jenis")["Nominal (Rp)"].sum())
    st.metric("Total keseluruhan", f"Rp {df['Nominal (Rp)'].sum():,.0f}")

    c1, c2 = st.columns(2)
    with c1:
        st.download_button(
            "Unduh CSV", df.to_csv(index=False).encode("utf-8"),
            file_name="riwayat_zakat.csv", mime="text/csv",
        )
    with c2:
        if st.button("Hapus semua riwayat"):
            st.session_state["riwayat"] = []
            st.rerun()
else:
    st.info("Belum ada perhitungan. Coba hitung zakat fitrah, zakat maal, atau infaq dulu.")
