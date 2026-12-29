# ✈️ Airline Satisfaction Prediction

### Machine Learning-Based Airline Passenger Satisfaction Prediction

Aplikasi berbasis Machine Learning untuk memprediksi tingkat kepuasan penumpang maskapai penerbangan berdasarkan pengalaman dan layanan selama perjalanan.

**Python** · **Streamlit** · **Scikit-learn** · **XGBoost** · **TensorFlow/Keras**

---

## 📋 Table of Contents

- [Overview](#overview)
- [Academic Context](#academic-context)
- [Dataset](#dataset)
- [Data Preprocessing](#data-preprocessing)
- [Machine Learning Models](#machine-learning-models)
- [Model Architecture](#model-architecture)
- [Model Performance](#model-performance)
- [Error Analysis](#error-analysis)
- [Key Features](#key-features)
- [Installation](#installation)
- [Usage](#usage)
- [Live Demo](#live-demo)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Future Improvements](#future-improvements)
- [References](#references)
- [Contributors](#contributors)
- [License](#license)

---

## 🎯 Overview

Airline Satisfaction Prediction is a Machine Learning project designed to predict airline passenger satisfaction based on passenger characteristics, travel information, and service ratings.

The project uses classification algorithms to identify whether a passenger is satisfied or neutral/dissatisfied with airline services.

## 🎓 Academic Context

- **Developer:** Muhammad Razya Saleh
- **Student ID (NIM):** 202510370110298
- **Institution:** Universitas Muhammadiyah Malang
- **Course:** Machine Learning
- **Theme:** Transportation
- **Data Type:** Tabular Data
- **Project Type:** Machine Learning Web Application

## 📊 Dataset

- **Dataset:** Airline Passenger Satisfaction
- **Source:** Kaggle
- **Publisher:** teejmahal20
- **Training Data:** 103,904 records
- **Testing Data:** 25,976 records
- **Target:** Passenger Satisfaction

Dataset source: [Airline Passenger Satisfaction - Kaggle](https://www.kaggle.com/datasets/teejmahal20/airline-passenger-satisfaction)

## ⚙️ Data Preprocessing

The preprocessing process includes:

- Removing unnecessary columns.
- Handling missing values.
- Separating numerical and categorical features.
- Encoding categorical variables.
- Preparing training and testing data.

## 🧠 Machine Learning Models

Three Machine Learning models are used:

1. Random Forest
2. XGBoost
3. Neural Network

## 🏗️ Model Architecture

This project uses three classification models to predict airline passenger satisfaction.

### 1. Random Forest

- Uses multiple decision trees for classification.
- Combines predictions from several trees.
- Provides reliable classification performance.

### 2. XGBoost

- Uses gradient boosting to improve prediction performance.
- Builds decision trees sequentially.
- Focuses on reducing prediction errors.

### 3. Neural Network

- Built using TensorFlow and Keras.
- Uses fully connected Dense layers.
- Applies ReLU and Sigmoid activation functions.
- Uses Dropout to help reduce overfitting.

## 📈 Model Performance

The following table presents the accuracy achieved by each model.

| Model | Accuracy |
|---|---:|
| Random Forest | 96.34% |
| XGBoost | 96.25% |
| Neural Network | 96.21% |

### 📊 Model Accuracy Comparison

The chart below shows the accuracy comparison of the three Machine Learning models.

![Model Accuracy Comparison](results/model_accuracy_comparison.png)

## Confusion Matrix Comparison

Confusion Matrix digunakan untuk melihat perbandingan hasil prediksi dan data sebenarnya dari ketiga model Machine Learning.

### Perbandingan Ketiga Model

![Confusion Matrix Comparison](results/confusion_matrix_comparison.png)

### Random Forest

![Random Forest Confusion Matrix](results/confusion_matrix_random_forest.png)

### XGBoost

![XGBoost Confusion Matrix](results/confusion_matrix_xgboost.png)

### Neural Network

![Neural Network Confusion Matrix](results/confusion_matrix_neural_network.png)

### 📑 Performance Summary

- Random Forest achieved the highest accuracy of 96.34%.
- XGBoost achieved an accuracy of 96.25%.
- Neural Network achieved an accuracy of 96.21%.
- All three models achieved accuracy above 96%.

## 🔍 Error Analysis

The Random Forest classification report shows the following evaluation results:

| Class | Precision | Recall | F1-Score |
|---|---:|---:|---:|
| Neutral or Dissatisfied | 0.96 | 0.98 | 0.97 |
| Satisfied | 0.97 | 0.94 | 0.96 |

The results indicate that the Random Forest model performs well in identifying both passenger satisfaction classes.

## 🎨 Key Features

- Passenger satisfaction prediction.
- Interactive web dashboard.
- Comparison of Machine Learning models.
- Display of prediction results.
- User-friendly interface.

## 🚀 Installation

Follow these steps to run the project locally.

**1. Clone the repository**

```bash
git clone https://github.com/mohammadrazyasaleh-design/Airline-Satisfaction.git
```

**2. Navigate to the project directory**

```bash
cd Airline-Satisfaction
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
streamlit run app.py
```

## 💻 Usage

After running the application, follow these steps:

1. Open the application in your browser.
2. Navigate to the passenger prediction page.
3. Enter the passenger information and service ratings.
4. Submit the input data.
5. View the predicted passenger satisfaction result.
6. Explore the model comparison section to see model performance.

## 🌐 Live Demo

The application deployment is currently in progress.

The public application link will be added after deployment.

## 📁 Project Structure

```text
Airline-Satisfaction/
│
├── .streamlit/
│   └── config.toml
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
│   └── model_accuracy_comparison.png
│
├── .gitignore
├── app.py
├── create_chart.py
├── train.py
├── requirements.txt
└── README.md
```

## 🛠️ Technologies Used

- **Python** – Main programming language.
- **Pandas** – Data processing and manipulation.
- **NumPy** – Numerical computation.
- **Scikit-learn** – Machine Learning preprocessing and evaluation.
- **XGBoost** – Gradient boosting algorithm.
- **TensorFlow / Keras** – Neural Network development.
- **Streamlit** – Interactive web application.
- **Joblib** – Model and preprocessing object storage.
- **Matplotlib** – Data visualization.

## 🔮 Future Improvements

- Improve the application interface.
- Complete application deployment.
- Improve project documentation.
- Add further model evaluation and analysis.
- Explore additional Machine Learning algorithms.

## 📚 References

- [Airline Passenger Satisfaction Dataset - Kaggle](https://www.kaggle.com/datasets/teejmahal20/airline-passenger-satisfaction)
- [Scikit-learn Documentation](https://scikit-learn.org/stable/)
- [XGBoost Documentation](https://xgboost.readthedocs.io/)
- [TensorFlow Documentation](https://www.tensorflow.org/)
- [Streamlit Documentation](https://docs.streamlit.io/)

## 👨‍💻 Contributors

**Muhammad Razya Saleh**

Universitas Muhammadiyah Malang

GitHub: [mohammadrazyasaleh-design](https://github.com/mohammadrazyasaleh-design)

## 📝 License

The license for this project is currently being determined.

---

## 📊 Quick Stats

| Metric | Value |
|---|---|
| Training Records | 103,904 |
| Testing Records | 25,976 |
| Machine Learning Models | 3 |
| Best Model | Random Forest |
| Best Accuracy | 96.34% |
| Project Status | In Progress |

---

*Machine Learning Project — Universitas Muhammadiyah Malang*
