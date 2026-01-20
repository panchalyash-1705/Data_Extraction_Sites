from curl_cffi import requests
from pymongo import MongoClient
from parsel import Selector


client = MongoClient('mongodb://localhost:27017/')
db = client['noon_db']
collection = db['Noon_pl_url']
all_urls = list(collection.find({}))
print(f"Found {len(all_urls)} URLs to process")

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9,hi;q=0.8',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
}

for item in all_urls:
    url = item['url']

    response = requests.get(url, headers=headers)

    print(f"URL: {url}")
    print(f"Status: {response.status_code}")
    print("-" * 50)

    selector = Selector(response.text)
    product_name = selector.xpath('//h1/span[@class="ProductTitle-module-scss-module__EXiEUa__title"]/text()').get()
    product_rating = selector.xpath(
        '//span[@class="RatingPreviewStarV2-module-scss-module__0_8vQW__text"]/text()').get()


    dhiram_symbol = selector.xpath(
        '//span[@class="PriceOfferV2-module-scss-module__dHtRPW__currency PriceOfferV2-module-scss-module__dHtRPW__isCurrencySymbol"]/text()').get()
    price = selector.xpath('//span[@class="PriceOfferV2-module-scss-module__dHtRPW__priceNowText"]/text()').get()
    product_price = f"{dhiram_symbol} {price}" if dhiram_symbol and price else None


    original_price = selector.xpath(
        '//span[@class="PriceOfferV2-module-scss-module__dHtRPW__priceWasText"]/text()').get()
    discount_percent = selector.xpath(
        '//span[@class="DiscountTagV2-module-scss-module__JNpmnq__pdpDiscountTextTitle"]/text()').get()
    discount_text = selector.xpath('//div[@class="DiscountTagV2-module-scss-module__JNpmnq__leftCtr"]/text()').get()


    if discount_percent and discount_text:
        coupon_with_discount_percent = f"{discount_percent} {discount_text}"
    else:
        coupon_with_discount_percent = discount_percent or discount_text or "No discount"


    product_image = selector.xpath('//img[@class="imageMagnify"]/@src').get()


    product_details = selector.xpath('//ul//li/text()').getall()
    specifications = selector.xpath('//tr//td/text()').getall()


    cleaned_details = [detail.strip() for detail in product_details if detail.strip()]
    cleaned_specs = [spec.strip() for spec in specifications if spec.strip()]


    print(f"PRODUCT: {product_name}")
    print(f"RATING: {product_rating or 'No rating'}")
    print(f"PRICE: {product_price or 'Price not available'}")
    if original_price:
        print(f"ORIGINAL PRICE: {original_price}")
    print(f"DISCOUNT: {coupon_with_discount_percent}")
    print(f"IMAGE: {product_image}")

    print("\nPRODUCT DETAILS:")
    if cleaned_details:
        for i, detail in enumerate(cleaned_details[:5], 1):
            print(f"   {i}. {detail}")
    else:
        print("No details available")

    print("\nSPECIFICATIONS:")
    if cleaned_specs:
        for i in range(0, min(10, len(cleaned_specs)), 2):
            if i + 1 < len(cleaned_specs):
                print(f"   • {cleaned_specs[i]}: {cleaned_specs[i + 1]}")
    else:
        print("   No specifications available")

    print("=" * 80)
    print()
    product_data = {
        'url': url,
        'product_name': product_name,
        'rating': product_rating,
        'current_price': product_price,
        'original_price': original_price,
        'discount_info': coupon_with_discount_percent,
        'image_url': product_image,
        'details': cleaned_details,
        'specifications': cleaned_specs,
    }


    products_collection = db['Noon_products']
    products_collection.insert_one(product_data)