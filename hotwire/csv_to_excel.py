import pandas as pd

# Read the CSV file
df = pd.read_csv('hotwire.hotwire_sample.csv')

# Remove the special character "â€¢" from the data
df = df.replace('â€¢', '', regex=True)

# Clean specific columns
# Remove "•" and text after it in total_time_duration column
df['total_time_duration'] = df['total_time_duration'].str.split('•').str[0].str.strip()

# Clean price column - remove $ and commas, convert to numeric
df['price'] = df['price'].str.replace('$', '', regex=False).str.replace(',', '').astype(float)

# Clean time columns
df['takeoff_time'] = df['takeoff_time'].str.strip()
df['landing_time'] = df['landing_time'].str.strip()

# Save to Excel
df.to_excel('hotwire_flights_cleaned.xlsx', index=False)

print(f"Data has been cleaned and saved to 'hotwire_flights_cleaned.xlsx'")
print(f"Shape of the data: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print(f"First few rows:\n{df.head()}")