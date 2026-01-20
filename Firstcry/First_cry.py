import requests
import json
from pymongo import MongoClient
from datetime import datetime
import time


def first_Cry():
    client = MongoClient('mongodb://localhost:27017/')
    db = client['first_cry_db']
    collection = db['firstcry_sample']

    base_url = 'https://www.firstcry.com/svcs/SearchResult.svc/GetSearchResultProductsPaging'
    headers = {
        'sec-ch-ua-platform': '"Windows"',
        'Referer': 'https://www.firstcry.com/clothes-and-shoes/6/0/0?gender=boy,unisex&sort=bestseller&ref2=menu_dd_catlanding',
        'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'X-Requested-With': 'XMLHttpRequest',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
        'Accept': 'application/json, text/javascript, */*; q=0.01',
        'Content-Type': 'application/json; charset=utf-8',
    }

    for page_no in range(1,26   ):
        print(f"\n{'=' * 60}")
        print(f"FETCHING PAGE {page_no}")
        print(f"{'=' * 60}")

        params = {
            'PageNo': str(page_no),
            'PageSize': '20',
            'SortExpression': 'bestseller',
            'OnSale': '6',
            'SearchString': 'brand',
        }

        try:
            response = requests.get(base_url, headers=headers, params=params)
            response.raise_for_status()

            json_response = response.json()
            print(f"Status Code: {response.status_code}")

            if 'ProductResponse' in json_response:
                product_response_str = json_response['ProductResponse']
                print(f"ProductResponse type: {type(product_response_str)}")

                product_response = json.loads(product_response_str)
                print("Keys in parsed ProductResponse:", product_response.keys())

                products = product_response.get('Products', [])
                print(f"Found {len(products)} Products")

                for product in products:
                    product_id = product.get('PId')
                    product_name = product.get('PNm', 'Unknown')[:50]
                    product_description = product.get('PDsc')
                    product_mrp = product.get('MRP')
                    discounted_price = product.get('discprice')
                    first_cry_club_price = product.get('clubprice')
                    brand_name = product.get('BNm')
                    category_name = product.get('CNm')
                    size = product.get('size')

                    product_dict = {
                        'ProductID': product_id,
                        'ProductName': product_name,
                        'product_description': product_description,
                        'product_mrp': product_mrp,
                        'discounted_price': discounted_price,
                        'first_cry_club_price': first_cry_club_price,
                        'brand_name': brand_name,
                        'category_name': category_name,
                        'size': size,
                    }

                    collection.insert_one(product_dict)
                    print(f"Product ID: {product_id}")
                    print(f"Product Name: {product_name}")
                    print(f"Product Description: {product_description}")
                    print(f"Product MRP: {product_mrp}")
                    print(f"Discounted Price: {discounted_price}")
                    print(f"First Cry Club Price: {first_cry_club_price}")
                    print(f"Brand Name: {brand_name}")
                    print(f"Category Name: {category_name}")
                    print(f"Size: {size}")

        except Exception as e:
            print(e)


if __name__ == '__main__':
        first_Cry()