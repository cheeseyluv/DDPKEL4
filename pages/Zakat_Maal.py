import streamlit as st
from datetime import datetime

st.title("💰 Zakat Maal (Harta)")

# Input harga emas
harga_emas = st.number_input("Harga emas per gram hari ini (Rp)", value=1500000, step=10000)

st.subheader("Harta yang dimiliki")
tabungan = st.number_input("Tabungan / deposito (Rp)", value=0, step=100000)
emas_gram = st.number_input("Emas yang dimiliki (gram)", value=0.0, step=0.1)
aset_lain = st.number_input("Aset lain (investasi, piutang, dll) (Rp)", value=0, step=100000)
utang = st.number_input("Utang jatuh tempo (Rp)", value=0, step=100000)

if "riwayat" not in st.session_state:
    st.session_state["riwayat"] = []

# Tambahan pilihan Haul biar makin lengkap dan mantap
sudah_haul = st.checkbox("Apakah harta di atas sudah tersimpan selama minimal 1 tahun (haul)?")

if st.button("Cek Nisab & Hitung"):
    if not sudah_haul:
        st.warning("Peringatan: Harta wajib dizakati jika sudah mencapai haul (milik penuh selama 1 tahun hijriah).")
    
    # Total nilai harta bersih (harta - utang)
    total_harta = tabungan + (emas_gram * harga_emas) + aset_lain - utang
    nisab = 85 * harga_emas  # Nisab senilai 85 gram emas
    
    st.write(f"Total Harta Bersih: Rp {total_harta:,.0f}")
    st.write(f"Nisab saat ini (85 gram): Rp {nisab:,.0f}")
    
    if total_harta >= nisab:
        if sudah_haul:
            zakat = total_harta * 0.025
            st.success(f"Alhamdulillah, harta sudah mencapai nisab dan haul. Zakat yang harus dikeluarkan: **Rp {zakat:,.0f}**")
            st.session_state["riwayat"].append({
                "Waktu": datetime.now().strftime("%d-%m-%Y %H:%M"),
                "Jenis": "Zakat Maal",
                "Keterangan": f"Harta bersih Rp {total_harta:,.0f}",
                "Nominal (Rp)": float(zakat),
            })   
        else:
            st.info("Harta sudah mencapai nisab, namun belum memenuhi syarat haul (1 tahun).")
    else:
        st.info("Harta belum mencapai nisab (batas minimal wajib zakat).")
