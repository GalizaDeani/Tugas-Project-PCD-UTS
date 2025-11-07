import streamlit as st
import os

# Konfigurasi halaman About
st.set_page_config(
    page_title="About | Kelompok Citra Digital",
    layout="centered",
    initial_sidebar_state="expanded",
    page_icon="ℹ️"
)

# Muat CSS
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def local_css(file_name):
    css_path = os.path.join(BASE_DIR, file_name)
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

local_css("CSS/about.css")

# Judul halaman
st.markdown('<div class="title-card"><h1>ℹ️ about us</h1></div>', unsafe_allow_html=True)

st.write("""
## 👥 Anggota Kelompok
1. **Tegar Maulana Putra**  
2. **[Nama Anggota 2]**  
3. **[Nama Anggota 3]**

---

## 🎯 Tujuan Proyek
Sistem ini dibuat untuk menstabilkan video dengan metode *Optical Flow* dan *Gaussian Smoothing*.

---

## 💡 Teknologi yang Digunakan
- **Python**
- **Streamlit**
- **OpenCV**
- **NumPy**
- **SciPy**

---

## 🧠 Penjelasan Singkat
Aplikasi ini merupakan implementasi dari pengolahan citra digital,
di mana video input akan diproses frame per frame untuk mengurangi getaran (shake)
menggunakan metode *motion estimation*.
""")
