# Experiment 05: Model Building and Validation

This experiment implements predictive model building, cross-evaluation, classification metrics, and time series forecasting.

---

## Sub-Experiments

### 1. 5a: Linear Regression Modeling & Validation (`5a_linear_models.py`)
- Fits Multi-linear regression models predicting Age from physiological factors (`Glucose`, `BloodPressure`, `BMI`).
- Evaluates $R^2$, Mean Squared Error (MSE), and Mean Absolute Error (MAE) on test sets.

### 2. 5b: Logistic Regression & Classification Metrics (`5b_logistic_models.py`)
- Binary classification predicting diabetes outcomes with 80/20 train-test splits.
- Computes Accuracy, Precision, Recall, and F1-scores alongside annotated Confusion Matrix heatmaps.

### 3. 5c: Time Series Analysis, Decomposition & ARIMA Forecasting (`5c_time_series_analysis.py`)
- Trend, Seasonal, and Residual component decomposition.
- Moving Average (7-step window) smoothing.
- Fits ARIMA(5, 1, 0) forecasting models and visualizes actual vs. predicted values.

---

## Execution Guide

```bash
python 5a_linear_models.py
python 5b_logistic_models.py
python 5c_time_series_analysis.py
```
