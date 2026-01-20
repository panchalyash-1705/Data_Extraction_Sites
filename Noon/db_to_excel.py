import pandas as pd
from pymongo import MongoClient
from datetime import datetime
import os


def noon_mongodb_to_excel_remove_duplicates():
    print("🚀 Starting Noon MongoDB to Excel Export with Duplicate Removal")
    print("=" * 60)

    try:
        # Step 1: Connect to MongoDB
        client = MongoClient("mongodb://localhost:27017/")
        db = client["noon_db"]
        collection = db["Noon_products"]

        # Step 2: Fetch all data
        print("📊 Fetching data from MongoDB...")
        cursor = collection.find()
        data_list = list(cursor)

        if not data_list:
            print("❌ No data found in the Noon_products collection!")
            return

        print(f"✅ Found {len(data_list)} product documents")

        # Step 3: Convert to DataFrame
        df = pd.DataFrame(data_list)

        # Step 4: Remove MongoDB _id field
        if '_id' in df.columns:
            df = df.drop('_id', axis=1)

        # Step 5: Show initial statistics
        print(f"📈 Initial record count: {len(df)}")
        print(f"📋 Columns: {list(df.columns)}")

        # Step 6: Identify and remove duplicates
        print("\n🔍 Analyzing data for duplicates...")

        # Noon specific columns for duplicate detection
        noon_key_columns = ['url', 'product_name', 'current_price']
        available_columns = [col for col in noon_key_columns if col in df.columns]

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

        # Handle list columns (details and specifications)
        if 'details' in df.columns:
            df['details'] = df['details'].apply(lambda x: ', '.join(x) if isinstance(x, list) else x)

        if 'specifications' in df.columns:
            df['specifications'] = df['specifications'].apply(lambda x: ', '.join(x) if isinstance(x, list) else x)

        # Clean text columns
        text_columns = ['product_name', 'rating', 'discount_info']
        for col in text_columns:
            if col in df.columns:
                df[col] = df[col].astype(str).str.strip()

        # Step 9: Generate filename with Noon prefix
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"Noon_Products_Data_{timestamp}.xlsx"

        # Step 10: Create Excel writer with multiple sheets
        print(f"\n💾 Exporting to {filename}...")

        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Main data sheet
            df.to_excel(writer, sheet_name='All_Products', index=False)

            # Summary statistics sheet
            summary_data = {
                'Metric': [
                    'Total Products',
                    'Products with Discount',
                    'Products with Rating',
                    'Products with Images',
                    'Average Discount Rate'
                ],
                'Value': [
                    len(df),
                    len(df[df['discount_info'] != 'No discount']) if 'discount_info' in df.columns else 'N/A',
                    len(df[df['rating'].notna() & (df['rating'] != 'No rating')]) if 'rating' in df.columns else 'N/A',
                    len(df[df['image_url'].notna()]) if 'image_url' in df.columns else 'N/A',
                    'Calculate from discount_info'  # You can add actual calculation here
                ]
            }
            summary_df = pd.DataFrame(summary_data)
            summary_df.to_excel(writer, sheet_name='Summary', index=False)

            # Price analysis sheet
            if 'current_price' in df.columns:
                price_analysis = {
                    'Price Range': ['Lowest Price', 'Highest Price', 'Average Price'],
                    'Value': [
                        df['current_price'].min() if 'current_price' in df.columns else 'N/A',
                        df['current_price'].max() if 'current_price' in df.columns else 'N/A',
                        'Calculate average'  # Add actual calculation
                    ]
                }
                price_df = pd.DataFrame(price_analysis)
                price_df.to_excel(writer, sheet_name='Price_Analysis', index=False)

            # Products with best discounts sheet
            if 'discount_info' in df.columns:
                discounted_products = df[df['discount_info'] != 'No discount']
                if len(discounted_products) > 0:
                    discounted_products[['product_name', 'current_price', 'original_price', 'discount_info']].to_excel(
                        writer, sheet_name='Discounted_Products', index=False
                    )

        # Step 11: Final summary
        print("\n🎉 NOON EXPORT SUMMARY:")
        print("=" * 40)
        print(f"📁 File: {filename}")
        print(f"📊 Original records: {len(data_list)}")
        print(f"📈 Final records: {len(df)}")
        print(f"🗑️  Duplicates removed: {len(data_list) - len(df)}")
        print(f"📋 Columns exported: {len(df.columns)}")

        # Show sample statistics
        if len(df) > 0:
            print(
                f"⭐ Products with rating: {len(df[df['rating'].notna() & (df['rating'] != 'No rating')]) if 'rating' in df.columns else 'N/A'}")
            print(
                f"🎯 Products with discount: {len(df[df['discount_info'] != 'No discount']) if 'discount_info' in df.columns else 'N/A'}")
            print(
                f"🖼️ Products with images: {len(df[df['image_url'].notna()]) if 'image_url' in df.columns else 'N/A'}")

        # Close connection
        client.close()

        print(f"\n✅ Export completed successfully!")
        print(f"📂 File saved as: {os.path.abspath(filename)}")

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()


# Function to export with custom filters
def export_noon_products_with_filters():
    """Export Noon products with specific filters"""
    print("\n🔍 Exporting Noon products with filters...")

    client = MongoClient("mongodb://localhost:27017/")
    db = client["noon_db"]
    collection = db["Noon_products"]

    # Example filters - modify as needed
    query = {
        # 'rating': {'$ne': 'No rating'},  # Products with ratings
        # 'discount_info': {'$ne': 'No discount'},  # Products with discounts
    }

    data_list = list(collection.find(query))

    if data_list:
        df = pd.DataFrame(data_list)
        if '_id' in df.columns:
            df = df.drop('_id', axis=1)

        # Clean list columns
        if 'details' in df.columns:
            df['details'] = df['details'].apply(lambda x: ', '.join(x) if isinstance(x, list) else x)
        if 'specifications' in df.columns:
            df['specifications'] = df['specifications'].apply(lambda x: ', '.join(x) if isinstance(x, list) else x)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"Noon_Filtered_Products_{timestamp}.xlsx"

        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Filtered_Products', index=False)

            # Add a summary sheet
            summary = pd.DataFrame({
                'Filter Type': ['All Products with Ratings and Discounts'],
                'Record Count': [len(df)]
            })
            summary.to_excel(writer, sheet_name='Filter_Summary', index=False)

        print(f"✅ Exported {len(df)} filtered records to {filename}")
    else:
        print("❌ No data found with the specified filters")

    client.close()


if __name__ == "__main__":
    # Export all Noon products
    noon_mongodb_to_excel_remove_duplicates()

    # Uncomment to export filtered products
    # export_noon_products_with_filters()