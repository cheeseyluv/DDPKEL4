import streamlit as st

# Konfigurasi halaman wajib ditaruh paling atas
st.set_page_config(
    page_title="Kalkulator Zakat & Infaq",
    page_icon="💰",
    layout="wide"
)

# Daftarkan 4 halaman yang kalian miliki
edukasi_page = st.Page("pages/Edukasi.py", title="Edukasi", icon="📖", default=True)
riwayat_page = st.Page("pages/Riwayat.py", title="Riwayat & Infaq", icon="📊")
zakat_fitrah_page = st.Page("pages/Zakat_Fitrah.py", title="Zakat Fitrah", icon="🌾")
zakat_maal_page = st.Page("pages/Zakat_Maal.py", title="Zakat Maal", icon="💰")

# 3. Buat navigasi dengan label "MENU" di atasnya
pg = st.navigation({
    "MENU": [
        edukasi_page,
        riwayat_page,
        zakat_fitrah_page,
        zakat_maal_page,
    ]
})

# Jalankan navigasi Streamlit
pg.run()
