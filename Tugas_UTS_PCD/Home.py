import streamlit as st
import tempfile
import os
from stabilizer import stabilize_video

# ==============================
# KONFIGURASI DASAR HALAMAN
# ==============================
st.set_page_config(
    page_title="Video Stabilization | Home",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ==============================
# FUNGSI MEMUAT CSS
# ==============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def local_css(file_name):
    css_path = os.path.join(BASE_DIR, file_name)
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Muat CSS
local_css("CSS/home.css")

# ==============================
# HALAMAN UTAMA - VIDEO STABILIZER
# ==============================
st.markdown('<div class="title-card"><h1>🎥 Sistem Stabilisasi Video</h1></div>', unsafe_allow_html=True)
st.write("Unggah video MP4 berdurasi 10–20 detik. Aplikasi ini akan menampilkan hasil sebelum dan sesudah stabilisasi.")

uploaded = st.file_uploader("Pilih file MP4", type=["mp4"])

if uploaded is not None:
    tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
    tfile.write(uploaded.read())
    input_path = tfile.name

    st.write("Preview video input:")
    st.video(input_path)

    st.write("⏳ Proses stabilisasi sedang berjalan...")
    output_path = os.path.join(tempfile.gettempdir(), "stabilized_output.mp4")

    try:
        stabilize_video(input_path, output_path)
        st.success("✅ Selesai! Berikut hasil stabilisasi:")
        st.video(output_path)

        with open(output_path, "rb") as f:
            st.download_button(
                label="⬇️ Download hasil stabilisasi",
                data=f,
                file_name="stabilized_video.mp4",
                mime="video/mp4"
            )
    except Exception as e:
        st.error(f"❌ Terjadi kesalahan: {e}")

st.markdown("<p class='footer'>© 2025 Kelompok Citra Digital | Video Stabilizer Project</p>", unsafe_allow_html=True)
