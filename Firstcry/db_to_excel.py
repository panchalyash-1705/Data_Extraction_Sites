    import pandas as pd
    from pymongo import MongoClient
    from datetime import datetime
    import os


    def firstcry_mongodb_to_excel_remove_duplicates():
        print("🚀 Starting FirstCry MongoDB to Excel Export with Duplicate Removal")
        print("=" * 60)

        try:
            # Step 1: Connect to MongoDB
            client = MongoClient("mongodb://localhost:27017/")
            db = client["first_cry_db"]
            collection = db["firstcry_sample"]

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

            # Step 6: Identify duplicate columns for FirstCry data
            print("\n🔍 Analyzing data for duplicates...")

            # FirstCry specific columns for duplicate detection
            firstcry_key_columns = ['ProductID', 'ProductName', 'brand_name', 'product_mrp']
            available_columns = [col for col in firstcry_key_columns if col in df.columns]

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

            # Convert price columns to numeric and format
            price_columns = ['product_mrp', 'discounted_price', 'first_cry_club_price']
            for col in price_columns:
                if col in df.columns:
                    # Remove any non-numeric characters and convert to float
                    df[col] = pd.to_numeric(df[col], errors='coerce')
                    # Format as currency (optional)
                    # df[col] = df[col].apply(lambda x: f"₹{x:,.2f}" if pd.notnull(x) else "")

            # Clean product names and descriptions
            if 'ProductName' in df.columns:
                df['ProductName'] = df['ProductName'].str.strip()

            if 'product_description' in df.columns:
                df['product_description'] = df['product_description'].str.strip()

            # Step 9: Generate filename with FirstCry prefix
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"FirstCry_Data_{timestamp}.xlsx"

            # Step 10: Create Excel writer with multiple sheets
            print(f"\n💾 Exporting to {filename}...")

            with pd.ExcelWriter(filename, engine='openpyxl') as writer:
                # Main data sheet
                df.to_excel(writer, sheet_name='All_Products', index=False)

                # Summary statistics sheet
                summary_data = {
                    'Metric': ['Total Products', 'Unique Brands', 'Average MRP', 'Average Discounted Price'],
                    'Value': [
                        len(df),
                        df['brand_name'].nunique() if 'brand_name' in df.columns else 'N/A',
                        f"₹{df['product_mrp'].mean():.2f}" if 'product_mrp' in df.columns else 'N/A',
                        f"₹{df['discounted_price'].mean():.2f}" if 'discounted_price' in df.columns else 'N/A'
                    ]
                }
                summary_df = pd.DataFrame(summary_data)
                summary_df.to_excel(writer, sheet_name='Summary', index=False)

                # Brands summary sheet
                if 'brand_name' in df.columns:
                    brand_summary = df['brand_name'].value_counts().reset_index()
                    brand_summary.columns = ['Brand', 'Product Count']
                    brand_summary.to_excel(writer, sheet_name='Brands_Summary', index=False)

            # Step 11: Final summary
            print("\n🎉 FIRSTCRY EXPORT SUMMARY:")
            print("=" * 40)
            print(f"📁 File: {filename}")
            print(f"📊 Original records: {len(data_list)}")
            print(f"📈 Final records: {len(df)}")
            print(f"🗑️  Duplicates removed: {len(data_list) - len(df)}")
            print(f"📋 Columns exported: {len(df.columns)}")

            # Show sample of important columns
            if len(df) > 0:
                print(f"🏷️  Sample brands: {df['brand_name'].unique()[:5] if 'brand_name' in df.columns else 'N/A'}")
                print(
                    f"💰 Price range: ₹{df['product_mrp'].min():.2f} - ₹{df['product_mrp'].max():.2f}" if 'product_mrp' in df.columns else 'N/A')

            # Close connection
            client.close()

            print(f"\n✅ Export completed successfully!")
            print(f"📂 File saved as: {os.path.abspath(filename)}")

        except Exception as e:
            print(f"❌ Error: {e}")
            import traceback
            traceback.print_exc()


    # Additional function to export specific range of pages
    def export_firstcry_data_by_pages(start_page=1, end_page=10):
        """Export FirstCry data for specific page range"""
        print(f"📊 Exporting data for pages {start_page} to {end_page}")

        client = MongoClient("mongodb://localhost:27017/")
        db = client["first_cry_db"]
        collection = db["firstcry_sample"]

        # Query for specific page range
        query = {"page_number": {"$gte": start_page, "$lte": end_page}}
        data_list = list(collection.find(query))

        if data_list:
            df = pd.DataFrame(data_list)
            if '_id' in df.columns:
                df = df.drop('_id', axis=1)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"FirstCry_Pages_{start_page}_{end_page}_{timestamp}.xlsx"
            df.to_excel(filename, index=False)
            print(f"✅ Exported {len(df)} records to {filename}")
        else:
            print("❌ No data found for the specified page range")

        client.close()


    if __name__ == "__main__":
        # Export all data
        firstcry_mongodb_to_excel_remove_duplicates()

        # Uncomment below to export specific page range
        # export_firstcry_data_by_pages(24, 26)