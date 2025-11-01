import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai

@st.cache_resource
def init_google_ai():
    """
    Inisialisasi Google AI dengan cache
    """
    try:
        # Load environment variables
        load_dotenv()
        
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            st.error("⚠️ Google API Key tidak ditemukan! Silakan tambahkan ke file .env")
            st.stop()
        
        # Configure Google AI
        genai.configure(api_key=api_key)
        
        # Initialize model
        model = genai.GenerativeModel('gemini-2.5-flash')
        return model
    except Exception as e:
        st.error(f"❌ Error saat menginisialisasi Google AI: {str(e)}")
        st.stop()

def generate_content(topic, model, word_limit):
    """
    Generate konten menggunakan Google Gemini AI
    """
    try:
        # Prompt template untuk AI
        prompt = f"""
        Buatkan konten yang menarik dan informatif tentang topik: "{topic}"
        
        Format konten:
        1. Judul yang diketik
        2. Sinopsis singkat film atau series
        3. Kelebihan film atau series yang diketik
        4. Kelebihan film atau series diketik
        5. Kesimpulan (misalkan contoh ditonton untuk orang yang suka.....) dan rating film berdasarkan situs imdb
        
        Konten harus:
        - Mudah dipahami
        - Informatif dan berguna
        - Engaging untuk pembaca
        - Panjang sekitar {word_limit} kata 
        
        Gunakan bahasa Indonesia yang baik dan benar.
        """
        
        # Generate menggunakan Google AI
        response = model.generate_content(prompt)
        return response.text
    
    except Exception as e:
        return f"❌ Terjadi error saat generate konten: {str(e)}"

def run():
    """
    Stage 4: Add AI Integration
    Menambahkan integrasi penuh dengan Google Gemini AI
    """
    
    # Konfigurasi halaman
    st.set_page_config(
        page_title="Film/Series Generator",
        page_icon="🚀"
    )
    
    # Judul aplikasi
    st.title("Cari Film/Series Pilihan Anda 🚀")
    
    # Teks pembuka
    st.write("Selamat datang di aplikasi AI Film Generator!")
    st.write("Aplikasi ini menggunakan Google Gemini AI untuk membuat konten berkualitas.")
    
    # Inisialisasi Google AI
    model = init_google_ai()
    
    st.divider()
    
    # Input teks dari user
    user_topic = st.text_input(
        "📝 Masukkan topik konten:",
        placeholder="Contoh: Breaking Bad, Avengers Endgame, The Last Of Us dll."
    )

    # Slider untuk jumlah kata
    word_limit = st.slider(
        "📏 Tentukan panjang konten (dalam jumlah kata):",
        min_value=100,
        max_value=600,
        value=300,
        step=50
    )

    st.caption(f"Konten akan dibuat sekitar **{word_limit} kata**.")
    
    # Tampilkan topik yang dimasukkan user
    if user_topic:
        st.write(f"**Topik yang akan diproses:** {user_topic}")
    
    # Tombol untuk generate konten
    if st.button("🔎 Cari", type="primary"):
        if not user_topic.strip():
            st.warning("⚠️ Mohon masukkan judul film/series terlebih dahulu!")
        else:
            # Generate konten menggunakan AI
            with st.spinner("🤖 AI sedang bekerja keras membuat konten untuk Anda..."):
                hasil_konten = generate_content(user_topic, model, word_limit)
            
            st.success("✅ Konten berhasil dibuat!")
            st.subheader("📄 Hasil Konten:")
            st.info(hasil_konten)

if __name__ == "__main__":
    run()