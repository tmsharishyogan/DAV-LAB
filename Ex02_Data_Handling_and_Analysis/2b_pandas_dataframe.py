import pandas as pd

# Load dataset into a DataFrame
df = pd.read_csv('data.csv')

# Display first and last few rows
print("First 5 rows:\n", df.head())
print("Last 5 rows:\n", df.tail())

# Check data types and general info
df.info()

# Summary statistics
print("Summary statistics:\n", df.describe())

# Handle missing values
df.fillna(df.mean(numeric_only=True), inplace=True)

# Create a new column
if 'existing_column' in df.columns:
    df['new_column'] = df['existing_column'] * 2
    series = df['existing_column']
    print("Series addition:", series + 10)

# Grouping and aggregation (Example columns)
if 'category_column' in df.columns and 'numeric_column' in df.columns:
    grouped = df.groupby('category_column')['numeric_column'].mean()
    print("Grouped mean:\n", grouped)
    df_sorted = df.sort_values(by='numeric_column', ascending=False)
    print("Sorted DataFrame: \n", df_sorted)
    masked_df = df[df['numeric_column'] > df['numeric_column'].median()]
    print("Masked DataFrame:\n", masked_df)
    print("Total sum:", df['numeric_column'].sum())
    print("Mean:", df['numeric_column'].mean())
    print("Standard Deviation:", df['numeric_column'].std())

# Clean and export subset
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)
