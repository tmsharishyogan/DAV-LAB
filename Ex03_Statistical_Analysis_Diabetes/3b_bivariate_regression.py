import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import r2_score, accuracy_score

uci_diabetes = pd.read_csv("uci_diabetes.csv")
pima_diabetes = pd.read_csv("pima_diabetes.csv")

def linear_regression_analysis(df, x_col, y_col, dataset_name):
    X = df[[x_col]]
    y = df[y_col]
    model = LinearRegression()
    model.fit(X, y)
    y_pred = model.predict(X)
    r2 = r2_score(y, y_pred)
    print(f"{dataset_name} - Linear Regression ({x_col} vs {y_col}) R² Score: {r2:.4f}")
    
    plt.scatter(X, y, color='blue', label='Actual Data')
    plt.plot(X, y_pred, color='red', linewidth=2, label='Regression Line')
    plt.xlabel(x_col)
    plt.ylabel(y_col)
    plt.title(f"{dataset_name}: {x_col} vs. {y_col}")
    plt.legend()
    plt.show()

def logistic_regression_analysis(df, features, target, dataset_name):
    X = df[features]
    y = df[target]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"{dataset_name} - Logistic Regression Accuracy: {acc:.4f}")

# Execute analyses
linear_regression_analysis(uci_diabetes, "Glucose", "BMI", "UCI Dataset")
linear_regression_analysis(pima_diabetes, "Glucose", "BMI", "Pima Dataset")

features = ["Glucose", "BloodPressure", "BMI", "Age"]
logistic_regression_analysis(uci_diabetes, features, "Outcome", "UCI Dataset")
logistic_regression_analysis(pima_diabetes, features, "Outcome", "Pima Dataset")
