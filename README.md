# ✈️ Airline Passenger Satisfaction Prediction

**Machine Learning-Based Airline Passenger Satisfaction Prediction**

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)
![Streamlit](https://img.shields.io/badge/Web%20App-Streamlit-red)
![TensorFlow](https://img.shields.io/badge/Deep%20Learning-TensorFlow-orange)

Predicting airline passenger satisfaction through machine learning.

**Analyze · Predict · Evaluate**

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Project Objectives](#-project-objectives)
- [Dataset](#-dataset)
- [Data Preprocessing](#-data-preprocessing)
- [Machine Learning Models](#-machine-learning-models)
- [Performance Comparison & Training Visualization](#-performance-comparison--training-visualization)
- [Project Preview](#-project-preview)
- [Key Features](#-key-features)
- [Technologies Used](#-technologies-used)
- [Installation](#-installation)
- [Usage](#-usage)
- [Live Demo](#-live-demo)
- [Project Structure](#-project-structure)
- [Future Improvements](#-future-improvements)
- [Conclusion](#-conclusion)
- [References](#-references)
- [License](#-license)

## 🎯 Overview

Airline Passenger Satisfaction Prediction is a Machine Learning project designed to predict passenger satisfaction with airline services based on their travel experience.

The project uses passenger information, flight details, and service ratings to classify passengers into two categories:

- **Satisfied**
- **Neutral or Dissatisfied**

Three Machine Learning algorithms are implemented and compared to evaluate their prediction performance.

The prediction results are presented through an interactive web application developed using Streamlit.

### 🌟 Project Highlights

- Three Machine Learning models: Random Forest, XGBoost, and Neural Network.
- Uses the Airline Passenger Satisfaction dataset from Kaggle.
- Includes data preprocessing and model evaluation.
- Compares model performance using test accuracy.
- Interactive Streamlit application for passenger satisfaction prediction.
- Random Forest achieved the highest test accuracy of **96.34%**.

## 🎓 Project Objectives

1. Analyze factors that may influence airline passenger satisfaction.
2. Build Machine Learning models to predict passenger satisfaction.
3. Compare the performance of three Machine Learning algorithms.
4. Develop a simple interactive web application for prediction.

## 📊 Dataset

### Dataset Information

| Attribute | Description |
|---|---|
| Dataset | Airline Passenger Satisfaction |
| Source | Kaggle |
| Publisher | teejmahal20 |
| Training Data | 103,904 rows |
| Testing Data | 25,976 rows |
| Features | Passenger, flight, and service information |
| Target | Satisfaction |
| Data Type | Tabular |

**Dataset Source:** [Airline Passenger Satisfaction Dataset – Kaggle](https://www.kaggle.com/datasets/teejmahal20/airline-passenger-satisfaction)

### Dataset Features

The dataset contains information about:

- Passenger characteristics, including gender, age, and customer type.
- Travel type and flight class.
- Flight distance.
- Ratings of airline facilities and services.
- Departure and arrival convenience.
- Departure and arrival delays.
- Passenger satisfaction.

### 🎯 Target Classification

| Class | Description |
|---|---|
| Satisfied | Passenger is satisfied with the airline service |
| Neutral or Dissatisfied | Passenger is neutral or dissatisfied with the airline service |

## ⚙️ Data Preprocessing

Before training, the dataset is processed to prepare the features for Machine Learning.

The preprocessing workflow includes:

1. Loading the training and testing datasets.
2. Removing unnecessary columns.
3. Handling missing values.
4. Separating numerical and categorical features.
5. Encoding categorical features.
6. Preparing the target variable.
7. Transforming the data using a preprocessing pipeline.

The same preprocessing pipeline is used when preparing input data for prediction.

## 🏗️ Machine Learning Models

Three algorithms are used in this project.

### 1. Random Forest

Random Forest is an ensemble learning algorithm that combines multiple decision trees to produce predictions.

**Characteristics:**
- Uses multiple decision trees.
- Combines predictions from different trees.
- Can handle numerical and categorical features after preprocessing.
- Provides strong classification performance.

### 2. XGBoost

XGBoost is a gradient boosting algorithm that builds decision trees sequentially to improve prediction performance.

**Characteristics:**
- Uses gradient boosting.
- Optimizes prediction errors during training.
- Efficient for structured and tabular datasets.
- Supports classification tasks.

### 3. Neural Network

Neural Network is a deep learning model that learns patterns from data through interconnected layers.

**Architecture Overview:**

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
Prediction
```

**Training Configuration:**
- Optimizer: Adam
- Loss Function: Binary Crossentropy
- Epochs: 10
- Batch Size: 32
- Validation Split: 20%

## 📈 Performance Comparison & Training Visualization

This section presents the evaluation results and visual comparisons of the three Machine Learning models: Random Forest, XGBoost, and Neural Network.

### 🏆 Overall Model Accuracy

All three models are evaluated using the testing dataset.

| Model | Test Accuracy |
|---|---:|
| Random Forest | **96.34%** |
| XGBoost | 96.25% |
| Neural Network | 96.24% |

### 1. Model Accuracy Comparison

This graph illustrates the comparison of test accuracy between the three Machine Learning models.

![Model Accuracy Comparison](results/model_accuracy_comparison.png)

### 2. Model Metrics Comparison

This graph compares the evaluation metrics, including Accuracy, Precision, Recall, and F1-Score, across the three models.

![Model Metrics Comparison](results/model_metrics_comparison.png)

### 3. Confusion Matrix Comparison

The confusion matrix illustrates the correct and incorrect predictions made by each model.

![Confusion Matrix Comparison](results/confusion_matrix_comparison.png)

### 4. Training Accuracy Curve

The training accuracy curve shows the changes in training and validation accuracy during each epoch.

![Training Accuracy Curve](results/training_accuracy_comparison.png)

### 5. Training Loss Curve

The training loss curve shows the changes in training and validation loss during the training process.

![Training Loss Curve](results/training_loss_comparison.png)

### 🥇 Best Model

Random Forest achieved the highest test accuracy of **96.34%**, followed by XGBoost at 96.25% and Neural Network at 96.24%.

The results show that all three models achieved accuracy above 96% on the test dataset.

## 📸 Project Preview

### 1. Application Dashboard

![Airline Satisfaction Dashboard](static/dashboard.png)

### 2. Project Banner

![Airline Satisfaction Banner](static/banner.png)

## 🎨 Key Features

### 🏠 Passenger Satisfaction Prediction

- Enter passenger and flight information.
- Provide ratings for airline services.
- Submit the information for prediction.
- Display the predicted passenger satisfaction category.

### 🤖 Machine Learning Models

- Random Forest prediction.
- XGBoost prediction.
- Neural Network prediction.

### 📊 Model Comparison

- Compare the accuracy of three models.
- View model evaluation results.
- Identify the model with the highest accuracy.

### 🌐 Interactive Web Application

- Developed using Streamlit.
- Simple and user-friendly interface.
- Displays prediction results interactively.

## 🛠️ Technologies Used

### Programming Language
- Python

### Machine Learning and Deep Learning
- Scikit-learn
- XGBoost
- TensorFlow / Keras

### Data Processing
- Pandas
- NumPy
- Joblib

### Data Visualization
- Matplotlib
- Seaborn

### Web Development
- Streamlit

### Development Tools
- Visual Studio Code
- Jupyter Notebook
- Git
- GitHub

## 🚀 Installation

### Prerequisites

- Python 3.12
- Git
- pip
- Visual Studio Code (recommended)

### Step 1: Clone Repository

```bash
git clone https://github.com/mohammadrazyasaleh-design/Airline-Satisfaction.git
```

### Step 2: Enter Project Directory

```bash
cd Airline-Satisfaction
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to access the application.

## 💻 Usage

1. Open the Airline Satisfaction web application.
2. Enter the required passenger information.
3. Select or provide the relevant flight and service ratings.
4. Submit the input data.
5. View the predicted passenger satisfaction result.

## 🌐 Live Demo

### 🚀 Try Airline Passenger Satisfaction Prediction

**[Open Streamlit Application](https://airline-satisfaction-vaxhu7tck6magzmtgxgmqg.streamlit.app/)**

The application provides an interactive interface for predicting airline passenger satisfaction using the trained Machine Learning models.

## 📁 Project Structure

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

*The structure above describes the intended project files. Make sure the image files and folders exist in the repository before relying on these paths.*

## 🔮 Future Improvements

Some possible improvements for this project include:

- Adding more evaluation metrics such as precision, recall, and F1-score.
- Improving the application interface.
- Adding more detailed model comparison visualizations.
- Exploring additional Machine Learning algorithms.
- Improving prediction performance through hyperparameter tuning.
- Adding prediction history and downloadable reports.

## 📝 Conclusion

This project successfully implements three Machine Learning algorithms to predict airline passenger satisfaction.

Based on the evaluation results, Random Forest achieved the highest test accuracy of 96.34%, followed by XGBoost and Neural Network.

The Streamlit application makes the prediction process more accessible through an interactive web interface.

## 📚 References

- [Airline Passenger Satisfaction Dataset – Kaggle](https://www.kaggle.com/datasets/teejmahal20/airline-passenger-satisfaction)
- [Scikit-learn Documentation](https://scikit-learn.org/stable/)
- [XGBoost Documentation](https://xgboost.readthedocs.io/)
- [TensorFlow Documentation](https://www.tensorflow.org/)
- [Streamlit Documentation](https://docs.streamlit.io/)

## 📄 License

This project is intended for educational and academic purposes.

---

**Project:** Airline Passenger Satisfaction Prediction

**Repository:** [Airline-Satisfaction](https://github.com/mohammadrazyasaleh-design/Airline-Satisfaction)

**Application:** [Streamlit Live Demo](https://airline-satisfaction-vaxhu7tck6magzmtgxgmqg.streamlit.app/)

⭐ If you find this project useful, consider giving the repository a star!
