import pandas as pd
import numpy as np
from scipy.stats import skew, kurtosis

# Import Datasets
uci_diabetes = pd.read_csv("uci_diabetes.csv")
pima_diabetes = pd.read_csv("pima_diabetes.csv")

# Define Numerical Columns
numerical_columns = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI", "DiabetesPedigreeFunction", "Age"]

def univariate_analysis(df, columns):
    stats = {}
    for col in columns:
        if col in df.columns:
            stats[col] = {
                "Mean": np.mean(df[col]),
                "Median": np.median(df[col]),
                "Mode": df[col].mode()[0],
                "Variance": np.var(df[col], ddof=1),
                "Standard Deviation": np.std(df[col], ddof=1),
                "Skewness": skew(df[col].dropna()),
                "Kurtosis": kurtosis(df[col].dropna())
            }
    return pd.DataFrame(stats).T

uci_stats = univariate_analysis(uci_diabetes, numerical_columns)
pima_stats = univariate_analysis(pima_diabetes, numerical_columns)

print("UCI Diabetes Dataset Statistics:\n", uci_stats)
print("\nPima Indians Diabetes Dataset Statistics:\n", pima_stats)
