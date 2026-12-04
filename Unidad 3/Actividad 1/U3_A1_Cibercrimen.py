import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

# 1. Carga y preparación del dataset
df = pd.read_csv("Dataset_cibercrimen.csv")
feature_cols = [col for col in df.columns if col != "Correcta"]
X = df[feature_cols].values
y = (df["Correcta"] == "Si").astype(int).values  # 1 = Si (cibercrimen), 0 = No

# 2. División estratificada 80% entrenamiento / 20% prueba
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# 3. Estandarización ajustada únicamente en entrenamiento
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 4. Entrenamiento y evaluación de Red Neuronal (MLP)
mlp = MLPClassifier(
    hidden_layer_sizes=(64, 32),
    activation="relu",
    solver="adam",
    max_iter=500,
    random_state=42,
)
mlp.fit(X_train_scaled, y_train)
y_pred_mlp = mlp.predict(X_test_scaled)

# 5. Entrenamiento y evaluación de Máquina de Soporte Vectorial (SVC)
svm = SVC(kernel="rbf", C=1.0, gamma="scale", random_state=42)
svm.fit(X_train_scaled, y_train)
y_pred_svm = svm.predict(X_test_scaled)

# 6. Registro de métricas y matriz de confusión
for nombre, y_pred in [
    ("Red Neuronal (MLP)", y_pred_mlp),
    ("Máquina de Soporte Vectorial (SVM - RBF)", y_pred_svm),
]:
    vn, fp, fn, vp = confusion_matrix(y_test, y_pred).ravel()
    print(f"--- {nombre} ---")
    print(f"VP: {vp} | FP: {fp} | VN: {vn} | FN: {fn}")
    print(f"Accuracy:  {accuracy_score(y_test, y_pred):.4f}")
    print(f"Precision: {precision_score(y_test, y_pred):.4f}")
    print(f"Recall:    {recall_score(y_test, y_pred):.4f}")
    print(f"F1-score:  {f1_score(y_test, y_pred):.4f}\n")