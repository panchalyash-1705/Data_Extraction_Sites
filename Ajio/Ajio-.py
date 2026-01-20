import json
import requests
from pymongo import MongoClient
import time

client = MongoClient("mongodb://localhost:27017/")
db = client["Ajio_Data"]
collection = db["Ajio_Sample"]

headers = {
    'sec-ch-ua-platform': '"Windows"',
    'Referer': 'https://www.ajio.com/search/?text=SHIRT',
    'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'ai': 'www.ajio.com',
    'vr': 'WEB-1.15.0',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
    'Accept': 'application/json',
    'os': '4',
    'ua': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
}


def Ajio_sample():
    total_products = 0

    for page_num in range(1, 46):
        print(f"\n{'=' * 60}")
        print(f"SCRAPING PAGE {page_num}")
        print(f"{'=' * 60}")

        params = {
            'fields': 'SITE',
            'currentPage': str(page_num),
            'pageSize': '45',
            'format': 'json',
            'query': 'SHIRT:relevance',
            'text': 'SHIRT',
            'classifier': 'intent',
            'gridColumns': '3',
            'advfilter': 'true',
            'platform': 'Desktop',
            'is_ads_enable_plp': 'true',
            'is_ads_enable_slp': 'true',
            'showAdsOnNextPage': 'false',
            'displayRatings': 'true',
            'enableRushDelivery': 'true',
            'previousSource': 'Saas',
            'vertexEnabled': 'false',
            'segmentIds': '',
        }

        try:
            response = requests.get('https://www.ajio.com/api/search', params=params, headers=headers)
            json_response = response.json()

            products = json_response.get('products', [])
            print(f"Found {len(products)} products on page {page_num}")

            if len(products) == 0:
                print(" No more products found. Stopping.")
                break

            page_product_count = 0

            for product in products:
                try:
                    brand_name = product.get('fnlColorVariantData', {}).get('brandName', 'N/A')
                    product_name = product.get('name', 'N/A')
                    product_price = product.get('price', {}).get('formattedValue', 'N/A')
                    product_id = product.get('code', 'N/A')
                    product_url = "https://www.ajio.com" + product.get('url', '')
                    discount_percent = product.get('discountPercent', 'N/A')
                    average_rating = product.get('averageRating', 'N/A')

                    print(f"Brand: {brand_name}")
                    print(f"Name: {product_name}")
                    print(f"Price: {product_price}")
                    print(f"ID: {product_id}")
                    print(f"URL: {product_url}")
                    print(f" Discount: {discount_percent}%")
                    print(f"Rating: {average_rating}")
                    print("-" * 50)

                    product_doc = {
                        'brand_name': brand_name,
                        'product_name': product_name,
                        'price': product_price,
                        'product_id': product_id,
                        'url': product_url,
                        'discount_percent': discount_percent,
                        'rating': average_rating,
                        'page_number': page_num
                    }

                    # Insert into MongoDB
                    collection.insert_one(product_doc)
                    page_product_count += 1
                    total_products += 1

                    print(f"Inserted: {brand_name} - {product_name}")

                except Exception as e:
                    print(f"Error processing product: {e}")
                    continue

            print(f"Page {page_num}: Successfully stored {page_product_count} products")

            time.sleep(2)

        except Exception as e:
            print(f"error on page {page_num}: {e}")
            continue

    print(f"\nSCRAPING COMPLETED!")
    print(f"Total products stored in MongoDB: {total_products}")
    print(f"Database: Ajio_Data")
    print(f"Collection: Ajio_Sample")


if __name__ == '__main__':
    Ajio_sample()