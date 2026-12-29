
import pandas as pd
import os
import matplotlib.pyplot as plt

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)
# 1. Membaca dataset
train_data = pd.read_csv("dataset/train.csv")
test_data = pd.read_csv("dataset/test.csv")

# 2. Menghapus kolom yang tidak diperlukan
drop_columns = ["Unnamed: 0", "id"]

train_data = train_data.drop(columns=drop_columns)
test_data = test_data.drop(columns=drop_columns)

# 3. Memisahkan fitur dan target
X_train = train_data.drop(columns=["satisfaction"])
y_train = train_data["satisfaction"]

X_test = test_data.drop(columns=["satisfaction"])
y_test = test_data["satisfaction"]

# 4. Menentukan kolom numerik dan kategori
numeric_features = X_train.select_dtypes(
    include=["number"]
).columns.tolist()

categorical_features = X_train.select_dtypes(
    include=["object", "str", "category"]
).columns.tolist()

# 5. Preprocessing data numerik
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# 6. Preprocessing data kategori
categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# 7. Menggabungkan preprocessing
preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])

# 8. Memproses data
X_train_processed = preprocessor.fit_transform(X_train)
X_test_processed = preprocessor.transform(X_test)

print("===== PREPROCESSING BERHASIL =====")
print("Data train:", X_train_processed.shape)
print("Data test:", X_test_processed.shape)

# 9. Training Random Forest
print("\n===== TRAINING RANDOM FOREST =====")

random_forest = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

random_forest.fit(X_train_processed, y_train)

# 10. Prediksi
rf_predictions = random_forest.predict(X_test_processed)

# 11. Evaluasi
rf_accuracy = accuracy_score(y_test, rf_predictions)

print("\n===== HASIL RANDOM FOREST =====")
print("Akurasi:", round(rf_accuracy * 100, 2), "%")
print("\nClassification Report:")
print(classification_report(y_test, rf_predictions))


from xgboost import XGBClassifier

print("\n===== TRAINING XGBOOST =====")

# Mengubah label menjadi angka
y_train_encoded = y_train.map({
    "neutral or dissatisfied": 0,
    "satisfied": 1
})

y_test_encoded = y_test.map({
    "neutral or dissatisfied": 0,
    "satisfied": 1
})

# Membuat model XGBoost
xgboost_model = XGBClassifier(
    n_estimators=100,
    max_depth=6,
    learning_rate=0.1,
    random_state=42,
    eval_metric="logloss",
    n_jobs=-1
)

# Melatih model
xgboost_model.fit(X_train_processed, y_train_encoded)

# Prediksi
xgb_predictions = xgboost_model.predict(X_test_processed)

# Evaluasi
xgb_accuracy = accuracy_score(y_test_encoded, xgb_predictions)

print("\n===== HASIL XGBOOST =====")
print("Akurasi:", round(xgb_accuracy * 100, 2), "%")
print("\nClassification Report:")
print(classification_report(y_test_encoded, xgb_predictions))


import tensorflow as tf
from sklearn.preprocessing import LabelEncoder

print("\n===== TRAINING NEURAL NETWORK =====")

# Mengubah data menjadi format yang sesuai
X_train_nn = X_train_processed
X_test_nn = X_test_processed

# Mengubah label menjadi angka
label_encoder = LabelEncoder()

y_train_nn = label_encoder.fit_transform(y_train)
y_test_nn = label_encoder.transform(y_test)

# Membuat model Neural Network
neural_network = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(X_train_nn.shape[1],)),
    tf.keras.layers.Dense(128, activation="relu"),
    tf.keras.layers.Dropout(0.2),
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dense(1, activation="sigmoid")
])

# Mengatur model
neural_network.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"]
)

# Melatih model
neural_network.fit(
    X_train_nn,
    y_train_nn,
    epochs=10,
    batch_size=32,
    validation_split=0.2,
    verbose=1
)

# Evaluasi
nn_loss, nn_accuracy = neural_network.evaluate(
    X_test_nn,
    y_test_nn,
    verbose=0
)

print("\n===== HASIL NEURAL NETWORK =====")
print("Akurasi:", round(nn_accuracy * 100, 2), "%")


import joblib
import os

# Membuat folder models jika belum ada
os.makedirs("models", exist_ok=True)

# Menyimpan preprocessing
joblib.dump(preprocessor, "models/preprocessor.pkl")

# Menyimpan model Random Forest
joblib.dump(random_forest, "models/random_forest.pkl")

# Menyimpan model XGBoost
joblib.dump(xgboost_model, "models/xgboost_model.pkl")

# Menyimpan model Neural Network
# Menyimpan model Neural Network
neural_network.save(
    "models/neural_network.keras",
    save_format="keras"
)

print("\n===== SEMUA MODEL BERHASIL DISIMPAN =====")