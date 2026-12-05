import streamlit as st

# Konfigurasi halaman wajib ditaruh paling atas
st.set_page_config(
    page_title="Kalkulator Zakat & Infaq",
    page_icon="💰",
    layout="wide"
)

# TARUH KODE CSS BARU DI SINI
st.markdown("""
    <style>
    /* Menghilangkan latar belakang putih pada seluruh elemen utama Streamlit */
    .stApp, div[data-testid="stMain"], section[data-testid="stMain"] {
        background-color: #FDFBF7 !important;
    }
    
    /* Memaksa kontainer halaman ikut transparan dan menyatu warnanya */
    .block-container {
        background-color: #FDFBF7 !important;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <style>
    /* Mengubah warna background utama aplikasi */
    .stApp {
        background-color: #FDFBF7;
        color: #2C1E1A;
    }
    
    /* Mengubah warna background sidebar */
    [data-testid="stSidebar"] {
        background-color: #3D2B24;
    }
    
    /* Mengubah warna teks di dalam sidebar jadi putih/terang agar kontras */
    [data-testid="stSidebar"] span, [data-testid="stSidebar"] p, [data-testid="stSidebar"] div {
        color: #FDFBF7 !important;
    }

    /* Styling tombol agar senada dengan warna emas */
    .stButton>button {
        background-color: #C5A059;
        color: white;
        border-radius: 8px;
        border: none;
    }
    </style>
""", unsafe_allow_html=True)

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