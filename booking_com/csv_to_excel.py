import pandas as pd


try:
    df = pd.read_csv('booking_database.hotels_1.csv', encoding='utf-8')
except UnicodeDecodeError:
    df = pd.read_csv('booking_database.hotels_1.csv', encoding='latin-1')


if '_id' in df.columns:
    df = df.drop('_id', axis=1)


df = df.replace('â‚¹', '₹', regex=True)


df.to_excel('booking_database_hotels_cleaned.xlsx', index=False)

print("File processed successfully!")