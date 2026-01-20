import pandas as pd
from pymongo import MongoClient
from datetime import datetime
import os


def flipkart_mongodb_to_excel_remove_duplicates():
    print("🚀 Starting Flipkart MongoDB to Excel Export with Duplicate Removal")
    print("=" * 60)

    try:
        # Step 1: Connect to MongoDB
        client = MongoClient("mongodb://localhost:27017/")
        db = client["flipkart"]
        collection = db["flipkart_data"]

        # Step 2: Fetch all data
        print("Fetching data from MongoDB...")
        cursor = collection.find()
        data_list = list(cursor)

        if not data_list:
            print("❌ No data found in the collection!")
            return

        print(f"✅ Found {len(data_list)} documents")

        # Step 3: Convert to DataFrame
        df = pd.DataFrame(data_list)

        # Step 4: Remove MongoDB _id field
        if '_id' in df.columns:
            df = df.drop('_id', axis=1)

        # Step 5: Show initial statistics
        print(f"📈 Initial record count: {len(df)}")
        print(f"📋 Columns: {list(df.columns)}")

        # Step 6: Identify duplicate columns for Flipkart data
        print("\n🔍 Analyzing data for duplicates...")

        # Flipkart specific columns for duplicate detection
        flipkart_key_columns = ['name', 'price']
        available_columns = [col for col in flipkart_key_columns if col in df.columns]

        print(f"Available key columns for duplicate check: {available_columns}")

        # Step 7: Remove duplicates based on key columns
        if available_columns:
            print(f"\n🧹 Removing duplicates based on: {available_columns}")

            # Count duplicates before removal
            duplicates_before = df.duplicated(subset=available_columns).sum()
            print(f"📊 Found {duplicates_before} duplicate records")

            if duplicates_before > 0:
                # Remove duplicates
                df_clean = df.drop_duplicates(subset=available_columns, keep='first')

                # Show results
                duplicates_removed = len(df) - len(df_clean)
                print(f"✅ Removed {duplicates_removed} duplicates")
                print(f"📊 Clean records: {len(df_clean)}")

                df = df_clean  # Use cleaned data
            else:
                print("✅ No duplicates found!")
        else:
            print("⚠️ No suitable columns found for duplicate detection")
            print("📊 Using all records without duplicate removal")

        # Step 8: Clean and format the data
        print("\n✨ Cleaning and formatting data...")

        # Convert price column to numeric
        if 'price' in df.columns:
            # Extract numeric values from price (remove ₹, commas, etc.)
            df['price_numeric'] = df['price'].replace(r'[^\d.]', '', regex=True)
            df['price_numeric'] = pd.to_numeric(df['price_numeric'], errors='coerce')

            # Keep original price string for display
            df['price_display'] = df['price']
            # df['price'] = df['price_numeric']  # Uncomment if you want to replace with numeric

            # Drop temporary column if not needed
            df = df.drop('price_numeric', axis=1)

        # Clean product names and descriptions
        if 'name' in df.columns:
            df['name'] = df['name'].str.strip()
            df['name'] = df['name'].fillna('N/A')

        if 'description' in df.columns:
            df['description'] = df['description'].str.strip()
            df['description'] = df['description'].fillna('')

        if 'ratings' in df.columns:
            # Clean ratings
            df['ratings'] = df['ratings'].str.extract(r'([\d\.]+)')[0]
            df['ratings'] = pd.to_numeric(df['ratings'], errors='coerce')
            df['ratings'] = df['ratings'].fillna(0)

        # Process bank offers list to string
        if 'bank_offer' in df.columns:
            df['bank_offers_count'] = df['bank_offer'].apply(
                lambda x: len(x) if isinstance(x, list) else 0
            )
            df['bank_offer_text'] = df['bank_offer'].apply(
                lambda x: ' | '.join(x) if isinstance(x, list) and x else 'No offers'
            )

        # Step 9: Generate filename with Flipkart prefix
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"Flipkart_Mobiles_Data_{timestamp}.xlsx"

        # Step 10: Create Excel writer with multiple sheets
        print(f"\n💾 Exporting to {filename}...")

        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Main data sheet
            df.to_excel(writer, sheet_name='All_Mobiles', index=False)

            # Auto-adjust column widths
            worksheet = writer.sheets['All_Mobiles']
            for column in worksheet.columns:
                max_length = 0
                column_letter = column[0].column_letter
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)  # Max width 50
                worksheet.column_dimensions[column_letter].width = adjusted_width

            # Summary statistics sheet
            summary_data = []

            # Basic stats
            summary_data.append(['Total Products', len(df)])

            # Price statistics
            if 'price' in df.columns:
                # Extract numeric prices for calculations
                numeric_prices = df['price'].replace(r'[^\d.]', '', regex=True)
                numeric_prices = pd.to_numeric(numeric_prices, errors='coerce')
                valid_prices = numeric_prices.dropna()

                if len(valid_prices) > 0:
                    summary_data.append(['Average Price', f"₹{valid_prices.mean():,.2f}"])
                    summary_data.append(['Minimum Price', f"₹{valid_prices.min():,.2f}"])
                    summary_data.append(['Maximum Price', f"₹{valid_prices.max():,.2f}"])

            # Ratings statistics
            if 'ratings' in df.columns:
                valid_ratings = df['ratings'].dropna()
                if len(valid_ratings) > 0:
                    summary_data.append(['Average Rating', f"{valid_ratings.mean():.1f}/5"])
                    summary_data.append(['Products with Ratings', f"{len(valid_ratings)}"])

            # Bank offers statistics
            if 'bank_offers_count' in df.columns:
                total_offers = df['bank_offers_count'].sum()
                products_with_offers = (df['bank_offers_count'] > 0).sum()
                summary_data.append(['Total Bank Offers', total_offers])
                summary_data.append(['Products with Offers', products_with_offers])

            summary_df = pd.DataFrame(summary_data, columns=['Metric', 'Value'])
            summary_df.to_excel(writer, sheet_name='Summary', index=False)

            # Ratings distribution sheet
            if 'ratings' in df.columns:
                ratings_dist = df['ratings'].value_counts().reset_index()
                ratings_dist.columns = ['Rating', 'Count']
                ratings_dist = ratings_dist.sort_values('Rating', ascending=False)
                ratings_dist.to_excel(writer, sheet_name='Ratings_Distribution', index=False)

            # Top products by rating sheet
            if 'ratings' in df.columns and 'name' in df.columns and 'price' in df.columns:
                top_products = df[['name', 'ratings', 'price']].copy()
                top_products = top_products.dropna(subset=['ratings'])
                top_products = top_products.sort_values('ratings', ascending=False)
                top_products = top_products.head(20)  # Top 20
                top_products.to_excel(writer, sheet_name='Top_Rated_Products', index=False)

            # Bank offers summary sheet
            if 'bank_offer_text' in df.columns:
                offers_summary = df[['name', 'price', 'bank_offer_text']].copy()
                offers_summary = offers_summary[offers_summary['bank_offer_text'] != 'No offers']
                if len(offers_summary) > 0:
                    offers_summary.to_excel(writer, sheet_name='Products_with_Offers', index=False)

        # Step 11: Final summary
        print("\n🎉 FLIPKART EXPORT SUMMARY:")
        print("=" * 40)
        print(f"📁 File: {filename}")
        print(f"📊 Original records: {len(data_list)}")
        print(f"📈 Final records: {len(df)}")
        print(f"🗑️  Duplicates removed: {len(data_list) - len(df)}")
        print(f"📋 Columns exported: {len(df.columns)}")

        # Show sample of important columns
        if len(df) > 0:
            print(f"\n📱 Sample products:")
            for i, (name, price) in enumerate(zip(df['name'].head(3), df['price'].head(3))):
                print(f"  {i + 1}. {name} - {price}")

            if 'ratings' in df.columns:
                avg_rating = df['ratings'].mean()
                print(f"\n⭐ Average Rating: {avg_rating:.1f}/5")

        # Close connection
        client.close()

        print(f"\n✅ Export completed successfully!")
        print(f"📂 File saved as: {os.path.abspath(filename)}")

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()


def export_flipkart_data_with_filters(min_rating=None, min_price=None, max_price=None):
    """Export Flipkart data with filters"""
    print(f"\n🔍 Exporting data with filters:")
    if min_rating:
        print(f"   Minimum Rating: {min_rating}")
    if min_price:
        print(f"   Minimum Price: ₹{min_price}")
    if max_price:
        print(f"   Maximum Price: ₹{max_price}")

    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["flipkart"]
        collection = db["flipkart_data"]

        # Build query
        query = {}

        cursor = collection.find(query)
        data_list = list(cursor)

        if not data_list:
            print("❌ No data found!")
            return

        df = pd.DataFrame(data_list)

        if '_id' in df.columns:
            df = df.drop('_id', axis=1)

        # Apply filters
        if min_rating and 'ratings' in df.columns:
            df['ratings_numeric'] = pd.to_numeric(
                df['ratings'].str.extract(r'([\d\.]+)')[0],
                errors='coerce'
            )
            df = df[df['ratings_numeric'] >= min_rating]

        if min_price and 'price' in df.columns:
            df['price_numeric'] = pd.to_numeric(
                df['price'].replace(r'[^\d.]', '', regex=True),
                errors='coerce'
            )
            df = df[df['price_numeric'] >= min_price]

        if max_price and 'price' in df.columns:
            if 'price_numeric' not in df.columns:
                df['price_numeric'] = pd.to_numeric(
                    df['price'].replace(r'[^\d.]', '', regex=True),
                    errors='coerce'
                )
            df = df[df['price_numeric'] <= max_price]

        if len(df) == 0:
            print("❌ No data matches the filters!")
            return

        # Generate filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filter_str = ""
        if min_rating:
            filter_str += f"_rating{min_rating}"
        if min_price:
            filter_str += f"_min{min_price}"
        if max_price:
            filter_str += f"_max{max_price}"

        filename = f"Flipkart_Filtered{filter_str}_{timestamp}.xlsx"

        df.to_excel(filename, index=False)
        print(f"✅ Exported {len(df)} records to {filename}")

        client.close()

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    # Export all data with duplicate removal
    flipkart_mongodb_to_excel_remove_duplicates()

    # Uncomment below to export with filters
    # export_flipkart_data_with_filters(min_rating=4.0, min_price=10000, max_price=30000)

    # Uncomment below for quick export without formatting
    # export_flipkart_simple()