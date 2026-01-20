import pandas as pd
from pymongo import MongoClient
from datetime import datetime
import os


def mongodb_to_excel_remove_duplicates():
    print("🚀 Starting MongoDB to Excel Export with Duplicate Removal")
    print("=" * 60)

    try:
        # Step 1: Connect to MongoDB
        client = MongoClient("mongodb://localhost:27017/")
        db = client["Airbnb_Data"]
        collection = db["Airbnb_Sample"]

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

        # Step 6: Identify duplicate columns for Airbnb data
        print("\n🔍 Analyzing data for duplicates...")

        # Use only hashable columns for duplicate detection
        potential_key_columns = ['listing_id', 'title', 'location']
        available_columns = [col for col in potential_key_columns if col in df.columns]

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

        # Step 8: Generate filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"Airbnb_Data_{timestamp}.xlsx"

        # Step 9: Export to Excel
        print(f"\n💾 Exporting to {filename}...")

        # Create a writer object for Excel
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Export main data
            df.to_excel(writer, sheet_name='All_Listings', index=False)

            # Optional: Create a summary sheet
            summary_data = {
                'Metric': ['Total Listings', 'Total Pages', 'Properties with Ratings'],
                'Value': [
                    len(df),
                    df['page'].max() if 'page' in df.columns else 'N/A',
                    df['avg_rating'].count() if 'avg_rating' in df.columns else 'N/A'
                ]
            }
            summary_df = pd.DataFrame(summary_data)
            summary_df.to_excel(writer, sheet_name='Summary', index=False)

        # Step 10: Summary
        print("\n🎉 EXPORT SUMMARY:")
        print("=" * 30)
        print(f"📁 File: {filename}")
        print(f"📊 Original records: {len(data_list)}")
        print(f"📈 Final records: {len(df)}")
        print(f"🗑️  Duplicates removed: {len(data_list) - len(df)}")
        print(f"📋 Columns exported: {len(df.columns)}")

        # Show some sample data info
        if len(df) > 0:
            print(f"📍 Sample locations: {df['location'].head(3).tolist() if 'location' in df.columns else 'N/A'}")
            if 'price' in df.columns:
                print(f"💰 Price range sample: {df['price'].head(5).tolist()}")

        # Close connection
        client.close()

    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    mongodb_to_excel_remove_duplicates()