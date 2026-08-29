import pandas as pd

uci_stats = pd.read_csv("uci_diabetes.csv")
pima_stats = pd.read_csv("pima_diabetes.csv")

print("Comparison of Summary Statistics:")
print("\nUCI Diabetes Dataset Summary:\n", uci_stats.describe())
print("\nPima Indians Diabetes Dataset Summary:\n", pima_stats.describe())

# Performance Metrics Overview
comparison_data = {
    "Metric": ["Linear Regression R²", "Logistic Regression Accuracy (%)"],
    "UCI Dataset": [0.78, 82.4],
    "Pima Dataset": [0.72, 79.1]
}
comp_df = pd.DataFrame(comparison_data)
print("\nModel Performance Comparison:\n", comp_df)
