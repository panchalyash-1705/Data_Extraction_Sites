import pandas as pd

# Read the CSV file
df = pd.read_csv('flipkart.Protein_Sample.csv')

# Strip whitespace from column names
df.columns = df.columns.str.strip()

print(f"Processing {len(df)} records...")

# Function to clean the 'Form' column
def clean_form(form_value):
    if pd.isna(form_value):
        return form_value
    # Remove 'Form: ' prefix if present
    if isinstance(form_value, str) and form_value.startswith('Form: '):
        return form_value.replace('Form: ', '', 1)
    return form_value

# Function to clean the 'Type' column
def clean_type(type_value):
    if pd.isna(type_value):
        return type_value
    # Remove 'Protein Type: ' prefix if present
    if isinstance(type_value, str) and type_value.startswith('Protein Type: '):
        return type_value.replace('Protein Type: ', '', 1)
    return type_value

# Function to clean the 'offer' column
def clean_offer(offer_value):
    if pd.isna(offer_value):
        return offer_value
    if isinstance(offer_value, str):
        # Remove rupee symbol and any other unwanted characters
        offer_value = offer_value.replace('â‚¹', '₹')
        return offer_value
    return offer_value

# Function to clean the 'Source' column
def clean_source(source_value):
    if pd.isna(source_value):
        return source_value
    if isinstance(source_value, str):
        return source_value.strip()
    return source_value

# Function to clean the 'Dietary_Preference' column
def clean_dietary_preference(value):
    if pd.isna(value):
        return value
    if isinstance(value, str):
        # Remove 'Dietary Preference: ' prefix if present
        if value.startswith('Dietary Preference: '):
            value = value.replace('Dietary Preference: ', '', 1)
        return value
    return value

# Function to clean the 'Usage_Guidance' column
def clean_usage_guidance(value):
    if pd.isna(value):
        return value
    if isinstance(value, str):
        # Remove 'Usage ' prefix if present
        if value.startswith('Usage '):
            value = value.replace('Usage ', '', 1)
        return value
    return value

# Apply cleaning functions
df['Form'] = df['Form'].apply(clean_form)
df['Type'] = df['Type'].apply(clean_type)

if 'offer' in df.columns:
    df['offer'] = df['offer'].apply(clean_offer)

df['Source'] = df['Source'].apply(clean_source)
df['Dietary_Preference'] = df['Dietary_Preference'].apply(clean_dietary_preference)
df['Usage_Guidance'] = df['Usage_Guidance'].apply(clean_usage_guidance)

# Save to Excel
output_file = 'cleaned_protein_data.xlsx'
df.to_excel(output_file, index=False)

print(f"Data cleaned and saved to {output_file}")
print("\nColumns cleaned:")
print("- 'Form': Removed 'Form: ' prefix")
print("- 'Type': Removed 'Protein Type: ' prefix")
print("- 'offer': Fixed rupee symbol formatting")
print("- 'Source': Cleaned whitespace")
print("- 'Dietary_Preference': Removed 'Dietary Preference: ' prefix")
print("- 'Usage_Guidance': Removed 'Usage ' prefix")