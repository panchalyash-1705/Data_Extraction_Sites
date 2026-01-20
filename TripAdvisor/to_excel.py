import pandas as pd
import re

# Read the CSV file
df = pd.read_csv('ahmedabad_all_hotels_20260102_181750.csv')


# Function to fix URLs
def fix_url(url):
    if pd.isna(url):
        return url
    # If URL doesn't start with http, add the base URL
    if not url.startswith('http'):
        return 'https://www.tripadvisor.in' + url
    return url


# Function to clean price
def clean_price(price):
    if pd.isna(price):
        return price

    # Convert to string if not already
    price_str = str(price)

    # Remove ₹ symbol, commas, and any non-numeric characters except decimal point
    # First check if it's already a clean number
    try:
        # Try to convert directly
        return float(price)
    except:
        # Clean the string
        # Remove ₹ symbol and any currency symbols
        cleaned = re.sub(r'[₹,‚â]', '', price_str)
        # Remove any remaining non-numeric characters except decimal point
        cleaned = re.sub(r'[^\d.]', '', cleaned)

        try:
            return float(cleaned) if cleaned else None
        except:
            return None


# Apply the fixes
df['url'] = df['url'].apply(fix_url)
df['lowest_price'] = df['lowest_price'].apply(clean_price)

# Save to Excel
output_file = 'ahmedabad_all_hotels_cleaned.xlsx'
df.to_excel(output_file, index=False)

print(f"✅ Data has been cleaned and saved to {output_file}")
print(f"📊 Total records processed: {len(df)}")
print(f"🔗 URLs fixed: {df['url'].str.startswith('https://').sum()}/{len(df)}")
print(f"💰 Prices cleaned: {df['lowest_price'].notna().sum()}/{len(df)}")