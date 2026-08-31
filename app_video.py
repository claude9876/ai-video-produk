import streamlit as st
import google.generativeai as genai
from PIL import Image

# 1. MENGAMBIL API KEY SECARA AMAN (JANGAN TULIS API KEY ASLI DI SINI)
try:
    api_key = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=api_key)
except KeyError:
    st.error("API Key belum dimasukkan ke dalam Streamlit Secrets. Silakan atur di pengaturan Streamlit Cloud Anda.")
    st.stop()

# 2. PENGATURAN TAMPILAN HALAMAN
st.set_page_config(page_title="AI Product Video Gen", page_icon="🎥", layout="centered")

st.title("🎥 AI Video Promosi Produk")
st.markdown("""
Aplikasi ini menggunakan **Gemini 1.5 Flash** untuk mengubah foto katalog produk Anda menjadi 
naskah video berkonversi tinggi, lengkap dengan *prompt* visual untuk AI Video Generator (seperti Kling, Luma, atau Runway).
""")
st.divider()

# 3. FORM INPUT PENGGUNA
col1, col2 = st.columns(2)
with col1:
    nama_produk = st.text_input("Nama/Merk Produk", placeholder="Contoh: Sakura Dress")
with col2:
    platform = st.selectbox("Platform Target", ["TikTok Shop", "Shopee Video", "Instagram Reels"])

target_audiens = st.text_input("Target Audiens (Opsional)", placeholder="Contoh: Wanita Gen Z, penyuka fashion korea")

gambar_produk = st.file_uploader("Unggah Foto Katalog Produk (JPG/PNG)", type=["jpg", "jpeg", "png"])

# 4. PROSES GENERATE DENGAN AI
if st.button("Generate Konsep & Prompt Video", use_container_width=True):
    if not nama_produk or not gambar_produk:
        st.warning("Mohon isi nama produk dan unggah gambar terlebih dahulu!")
    else:
                # Tampilkan gambar langsung dari file upload (lebih aman untuk Streamlit)
        st.image(gambar_produk, caption="Gambar Produk Asli", use_container_width=True)
        
        with st.spinner("AI sedang merancang video untuk Anda... ⏳"):
            try:
                # Siapkan gambar khusus untuk AI (dikonversi ke RGB agar aman dari error PNG/Transparan)
                img = Image.open(gambar_produk).convert('RGB')
                
                # Menggunakan model Gemini 1.5 Flash yang cepat dan pintar baca gambar
                model = genai.GenerativeModel('gemini-1.5-flash-latest')

                
                # Instruksi khusus (Prompt) untuk Gemini
                prompt = f"""
                Kamu adalah Video Director dan Copywriter E-Commerce Profesional.
                Saya punya produk bernama: "{nama_produk}".
                Target audiens: "{target_audiens if target_audiens else 'Umum'}".
                Platform: "{platform}".
                
                Berdasarkan gambar produk yang saya lampirkan, tolong buatkan:
                
                1. 🪝 **Hook (3 Detik Pertama)**: Kalimat pembuka untuk teks di video yang membuat orang berhenti scroll.
                2. 🎬 **Arahan Visual (Storyboard)**: Penjelasan urutan adegan yang menarik dari detik ke-1 sampai detik ke-15.
                3. ✍️ **Copywriting & Voiceover**: Teks yang akan muncul di layar dan diucapkan (sesuaikan dengan gaya bahasa {platform}).
                4. 🤖 **AI Video Generation Prompts (English)**: Berikan 2 prompt spesifik dalam bahasa Inggris yang detail (lighting, camera movement, subject). Prompt ini akan saya copy-paste ke AI Video Generator (seperti Kling/Runway/Luma) untuk mengubah foto diam ini menjadi video sinematik.
                
                Berikan format yang rapi menggunakan Markdown.
                """
                
                # Kirim ke Gemini
                response = model.generate_content([prompt, img])
                
                # Tampilkan hasil
                st.success("Konsep Video Berhasil Dibuat! 🎉")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"Terjadi kesalahan saat menghubungi AI: {e}")
