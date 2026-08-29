import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

uci_diabetes = pd.read_csv("uci_diabetes.csv")
pima_diabetes = pd.read_csv("pima_diabetes.csv")

features = ["Glucose", "BloodPressure", "BMI"]
target = "Outcome"

def evaluate_logistic_model(df, dataset_name):
    X = df[features]
    y = df[target]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = LogisticRegression()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    
    print(f"{dataset_name} - Logistic Regression Results:")
    print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print(f"Precision: {precision_score(y_test, y_pred, zero_division=0):.4f}")
    print(f"Recall: {recall_score(y_test, y_pred, zero_division=0):.4f}")
    print(f"F1 Score: {f1_score(y_test, y_pred, zero_division=0):.4f}\n")
    return y_test, y_pred

y_test_uci, y_pred_uci = evaluate_logistic_model(uci_diabetes, "UCI Diabetes Dataset")
y_test_pima, y_pred_pima = evaluate_logistic_model(pima_diabetes, "Pima Indians Diabetes Dataset")

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
sns.heatmap(confusion_matrix(y_test_uci, y_pred_uci), annot=True, fmt='d', cmap='Blues', ax=axes[0])
axes[0].set_title("UCI Diabetes - Confusion Matrix")
sns.heatmap(confusion_matrix(y_test_pima, y_pred_pima), annot=True, fmt='d', cmap='Blues', ax=axes[1])
axes[1].set_title("Pima Indians Diabetes - Confusion Matrix")
plt.tight_layout()
plt.show()
