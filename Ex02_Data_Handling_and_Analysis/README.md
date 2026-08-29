# Experiment 02: Data Handling and Analysis

This directory contains programs demonstrating array manipulations, DataFrame operations, reading from multiple data sources, and exploratory descriptive analysis.

---

## Sub-Experiments

### 1. 2a: NumPy Operations and Array Manipulations (`2a_numpy_operations.py`)
- Array initialization (1D, 2D, 0D, ones)
- Indexing, slicing, masking, and reshaping
- Arithmetic and statistical aggregations (`mean`, `std`, `sum`)
- Structured array creation

### 2. 2b: Pandas DataFrame Operations (`2b_pandas_dataframe.py`)
- CSV loading, inspection (`head`, `tail`, `info`, `describe`)
- Missing value imputation and series manipulation
- GroupBy aggregations and boolean filtering
- Deduplication and cleanup

### 3. 2c: Reading Data from Multi-Format Sources (`2c_read_data_sources.py`)
- Ingesting CSV / Text, Excel workbooks, and remote Web datasets
- Applying forward-fill (`ffill`) and backward-fill (`bfill`) methods
- Exporting processed datasets

### 4. 2d: Descriptive Analytics on Iris Dataset (`2d_descriptive_analytics_iris.py`)
- Dataset overview and descriptive statistics
- Distribution histograms and Boxplots using Seaborn/Matplotlib
- Pairplots for multi-variable feature relationships

---

## Execution Guide

```bash
# Run NumPy Operations
python 2a_numpy_operations.py

# Run Pandas DataFrame Manipulations
python 2b_pandas_dataframe.py

# Run Multi-Source Ingestion
python 2c_read_data_sources.py

# Run Descriptive Analytics on Iris Dataset
python 2d_descriptive_analytics_iris.py
```
