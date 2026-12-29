# ✈️ Prediksi Kepuasan Penumpang Maskapai Penerbangan

**Prediksi Kepuasan Penumpang Maskapai Berbasis Machine Learning**

Memprediksi tingkat kepuasan penumpang maskapai penerbangan menggunakan Machine Learning.

**Analisis · Prediksi · Evaluasi**

---

## 📋 Daftar Isi

- Gambaran Umum
- Tujuan Proyek
- Dataset
- Prapemrosesan Data
- Model Machine Learning
- Perbandingan Performa & Visualisasi Pelatihan
- Pratinjau Proyek
- Fitur Utama
- Teknologi yang Digunakan
- Instalasi
- Cara Penggunaan
- Demo Aplikasi
- Struktur Proyek
- Pengembangan Selanjutnya
- Kesimpulan
- Referensi
- Lisensi

## 🎯 Gambaran Umum

Airline Passenger Satisfaction Prediction merupakan proyek Machine Learning yang dirancang untuk memprediksi tingkat kepuasan penumpang terhadap layanan maskapai penerbangan berdasarkan pengalaman perjalanan mereka.

Proyek ini menggunakan informasi penumpang, detail penerbangan, serta penilaian terhadap layanan maskapai untuk mengelompokkan penumpang ke dalam dua kategori:

- **Puas (Satisfied)**
- **Netral atau Tidak Puas (Neutral or Dissatisfied)**

Tiga algoritma Machine Learning diterapkan dan dibandingkan untuk mengetahui performa prediksinya.

Hasil prediksi ditampilkan melalui aplikasi web interaktif yang dikembangkan menggunakan Streamlit.

### 🌟 Keunggulan Proyek

- Menggunakan tiga model Machine Learning, yaitu Random Forest, XGBoost, dan Neural Network.
- Menggunakan dataset Airline Passenger Satisfaction dari Kaggle.
- Melakukan prapemrosesan data dan evaluasi model.
- Membandingkan performa model berdasarkan akurasi pengujian.
- Menyediakan aplikasi Streamlit interaktif untuk memprediksi kepuasan penumpang.
- Random Forest memperoleh akurasi pengujian tertinggi sebesar **96,34%**.

## 🎓 Tujuan Proyek

1. Menganalisis faktor-faktor yang dapat memengaruhi kepuasan penumpang maskapai penerbangan.
2. Membangun model Machine Learning untuk memprediksi kepuasan penumpang.
3. Membandingkan performa tiga algoritma Machine Learning.
4. Mengembangkan aplikasi web interaktif sederhana untuk melakukan prediksi.

## 📊 Dataset

### Informasi Dataset

| Atribut | Keterangan |
|---|---|
| Dataset | Airline Passenger Satisfaction |
| Sumber | Kaggle |
| Pengunggah | teejmahal20 |
| Data Pelatihan | 103.904 baris |
| Data Pengujian | 25.976 baris |
| Fitur | Informasi penumpang, penerbangan, dan layanan |
| Target | Kepuasan |
| Jenis Data | Tabular |

**Sumber Dataset:** [Airline Passenger Satisfaction Dataset – Kaggle](https://www.kaggle.com/datasets/teejmahal20/airline-passenger-satisfaction)

### Fitur Dataset

Dataset berisi informasi mengenai:

- Karakteristik penumpang, seperti jenis kelamin, usia, dan tipe pelanggan.
- Jenis perjalanan dan kelas penerbangan.
- Jarak penerbangan.
- Penilaian terhadap fasilitas dan layanan maskapai.
- Kenyamanan waktu keberangkatan dan kedatangan.
- Keterlambatan keberangkatan dan kedatangan.
- Tingkat kepuasan penumpang.

### 🎯 Kategori Target Prediksi

| Kategori | Keterangan |
|---|---|
| Puas (Satisfied) | Penumpang merasa puas terhadap layanan maskapai |
| Netral atau Tidak Puas | Penumpang merasa netral atau tidak puas terhadap layanan maskapai |

## ⚙️ Prapemrosesan Data

Sebelum proses pelatihan model dilakukan, dataset diproses terlebih dahulu untuk mempersiapkan data agar dapat digunakan dalam Machine Learning.

Tahapan prapemrosesan data meliputi:

1. Memuat dataset pelatihan dan pengujian.
2. Menghapus kolom yang tidak diperlukan.
3. Menangani data yang memiliki nilai kosong.
4. Memisahkan fitur numerik dan kategorikal.
5. Melakukan encoding pada fitur kategorikal.
6. Mempersiapkan variabel target.
7. Mengubah data menggunakan pipeline prapemrosesan.

Pipeline prapemrosesan yang sama juga digunakan ketika menyiapkan data masukan untuk proses prediksi.

## 🏗️ Model Machine Learning

Dalam proyek ini digunakan tiga algoritma Machine Learning.

### 1. Random Forest

Random Forest merupakan algoritma ensemble learning yang menggabungkan beberapa Decision Tree untuk menghasilkan prediksi.

**Karakteristik:**

- Menggunakan banyak Decision Tree.
- Menggabungkan hasil prediksi dari beberapa pohon keputusan.
- Dapat menangani fitur numerik dan kategorikal setelah melalui prapemrosesan.
- Memiliki performa klasifikasi yang baik.

### 2. XGBoost

XGBoost merupakan algoritma gradient boosting yang membangun Decision Tree secara berurutan untuk meningkatkan performa prediksi.

**Karakteristik:**

- Menggunakan metode gradient boosting.
- Mengoptimalkan kesalahan prediksi selama proses pelatihan.
- Efisien untuk dataset terstruktur dan tabular.
- Mendukung tugas klasifikasi.

### 3. Neural Network

Neural Network merupakan model Deep Learning yang mempelajari pola dari data melalui beberapa lapisan yang saling terhubung.

**Gambaran Arsitektur:**

```text
Input Layer
    ↓
Dense Layer (128, ReLU)
    ↓
Dropout (0.2)
    ↓
Dense Layer (64, ReLU)
    ↓
Output Layer (1, Sigmoid)
    ↓
Prediksi
```

**Konfigurasi Pelatihan:**

- Optimizer: Adam
- Fungsi Loss: Binary Crossentropy
- Epoch: 10
- Batch Size: 32
- Validation Split: 20%

## 📈 Perbandingan Performa & Visualisasi Pelatihan

Bagian ini menampilkan hasil evaluasi dan visualisasi perbandingan dari tiga model Machine Learning, yaitu Random Forest, XGBoost, dan Neural Network.

### 🏆 Perbandingan Akurasi Keseluruhan Model

Ketiga model dievaluasi menggunakan dataset pengujian.

| Model | Akurasi Pengujian |
|---|---:|
| Random Forest | **96,34%** |
| XGBoost | 96,25% |
| Neural Network | 96,24% |

### 1. Grafik Perbandingan Akurasi Model

Grafik ini menunjukkan perbandingan nilai akurasi pengujian dari ketiga model Machine Learning.

### 2. Grafik Perbandingan Metrik Evaluasi

Grafik ini digunakan untuk membandingkan metrik evaluasi, seperti Accuracy, Precision, Recall, dan F1-Score dari ketiga model.

### 3. Perbandingan Confusion Matrix

Confusion Matrix digunakan untuk menampilkan jumlah prediksi yang benar dan salah dari setiap model.

### 4. Kurva Akurasi Pelatihan

Kurva akurasi pelatihan menunjukkan perubahan nilai akurasi data pelatihan dan validasi selama setiap epoch.

### 5. Kurva Loss Pelatihan

Kurva loss pelatihan menunjukkan perubahan nilai kesalahan model pada data pelatihan dan validasi selama proses pelatihan berlangsung.

### 🥇 Model Terbaik

Random Forest memperoleh akurasi pengujian tertinggi sebesar **96,34%**, diikuti oleh XGBoost sebesar 96,25% dan Neural Network sebesar 96,24%.

Hasil tersebut menunjukkan bahwa ketiga model berhasil memperoleh akurasi pengujian di atas 96% pada dataset kepuasan penumpang maskapai penerbangan.

## 📸 Pratinjau Proyek

### 1. Tampilan Dashboard Aplikasi

### 2. Banner Proyek

## 🎨 Fitur Utama

### 🏠 Prediksi Kepuasan Penumpang

- Memasukkan informasi penumpang dan penerbangan.
- Memberikan penilaian terhadap layanan maskapai.
- Mengirimkan data untuk diprediksi.
- Menampilkan hasil prediksi kategori kepuasan penumpang.

### 🤖 Model Machine Learning

- Prediksi menggunakan Random Forest.
- Prediksi menggunakan XGBoost.
- Prediksi menggunakan Neural Network.

### 📊 Perbandingan Model

- Membandingkan akurasi dari ketiga model.
- Melihat hasil evaluasi model.
- Mengetahui model dengan akurasi tertinggi.

### 🌐 Aplikasi Web Interaktif

- Dikembangkan menggunakan Streamlit.
- Memiliki tampilan sederhana dan mudah digunakan.
- Menampilkan hasil prediksi secara interaktif.

## 🛠️ Teknologi yang Digunakan

### Bahasa Pemrograman

- Python

### Machine Learning dan Deep Learning

- Scikit-learn
- XGBoost
- TensorFlow / Keras

### Pengolahan Data

- Pandas
- NumPy
- Joblib

### Visualisasi Data

- Matplotlib
- Seaborn

### Pengembangan Web

- Streamlit

### Alat Pengembangan

- Visual Studio Code
- Jupyter Notebook
- Git
- GitHub

## 🚀 Instalasi

### Persyaratan

- Python 3.12
- Git
- pip
- Visual Studio Code (disarankan)

### Langkah 1: Clone Repository

```bash
git clone https://github.com/mohammadrazyasaleh-design/Airline-Satisfaction.git
```

### Langkah 2: Masuk ke Direktori Proyek

```bash
cd Airline-Satisfaction
```

### Langkah 3: Membuat Virtual Environment

```bash
python -m venv venv
```

### Langkah 4: Mengaktifkan Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Langkah 5: Menginstal Dependencies

```bash
pip install -r requirements.txt
```

### Langkah 6: Menjalankan Aplikasi

```bash
streamlit run app.py
```

Buka alamat URL lokal yang ditampilkan pada terminal untuk mengakses aplikasi.

## 💻 Cara Penggunaan

1. Buka aplikasi web Airline Satisfaction.
2. Masukkan informasi penumpang yang diperlukan.
3. Pilih atau masukkan informasi penerbangan dan penilaian layanan.
4. Kirim data yang telah dimasukkan.
5. Lihat hasil prediksi kepuasan penumpang.

## 🌐 Demo Aplikasi

### 🚀 Coba Aplikasi Prediksi Kepuasan Penumpang Maskapai

[**Buka Aplikasi Streamlit**](https://airline-satisfaction-vaxhu7tck6magzmtgxgmqg.streamlit.app/)

Aplikasi ini menyediakan tampilan interaktif untuk memprediksi kepuasan penumpang maskapai penerbangan menggunakan model Machine Learning yang telah dilatih.

## 📁 Struktur Proyek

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
│   ├── model_metrics_comparison.png
│   ├── confusion_matrix_comparison.png
│   ├── training_accuracy_comparison.png
│   └── training_loss_comparison.png
│
└── static/
    ├── banner.png
    └── dashboard.png
```

*Struktur di atas menggambarkan susunan file proyek yang direncanakan. Pastikan seluruh folder dan file gambar benar-benar tersedia di repository sebelum menggunakan jalur tersebut.*

## 🔮 Pengembangan Selanjutnya

Beberapa pengembangan yang dapat dilakukan untuk proyek ini antara lain:

- Menambahkan metrik evaluasi lainnya, seperti Precision, Recall, dan F1-Score.
- Meningkatkan tampilan antarmuka aplikasi.
- Menambahkan visualisasi perbandingan model yang lebih terperinci.
- Mencoba algoritma Machine Learning lainnya.
- Meningkatkan performa prediksi melalui hyperparameter tuning.
- Menambahkan riwayat prediksi dan fitur pengunduhan laporan.

## 📝 Kesimpulan

Proyek ini berhasil menerapkan tiga algoritma Machine Learning untuk memprediksi kepuasan penumpang maskapai penerbangan.

Berdasarkan hasil evaluasi, Random Forest memperoleh akurasi pengujian tertinggi sebesar 96,34%, diikuti oleh XGBoost dan Neural Network.

Aplikasi Streamlit mempermudah proses prediksi melalui antarmuka web yang interaktif.

## 📚 Referensi

- [Airline Passenger Satisfaction Dataset – Kaggle](https://www.kaggle.com/datasets/teejmahal20/airline-passenger-satisfaction)
- [Dokumentasi Scikit-learn](https://scikit-learn.org/stable/)
- [Dokumentasi XGBoost](https://xgboost.readthedocs.io/)
- [Dokumentasi TensorFlow](https://www.tensorflow.org/)
- [Dokumentasi Streamlit](https://docs.streamlit.io/)

## 📄 Lisensi

Proyek ini dibuat untuk keperluan pembelajaran dan akademik.

---

**Proyek:** Prediksi Kepuasan Penumpang Maskapai Penerbangan

**Repository:** [Airline-Satisfaction](https://github.com/mohammadrazyasaleh-design/Airline-Satisfaction)

**Aplikasi:** [Demo Langsung Streamlit](https://airline-satisfaction-vaxhu7tck6magzmtgxgmqg.streamlit.app/)

⭐ Jika proyek ini bermanfaat, jangan ragu untuk memberikan bintang pada repository GitHub!
