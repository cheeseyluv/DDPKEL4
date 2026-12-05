import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Kalkulator Zakat & Infaq",
    page_icon="💰",
    layout="wide"
)

# --- KONTEN UTAMA ---
st.title("📖 Edukasi & Panduan Zakat")
tab1, tab2, tab3, tab4 = st.tabs(["Apa itu Zakat", "Syarat Wajib", "Tabel Nisab", "Waktu Penting"])

with tab1:
    st.subheader("Pengertian")
    st.write(
        "Zakat adalah harta yang wajib dikeluarkan oleh muslim yang mampu untuk diberikan "
        "kepada golongan yang berhak menerimanya (mustahik). Zakat merupakan salah satu rukun Islam."
    )
    st.subheader("Dua jenis zakat")
    st.markdown(
        "- **Zakat Fitrah**: dikeluarkan menjelang Idulfitri, per jiwa.\n"
        "- **Zakat Maal**: zakat atas harta yang telah memenuhi nisab dan haul."
    )
    st.subheader("Golongan penerima (8 asnaf)")
    st.markdown(
        "1. Fakir\n"
        "2. Miskin\n"
        "3. Amil\n"
        "4. Mualaf\n"
        "5. Riqab (hamba sahaya)\n"
        "6. Gharimin (orang berutang)\n"
        "7. Fisabilillah\n"
        "8. Ibnu sabil"
    )
with tab2:
    st.subheader("Syarat wajib zakat")
    st.markdown(
        "- Beragama Islam\n"
        "- Merdeka dan berakal\n"
        "- Harta dimiliki penuh dan halal\n"
        "- Mencapai *nisab*\n"
        "- Mencapai *haul* (dimiliki satu tahun), kecuali zakat fitrah dan hasil pertanian"
    )

with tab3:
    st.subheader("Nisab dan kadar zakat")
    data = pd.DataFrame({
        "Jenis": ["Emas", "Perak", "Uang / tabungan / perdagangan", "Hasil pertanian", "Zakat fitrah"],
        "Nisab": [
            "85 gram", "595 gram", "Setara 85 gram emas",
            "653 kg gabah (± 522 kg beras)", "Tidak ada nisab",
        ],
        "Kadar": ["2,5%", "2,5%", "2,5%", "5% (berbayar) / 10% (tadah hujan)", "2,5 kg beras per jiwa"],
    })
    st.table(data)
    st.caption("Sumber: ketentuan umum BAZNAS. Silakan cek ulang untuk rujukan terbaru.")

with tab4:
    st.subheader("Waktu pembayaran")
    st.markdown(
        "- *Zakat fitrah*: sejak awal Ramadan hingga sebelum salat Idulfitri "
        "(paling utama setelah Subuh sebelum salat Id).\n"
        "- *Zakat maal*: setelah harta mencapai nisab dan haul; boleh dibayar kapan saja, "
        "banyak orang memilih bulan Ramadan.\n"
        "- *Zakat pertanian*: saat panen."
    )
