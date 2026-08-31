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
        st.image(gambar_produk, caption="Gambar Produk Asli", use_container_width=True)
        
        with st.spinner("AI sedang merancang video untuk Anda... ⏳"):
            try:
                img = Image.open(gambar_produk).convert('RGB')
                
                # Kita panggil versi angka pasti yang paling stabil dan universal
                model = genai.GenerativeModel('models/gemini-2.5-flash')
')
                
                prompt = f"""
                Kamu adalah Video Director dan Copywriter E-Commerce Profesional.
                Saya punya produk bernama: "{nama_produk}".
                Target audiens: "{target_audiens if target_audiens else 'Umum'}".
                Platform: "{platform}".
                
                Berdasarkan gambar produk yang saya lampirkan, tolong buatkan:
                
                1. 🪝 **Hook (3 Detik Pertama)**: Kalimat pembuka untuk teks di video yang membuat orang berhenti scroll.
                2. 🎬 **Arahan Visual (Storyboard)**: Penjelasan urutan adegan yang menarik dari detik ke-1 sampai detik ke-15.
                3. ✍️ **Copywriting & Voiceover**: Teks yang akan muncul di layar dan diucapkan (sesuaikan dengan gaya bahasa {platform}).
                4. 🤖 **AI Video Generation Prompts (English)**: Berikan 2 prompt spesifik dalam bahasa Inggris yang detail (lighting, camera movement, subject).
                """
                
                response = model.generate_content([prompt, img])
                
                st.success("Konsep Video Berhasil Dibuat! 🎉")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"Terjadi kesalahan API: {e}")
                
                # -------------------------------------------------------------
                # FITUR PELACAK OTOMATIS: Jika gagal, lacak model yang tersedia
                # -------------------------------------------------------------
                st.warning("Mendiagnosis masalah... Mencari model yang tersedia untuk API Key Anda 🔍")
                try:
                    daftar_model = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
                    st.info(f"✅ **Model yang DIIZINKAN untuk Anda:** \n\n {', '.join(daftar_model)}")
                    st.markdown("""
                    **Cara memperbaiki:** 
                    1. Copy salah satu nama model di atas (misal: `models/gemini-pro-vision` atau `models/gemini-1.5-pro`).
                    2. Buka GitHub Anda, lalu ganti teks `'gemini-1.5-flash-001'` di kode dengan nama yang Anda copy tersebut.
                    """)
                except Exception as ex:
                    st.error(f"Gagal memuat daftar model: {ex}")
