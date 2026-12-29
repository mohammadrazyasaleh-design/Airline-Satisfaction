# ✈️ Airline Passenger Satisfaction Prediction

\<p align="center">
&#x20; \<img src="static/banner.png" width="850" alt="Airline Passenger Satisfaction Banner">
\</p>

\<p align="center">
&#x20; \<b>Machine Learning-Based Airline Passenger Satisfaction Prediction\</b>
\</p>

## Deskripsi Project

Airline Passenger Satisfaction Prediction adalah proyek Machine Learning yang bertujuan untuk memprediksi tingkat kepuasan penumpang terhadap layanan maskapai penerbangan berdasarkan data pengalaman perjalanan mereka.

Proyek ini menggunakan beberapa algoritma Machine Learning untuk mengetahui apakah seorang penumpang termasuk kategori **Satisfied** atau **Neutral or Dissatisfied**.

Hasil prediksi ditampilkan melalui aplikasi web interaktif yang dibuat menggunakan Streamlit.

## Tujuan Project

1. Menganalisis faktor-faktor yang memengaruhi kepuasan penumpang.
2. Membangun model Machine Learning untuk memprediksi kepuasan penumpang.
3. Membandingkan performa beberapa algoritma Machine Learning.
4. Membuat aplikasi web sederhana agar hasil prediksi mudah digunakan.

## Dataset

Dataset berasal dari Kaggle:

[Airline Passenger Satisfaction Dataset](https://www.kaggle.com/datasets/teejmahal20/airline-passenger-satisfaction)

Dataset berisi informasi mengenai:

- Identitas dan karakteristik penumpang.
- Jenis perjalanan dan kelas penerbangan.
- Jarak penerbangan.
- Penilaian fasilitas dan pelayanan maskapai.
- Waktu keberangkatan dan keterlambatan penerbangan.
- Tingkat kepuasan penumpang.

## Algoritma Machine Learning

1. Random Forest
2. XGBoost
3. Neural Network

## Hasil Evaluasi Model

| Model          | Akurasi |
| -------------- | ------: |
| Random Forest  |  96.34% |
| XGBoost        |  96.25% |
| Neural Network |  96.24% |

Berdasarkan hasil pengujian, Random Forest memperoleh akurasi tertinggi sebesar **96.34%**.

## 📸 Project Preview

### 1. Dashboard Aplikasi

\<p align="center">
&#x20; \<img src="static/dashboard.png" width="850" alt="Dashboard Airline Satisfaction">
\</p>

### 2. Perbandingan Akurasi Model

\<p align="center">   \<img src="results/model_accuracy_comparison.png" width="700" alt="Model Accuracy Comparison"> \</p>

### 3. Confusion Matrix

\<p align="center">   \<img src="results/confusion_matrix_comparison.png" width="700" alt="Confusion Matrix Comparison"> \</p>

## Teknologi yang Digunakan

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- TensorFlow / Keras
- Streamlit
- Matplotlib
- Seaborn
- Joblib

## Struktur Project

```text
Airline-Satisfaction/
│
├── app.py
├── train.py
├── create_chart.py
├── requirements.txt
├── README.md
│
├── dataset/
│   ├── train.csv
│   └── test.csv
│
├── models/
│   ├── preprocessor.pkl
│   ├── random_forest.pkl
│   ├── xgboost_model.pkl
│   └── neural_network.keras
│
├── results/
│   ├── model_comparison.csv
│   ├── model_accuracy_comparison.png
│   └── confusion_matrix_comparison.png
│
└── static/
    ├── banner.png
    └── dashboard.png
```

## Cara Menjalankan Project

### 1. Clone Repository

```bash
git clone https://github.com/mohammadrazyasaleh-design/Airline-Satisfaction.git
```

### 2. Masuk ke Folder Project

```bash
cd Airline-Satisfaction
```

### 3. Buat Virtual Environment

```bash
python -m venv venv
```

### 4. Aktifkan Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Jalankan Aplikasi

```bash
streamlit run app.py
```

## Kesimpulan

Proyek ini berhasil membangun model Machine Learning untuk memprediksi kepuasan penumpang maskapai penerbangan menggunakan tiga algoritma berbeda. Berdasarkan evaluasi, Random Forest memberikan hasil akurasi terbaik sebesar 96.34%.

Aplikasi berbasis Streamlit dikembangkan untuk memudahkan pengguna memasukkan data perjalanan dan memperoleh hasil prediksi kepuasan penumpang.

---

**Project:** Airline Passenger Satisfaction Prediction

**Repository:** [Airline-Satisfaction](https://github.com/mohammadrazyasaleh-design/Airline-Satisfaction)

**Application:** [Open Streamlit App](https://airline-satisfaction-vaxhu7tck6magzmtgxgmqg.streamlit.app/)
