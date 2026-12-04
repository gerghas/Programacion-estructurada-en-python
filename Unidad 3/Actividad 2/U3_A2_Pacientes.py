import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

# Carga del dataset de 500 pacientes
df = pd.read_csv("Dataset_pacientes_500_final.csv")

# Preparación de características (se excluye ID y la variable objetivo Enfermedad)
X = df.drop(columns=["ID", "Enfermedad"]).copy()
X["Sexo"] = (X["Sexo"] == "M").astype(int)
y = df["Enfermedad"]

# División estratificada 80% entrenamiento / 20% prueba
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Estandarización de variables
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 1. Red Neuronal (MLP)
mlp = MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=1000, random_state=42)
mlp.fit(X_train_scaled, y_train)
y_pred_mlp = mlp.predict(X_test_scaled)

# 2. Máquina de Soporte Vectorial (SVM con kernel RBF)
svm = SVC(kernel="rbf", C=1.0, random_state=42)
svm.fit(X_train_scaled, y_train)
y_pred_svm = svm.predict(X_test_scaled)

for nombre, pred in [("Red Neuronal (MLP)", y_pred_mlp), ("SVM (RBF)", y_pred_svm)]:
    print(f"=== {nombre} ===")
    print(f"Exactitud: {accuracy_score(y_test, pred):.4f}")
    print(f"Precisión: {precision_score(y_test, pred):.4f}")
    print(f"Recall:    {recall_score(y_test, pred):.4f}")
    print(f"F1-score:  {f1_score(y_test, pred):.4f}")
    print("Matriz de confusión:\n", confusion_matrix(y_test, pred))