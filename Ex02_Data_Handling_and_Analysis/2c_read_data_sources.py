import pandas as pd

# Read data from various sources
text_df = pd.read_csv('Google_data.csv')
excel_df = pd.read_excel('data.xlsx', sheet_name='Sheet1')
web_df = pd.read_csv('https://raw.githubusercontent.com/cs109/2014_data/master/countries.csv')

# Display data samples
print("Text/CSV Dataset:\n", text_df.head())
print("Excel Dataset:\n", excel_df.head())
print("Web Dataset:\n", web_df.head())

# Handle missing values using modern forward/backward fill syntax
text_df.ffill(inplace=True)
excel_df.bfill(inplace=True)
web_df.dropna(inplace=True)

# Save processed data
text_df.to_csv('processed_text.csv', index=False)
excel_df.to_excel('processed_excel.xlsx', index=False)
