
import streamlit as st
import pandas as pd
import joblib
import tensorflow as tf
import time

# ==========================================
# 1. PENGATURAN HALAMAN
# ==========================================

st.set_page_config(
    page_title="Prediksi Kepuasan Penumpang",
    page_icon="✈️",
    layout="wide"
)

# ==========================================
# 2. DESAIN WEBSITE
# ==========================================

st.markdown("""
<style>
/* Warna dasar mengikuti tema Light/Dark yang dipilih di Streamlit */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: var(--background-color) !important;
    color: var(--text-color) !important;
}

/* Teks utama dan judul */
.stApp h1, .stApp h2, .stApp h3, .stApp h4,
.stApp p, .stApp li, .stApp label,
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stWidgetLabel"] p,
.stApp [data-testid="stWidgetLabel"] label,
.stApp [data-testid="stCaptionContainer"] {
    color: var(--text-color) !important;
}

/* Sidebar navy dengan teks putih yang konsisten */
[data-testid="stSidebar"] {
    background: #10213f !important;
}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #ffffff !important;
}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #dce8f7 !important;
}
[data-testid="stSidebar"] .stButton > button {
    background: #2456a6 !important;
    color: #ffffff !important;
    border: 1px solid #3e70bb !important;
    border-radius: 9px !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: #3472c5 !important;
}
.sidebar-project-card {
    background: #1b3558 !important;
    color: #ffffff !important;
    border: 1px solid #496789;
    border-radius: 12px;
    padding: 15px;
    line-height: 1.6;
}
.sidebar-project-card strong,
.sidebar-project-card p {
    color: #ffffff !important;
    margin: 0;
}

/* Banner utama selalu memakai teks terang di atas navy */
.hero {
    background: linear-gradient(120deg, #10213f, #285ca8) !important;
    padding: 35px;
    border-radius: 18px;
    color: #ffffff !important;
    margin-bottom: 25px;
}
.hero h1 { color: #ffffff !important; font-size: 32px; }
.hero p { color: #e0eaff !important; font-size: 16px; }

/* Kartu konten: latar dan teks otomatis mengikuti tema */
.info-card, .section-card, .model-card, .result-card,
div[data-testid="stForm"] {
    background: var(--secondary-background-color) !important;
    color: var(--text-color) !important;
    border: 1px solid rgba(128, 128, 128, 0.30) !important;
    border-radius: 15px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.06);
}
.info-card, .section-card, .model-card { padding: 22px; }
.info-card { text-align: center; }
.info-card h2, .info-card p,
.section-card p, .model-card p, .model-card strong,
.result-name, .result-detail {
    color: var(--text-color) !important;
}
.info-card h2 { font-size: 30px; margin: 8px 0; }
.info-card p, .section-card p, .model-card p { margin: 0; }
.model-card { min-height: 105px; }
.model-card p { margin-top: 8px; }

/* Form, input, dropdown, slider, dan tombol */
div[data-testid="stForm"] { padding: 22px; }
.stApp input, .stApp textarea,
.stApp [data-baseweb="select"] > div {
    color: var(--text-color) !important;
}
.stApp [data-testid="stWidgetLabel"] * {
    color: var(--text-color) !important;
}
.stButton > button, .stFormSubmitButton > button {
    background: #2456a6 !important;
    color: #ffffff !important;
    border: 1px solid #2456a6 !important;
    border-radius: 9px;
    padding: 10px 20px;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    background: #173e7c !important;
    color: #ffffff !important;
}

/* Hasil prediksi */
.result-card {
    border-left: 6px solid #2456a6 !important;
    padding: 18px;
    margin-bottom: 12px;
}
.result-good { border-left-color: #16865b !important; }
.result-bad { border-left-color: #c93650 !important; }
.result-name, .result-detail { font-size: 13px; }
.result-label { font-size: 20px; font-weight: 800; margin: 6px 0; }
.section-heading { color: var(--text-color) !important; font-weight: 700; }

/* Komponen informasi Streamlit agar tetap terbaca di kedua tema */
[data-testid="stAlert"] p,
[data-testid="stAlert"] div,
[data-testid="stExpander"] p,
[data-testid="stDataFrame"] {
    color: var(--text-color);
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. SPLASH SCREEN / LOADING
# ==========================================

if "splash_selesai" not in st.session_state:
    st.session_state.splash_selesai = False

if not st.session_state.splash_selesai:

    splash = st.empty()

    with splash.container():

        st.markdown("""
        <style>
        .splash-container {
            min-height: 75vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            background: linear-gradient(135deg, #071a38, #164b91, #2878c8);
            border-radius: 25px;
            padding: 50px 20px;
            color: white;
        }

        .splash-logo {
            font-size: 85px;
            margin-bottom: 15px;
            animation: fly 2s ease-in-out infinite;
        }

        .splash-title {
            color: white;
            font-size: 36px;
            font-weight: 800;
        }

        .splash-subtitle {
            color: #dceaff;
            font-size: 16px;
        }

        @keyframes fly {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-15px); }
        }
        </style>

        <div class="splash-container">
            <div class="splash-logo">✈️</div>
            <div class="splash-title">AIRLINE SATISFACTION</div>
            <p class="splash-subtitle">
                Smart Prediction, Better Flight Experience
            </p>
            <p>Menyiapkan sistem prediksi kepuasan penumpang...</p>
        </div>
        """, unsafe_allow_html=True)

        progress = st.progress(0)

        status = st.empty()

        for persen in range(101):
            progress.progress(persen)
            status.caption(f"Memuat aplikasi... {persen}%")
            time.sleep(0.025)

    splash.empty()

    st.session_state.splash_selesai = True

# ==========================================
# 4. MEMUAT MODEL
# ==========================================

@st.cache_resource
def load_models():

    try:
        preprocessor = joblib.load("models/preprocessor.pkl")
    except Exception as e:
        raise RuntimeError(f"Preprocessor gagal dimuat: {e}")

    try:
        random_forest = joblib.load("models/random_forest.pkl")
    except Exception as e:
        raise RuntimeError(f"Random Forest gagal dimuat: {e}")

    try:
        xgboost_model = joblib.load("models/xgboost_model.pkl")
    except Exception as e:
        raise RuntimeError(f"XGBoost gagal dimuat: {e}")

    try:
        neural_network = tf.keras.models.load_model(
        "models/neural_network.keras",
         compile=False
        )
    except Exception as e:
        raise RuntimeError(f"Neural Network gagal dimuat: {e}")

    return (
        preprocessor,
        random_forest,
        xgboost_model,
        neural_network
    )


try:
    (
        preprocessor,
        random_forest,
        xgboost_model,
        neural_network
    ) = load_models()

except Exception as e:
    st.error(f"Gagal memuat model: {e}")
    st.stop()

# ==========================================
# 5. SIDEBAR / NAVIGASI
# ==========================================


st.sidebar.title("✈️ AIRLINE AI")
st.sidebar.caption("Sistem Prediksi Kepuasan")

st.sidebar.divider()

st.sidebar.markdown("**MENU UTAMA**")

if "menu_aktif" not in st.session_state:
    st.session_state.menu_aktif = "Beranda"

menu_list = [
    "Beranda",
    "Prediksi Kepuasan",
    "Perbandingan Model"
]

for menu in menu_list:
    if st.sidebar.button(
        menu,
        key=f"menu_{menu}",
        use_container_width=True,
        type="primary" if st.session_state.menu_aktif == menu else "secondary"
    ):
        st.session_state.menu_aktif = menu
        st.rerun()

halaman = st.session_state.menu_aktif

st.sidebar.divider()

# PENGATURAN TEMA
st.sidebar.markdown("### 🎨 Pengaturan Tampilan")

tema = st.sidebar.radio(
    "Pilih Tema",
    ["Light Mode", "Dark Mode"],
    key="pilihan_tema"
)

if tema == "Dark Mode":
    st.markdown("""
    <style>
    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {
        background-color: #111827 !important;
        color: #F9FAFB !important;
    }

    .stApp h1, .stApp h2, .stApp h3,
    .stApp p, .stApp label {
        color: #F9FAFB !important;
    }
    </style>
    """, unsafe_allow_html=True)

else:
    st.markdown("""
    <style>
    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {
        background-color: #FFFFFF !important;
        color: #1F2937 !important;
    }
    </style>
    """, unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.markdown("""
<div class="sidebar-project-card">
    <strong>Project Pembelajaran Mesin</strong>
    <p>Prediksi Kepuasan Penumpang Maskapai</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# 5. HALAMAN BERANDA
# ==========================================

if halaman == "Beranda":

    st.markdown("""
    <div class="hero">
        <h1>✈️ Prediksi Kepuasan Penumpang</h1>
        <p>
        Sistem prediksi kepuasan penumpang maskapai penerbangan
        menggunakan teknologi Machine Learning.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("📊 Informasi Dataset")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="info-card">
            <p>Data Pelatihan</p>
            <h2>103.904</h2>
            <p>Data untuk melatih model</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <p>Data Pengujian</p>
            <h2>25.976</h2>
            <p>Data untuk menguji model</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="info-card">
            <p>Jumlah Fitur</p>
            <h2>22</h2>
            <p>Variabel input prediksi</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.subheader("🎯 Tentang Project")

    st.markdown("""
    <div class="section-card">
    Project ini bertujuan untuk memprediksi tingkat kepuasan
    penumpang terhadap layanan maskapai penerbangan.

    Prediksi dilakukan berdasarkan informasi penumpang,
    karakteristik penerbangan, serta penilaian terhadap
    fasilitas dan pelayanan pesawat.
    </div>
    """, unsafe_allow_html=True)

    st.subheader("🤖 Model Machine Learning")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="model-card">
            <strong>🌳 Random Forest</strong>
            <p>Model berbasis kumpulan pohon keputusan.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="model-card">
            <strong>⚡ XGBoost</strong>
            <p>Model ensemble dengan metode boosting.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="model-card">
            <strong>🧠 Neural Network</strong>
            <p>Model jaringan saraf tiruan.</p>
        </div>
        """, unsafe_allow_html=True)

    st.subheader("📈 Performa Model")

    data_akurasi = pd.DataFrame({
        "Model": [
            "Random Forest",
            "XGBoost",
            "Neural Network"
        ],
        "Akurasi": [
            96.34,
            96.25,
            96.21
        ]
    })

    st.bar_chart(
        data_akurasi.set_index("Model")
    )

    st.success(
        "Random Forest memperoleh akurasi tertinggi sebesar 96,34%."
    )

    st.caption(
        "Proyek Pembelajaran Mesin | Prediksi Kepuasan Penumpang Maskapai"
    )


# ==========================================
# 6. HALAMAN PREDIKSI
# ==========================================

elif halaman == "Prediksi Kepuasan":

    st.markdown("""
    <div class="hero">
        <h1>🔍 Prediksi Kepuasan Penumpang</h1>
        <p>Masukkan informasi penumpang dan penilaian layanan untuk
        mendapatkan hasil prediksi dari tiga model Machine Learning.</p>
    </div>
    """, unsafe_allow_html=True)

    with st.form("form_prediksi"):

        st.markdown('<h3 class="section-heading">👤 Informasi Penumpang</h3>', unsafe_allow_html=True)
        col1, col2 = st.columns(2)

        with col1:
            gender = st.selectbox("Jenis Kelamin", ["Male", "Female"])
            customer_type = st.selectbox("Jenis Pelanggan", ["Loyal Customer", "disloyal Customer"])
            age = st.number_input("Usia", min_value=7, max_value=100, value=30)
            travel_type = st.selectbox("Jenis Perjalanan", ["Personal Travel", "Business travel"])
            travel_class = st.selectbox("Kelas Penerbangan", ["Eco", "Eco Plus", "Business"])
            flight_distance = st.number_input("Jarak Penerbangan", min_value=1, max_value=10000, value=1000)

        with col2:
            departure_delay = st.number_input("Keterlambatan Keberangkatan (Menit)", min_value=0, value=0)
            arrival_delay = st.number_input("Keterlambatan Kedatangan (Menit)", min_value=0, value=0)
            wifi = st.slider("Layanan Wi-Fi Pesawat", 0, 5, 3)
            departure_convenient = st.slider("Kenyamanan Waktu Keberangkatan", 0, 5, 3)
            online_booking = st.slider("Kemudahan Pemesanan Online", 0, 5, 3)
            gate_location = st.slider("Lokasi Gerbang", 0, 5, 3)

        st.divider()
        st.markdown('<h3 class="section-heading">⭐ Penilaian Fasilitas dan Pelayanan</h3>', unsafe_allow_html=True)
        col3, col4 = st.columns(2)

        with col3:
            food = st.slider("Makanan dan Minuman", 0, 5, 3)
            online_boarding = st.slider("Pelayanan Check-in Online", 0, 5, 3)
            seat_comfort = st.slider("Kenyamanan Kursi", 0, 5, 3)
            entertainment = st.slider("Hiburan Dalam Pesawat", 0, 5, 3)
            onboard_service = st.slider("Pelayanan di Dalam Pesawat", 0, 5, 3)
            legroom = st.slider("Ruang Kaki", 0, 5, 3)
            baggage = st.slider("Penanganan Bagasi", 0, 5, 3)

        with col4:
            checkin = st.slider("Pelayanan Check-in", 0, 5, 3)
            inflight_service = st.slider("Pelayanan Penerbangan", 0, 5, 3)
            cleanliness = st.slider("Kebersihan Pesawat", 0, 5, 3)

        tombol_prediksi = st.form_submit_button(
            "🔍 Prediksi Kepuasan",
            use_container_width=True
        )

    if tombol_prediksi:
        data_penumpang = pd.DataFrame([{
            "Gender": gender,
            "Customer Type": customer_type,
            "Age": age,
            "Type of Travel": travel_type,
            "Class": travel_class,
            "Flight Distance": flight_distance,
            "Inflight wifi service": wifi,
            "Departure/Arrival time convenient": departure_convenient,
            "Ease of Online booking": online_booking,
            "Gate location": gate_location,
            "Food and drink": food,
            "Online boarding": online_boarding,
            "Seat comfort": seat_comfort,
            "Inflight entertainment": entertainment,
            "On-board service": onboard_service,
            "Leg room service": legroom,
            "Baggage handling": baggage,
            "Checkin service": checkin,
            "Inflight service": inflight_service,
            "Cleanliness": cleanliness,
            "Departure Delay in Minutes": departure_delay,
            "Arrival Delay in Minutes": arrival_delay
        }])

        try:
            data_proses = preprocessor.transform(data_penumpang)
            data_nn = data_proses.toarray() if hasattr(data_proses, "toarray") else data_proses

            # Random Forest
            prediksi_rf = random_forest.predict(data_proses)[0]

            # XGBoost: label 1 = puas, label 0 = netral/tidak puas
            prediksi_xgb_raw = xgboost_model.predict(data_proses)[0]
            prediksi_xgb = (
                "satisfied" if str(prediksi_xgb_raw) in ("1", "1.0")
                else "neutral or dissatisfied"
            )

            # Neural Network
            probabilitas_nn = float(
                neural_network.predict(data_nn, verbose=0).reshape(-1)[0]
            )
            prediksi_nn = (
                "satisfied" if probabilitas_nn >= 0.5
                else "neutral or dissatisfied"
            )

            # Ambil probabilitas kelas puas dari model yang mendukung predict_proba
            def ambil_probabilitas_puas(model, data, label_puas):
                if not hasattr(model, "predict_proba"):
                    return None
                nilai_probabilitas = model.predict_proba(data)[0]
                kelas_model = list(model.classes_)
                for indeks, kelas in enumerate(kelas_model):
                    if kelas == label_puas or str(kelas) in ("1", "1.0") and label_puas == "satisfied":
                        return float(nilai_probabilitas[indeks])
                return None

            peluang_rf = ambil_probabilitas_puas(random_forest, data_proses, "satisfied")
            peluang_xgb = ambil_probabilitas_puas(xgboost_model, data_proses, "satisfied")

            hasil_model = [
                ("Random Forest", prediksi_rf, peluang_rf),
                ("XGBoost", prediksi_xgb, peluang_xgb),
                ("Neural Network", prediksi_nn, probabilitas_nn)
            ]

            jumlah_puas = sum(1 for _, label, _ in hasil_model if label == "satisfied")
            jumlah_tidak_puas = 3 - jumlah_puas
            hasil_akhir = "satisfied" if jumlah_puas >= 2 else "neutral or dissatisfied"

            st.divider()
            st.subheader("📋 Hasil Prediksi")

            if hasil_akhir == "satisfied":
                st.success("HASIL MAYORITAS MODEL: PENUMPANG PUAS")
            else:
                st.warning("HASIL MAYORITAS MODEL: NETRAL ATAU TIDAK PUAS")

            st.caption(
                f"{jumlah_puas} dari 3 model memprediksi puas, sedangkan "
                f"{jumlah_tidak_puas} dari 3 model memprediksi netral/tidak puas."
            )

            st.subheader("Hasil dari Masing-masing Model")
            kolom_hasil = st.columns(3)

            for kolom, (nama_model, label, peluang_puas) in zip(kolom_hasil, hasil_model):
                with kolom:
                    puas = label == "satisfied"
                    kelas_kartu = "result-good" if puas else "result-bad"
                    warna = "#16865b" if puas else "#c93650"
                    teks_label = "PUAS" if puas else "NETRAL / TIDAK PUAS"

                    if peluang_puas is None:
                        detail = "Probabilitas tidak tersedia."
                    else:
                        detail = (
                            f"Puas: {peluang_puas * 100:.2f}%<br>"
                            f"Netral/tidak puas: {(1 - peluang_puas) * 100:.2f}%"
                        )

                    st.markdown(
                        f"""
                        <div class="result-card {kelas_kartu}">
                            <div class="result-name">{nama_model}</div>
                            <div class="result-label" style="color:{warna};">{teks_label}</div>
                            <div class="result-detail">{detail}</div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

            st.subheader("📊 Grafik Probabilitas Prediksi")
            data_grafik = []

            for nama_model, label, peluang_puas in hasil_model:
                if peluang_puas is not None:
                    data_grafik.append({
                        "Model": nama_model,
                        "Puas (%)": round(peluang_puas * 100, 2),
                        "Netral / Tidak Puas (%)": round((1 - peluang_puas) * 100, 2)
                    })

            if data_grafik:
                grafik_df = pd.DataFrame(data_grafik).set_index("Model")
                st.bar_chart(grafik_df, use_container_width=True)
                st.caption(
                    "Grafik menunjukkan probabilitas prediksi masing-masing model. "
                    "Nilai probabilitas bukan jaminan hasil di dunia nyata."
                )
            else:
                st.info("Model belum menyediakan probabilitas untuk ditampilkan.")

            with st.expander("Lihat data penumpang yang diproses"):
                st.dataframe(data_penumpang, use_container_width=True, hide_index=True)

            st.caption(
                "Hasil mayoritas ditentukan dari suara dua atau lebih model. "
                "Periksa juga hasil setiap model untuk melihat perbedaannya."
            )

        except Exception as e:
            st.error(f"Terjadi kesalahan saat melakukan prediksi: {e}")


# ==========================================
# 7. HALAMAN PERBANDINGAN MODEL
# ==========================================

elif halaman == "Perbandingan Model":

    st.title("📊 Perbandingan Performa Model")

    st.write(
        "Berikut merupakan hasil evaluasi akurasi "
        "dari ketiga model Machine Learning."
    )

    data_perbandingan = pd.DataFrame({

        "Model": [
            "Random Forest",
            "XGBoost",
            "Neural Network"
        ],

        "Akurasi (%)": [
            96.34,
            96.25,
            96.21
        ]

    })

    st.subheader("Grafik Perbandingan Akurasi")

    st.bar_chart(
        data_perbandingan.set_index("Model")
    )

    st.subheader("Tabel Hasil Evaluasi")

    st.dataframe(
        data_perbandingan,
        use_container_width=True,
        hide_index=True
    )

    st.success(
        "Model dengan akurasi tertinggi adalah Random Forest (96,34%)."
    )

    st.caption(
        "Evaluasi menggunakan 25.976 data pengujian."
    )
