import streamlit as st
from questions import LOGIC_QUESTIONS, PROGRAMMING_QUESTIONS

# Konfigurasi halaman utama Streamlit
st.set_page_config(
    page_title="Quiz App: Logika & Programming", 
    page_icon="💻", 
    layout="centered"
)

st.title("🎯 Aplikasi Kuis Interaktif")
st.write("Uji kemampuanmu di sesi Logika dan Programming!")

# Inisialisasi session state agar status pengiriman jawaban tersimpan
if "submitted_sessions" not in st.session_state:
    st.session_state.submitted_sessions = {}

# Menu navigasi di Sidebar untuk memilih jenis kuis
session = st.sidebar.radio("Pilih Sesi Kuis:", ["Soal Logika", "Soal Programming"])

# Menentukan bank soal yang aktif berdasarkan pilihan user di sidebar
if session == "Soal Logika":
    questions = LOGIC_QUESTIONS
    st.header("🧠 Sesi 1: Soal Logika")
else:
    questions = PROGRAMMING_QUESTIONS
    st.header("💻 Sesi 2: Soal Programming")

# Membuat Form Kuis spesifik untuk sesi yang dipilih
with st.form(key=f"quiz_form_{session}"):
    user_answers = {}
    
    # Looping untuk menampilkan setiap pertanyaan dari database questions.py
    for q in questions:
        st.markdown(f"**Soal {q['id']}:** {q['question']}")
        
        # Menyimpan input pilihan user ke dalam dictionary user_answers
        user_answers[q['id']] = st.radio(
            "Pilih jawaban:", 
            options=q['options'], 
            key=f"q_{session}_{q['id']}",
            index=None  # Memulai kuis dengan radio button kosong (tidak tercentang otomatis)
        )
        st.write("---")
        
    # Tombol submit di dalam form
    submit_button = st.form_submit_button(label="Kirim Jawaban")

# Jika user menekan tombol submit form
if submit_button:
    # Tandai sesi ini sudah disubmit di dalam session_state
    st.session_state.submitted_sessions[session] = True

# Logika untuk menampilkan hasil evaluasi jika form sesi aktif sudah pernah disubmit
if st.session_state.submitted_sessions.get(session, False):
    score = 0
    total_soal = len(questions)
    
    st.subheader("📊 Hasil Evaluasi & Pembahasan")
    
    for q in questions:
        # Mengambil jawaban yang disimpan di session_state radio button
        ans = st.session_state.get(f"q_{session}_{q['id']}")
        st.markdown(f"**Soal {q['id']}:** {q['question']}")
        
        # Validasi jawaban benar atau salah
        if ans == q['answer']:
            st.success(f"🟢 Jawabanmu: {ans} (Benar!)")
            score += 1
        else:
            st.error(f"🔴 Jawabanmu: {ans if ans else 'Belum dijawab'} (Salah)")
            st.info(f"🔑 Kunci Jawaban: {q['answer']}")
            
        # Tampilkan kolom penjelasan dropdown
        with st.expander("👁️ Lihat Penjelasan"):
            st.write(q['explanation'])
        st.write("")
        
    # Kalkulasi nilai akhir skala 100
    final_score = int((score / total_soal) * 100)
    st.metric(
        label="Skor Akhir Kamu", 
        value=f"{final_score} / 100", 
        delta=f"{score} dari {total_soal} soal benar"
    )