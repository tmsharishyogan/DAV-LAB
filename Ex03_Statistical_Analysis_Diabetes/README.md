# Experiment 03: Statistical Analysis on Diabetes Datasets

This experiment provides univariate, bivariate, multiple regression, and comparative statistical evaluations comparing the UCI Diabetes and Pima Indians Diabetes datasets.

---

## Sub-Experiments

### 1. 3a: Univariate Analysis (`3a_univariate_analysis.py`)
- Calculates Mean, Median, Mode, Variance, Standard Deviation, Skewness, and Kurtosis for numerical features across both datasets.

### 2. 3b: Bivariate Regression Analysis (`3b_bivariate_regression.py`)
- Linear Regression modeling (`Glucose` vs. `BMI`) with scatter and regression line plots.
- Logistic Regression classification predicting diabetes `Outcome` with accuracy evaluation.

### 3. 3c: Multiple Regression Analysis (`3c_multiple_regression.py`)
- Fits multi-variable linear regression models (`Glucose`, `BloodPressure`, `Age` predicting `BMI`) and computes $R^2$ scores on test splits.

### 4. 3d: Comparative Evaluation (`3d_comparative_analysis.py`)
- Compares statistical properties and predictive model scores ($R^2$, Accuracy) between UCI and Pima diabetes cohorts.

---

## Execution Guide

```bash
python 3a_univariate_analysis.py
python 3b_bivariate_regression.py
python 3c_multiple_regression.py
python 3d_comparative_analysis.py
```
