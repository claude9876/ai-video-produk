import streamlit as st
import google.generativeai as genai
from PIL import Image

# 1. MENGAMBIL API KEY
try:
    api_key = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=api_key)
except KeyError:
    st.error("API Key belum dimasukkan ke dalam Streamlit Secrets.")
    st.stop()

# 2. TAMPILAN HALAMAN
st.set_page_config(page_title="AI Product Video Gen", page_icon="🎥", layout="centered")

st.title("🎥 AI Video Promosi Produk")
st.markdown("Ubah foto katalog menjadi naskah video berkonversi tinggi dan prompt AI Video.")
st.divider()

# 3. FORM INPUT
col1, col2 = st.columns(2)
with col1:
    nama_produk = st.text_input("Nama/Merk Produk", placeholder="Contoh: Sakura Dress")
with col2:
    platform = st.selectbox("Platform Target", ["TikTok Shop", "Shopee Video", "Instagram Reels"])

target_audiens = st.text_input("Target Audiens (Opsional)", placeholder="Contoh: Wanita Gen Z")
gambar_produk = st.file_uploader("Unggah Foto Katalog (JPG/PNG)", type=["jpg", "jpeg", "png"])

# 4. PROSES AI
if st.button("Generate Konsep & Prompt Video", use_container_width=True):
    if not nama_produk or not gambar_produk:
        st.warning("Mohon isi nama produk dan unggah gambar terlebih dahulu!")
    else:
        st.image(gambar_produk, caption="Gambar Produk Asli", use_container_width=True)
        
        with st.spinner("AI sedang merancang video untuk Anda... ⏳"):
            try:
                img = Image.open(gambar_produk).convert('RGB')
                
                # Menggunakan model 2.5 Flash yang sudah terbukti diizinkan untuk akun Anda
                model = genai.GenerativeModel('models/gemini-3.6-flash')
                
                # Pastikan tanda kutip tiga di bawah ini utuh saat di-copy
                prompt = f"""
                Kamu adalah Video Director dan Copywriter E-Commerce Profesional.
                Saya punya produk bernama: "{nama_produk}".
                Target audiens: "{target_audiens if target_audiens else 'Umum'}".
                Platform: "{platform}".
                
                Berdasarkan gambar produk yang saya lampirkan, tolong buatkan:
                
                1. 🪝 **Hook (3 Detik Pertama)**: Kalimat pembuka untuk teks di video yang membuat orang berhenti scroll.
                2. 🎬 **Arahan Visual (Storyboard)**: Penjelasan urutan adegan yang menarik dari detik ke-1 sampai detik ke-15.
                3. ✍️ **Copywriting & Voiceover**: Teks yang akan muncul di layar dan diucapkan.
                4. 🤖 **AI Video Generation Prompts (English)**: Berikan 2 prompt spesifik bahasa Inggris yang detail.
                """
                
                response = model.generate_content([prompt, img])
                st.success("Konsep Video Berhasil Dibuat! 🎉")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"Terjadi kesalahan API: {e}")
