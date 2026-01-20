import requests
from pymongo import MongoClient
from parsel import Selector

client = MongoClient('mongodb://localhost:27017/')
db = client["flipkart"]
collection = db["flipkart_data"]

cookies = {
    'Network-Type': '3g',
    'T': 'cm0g6aufa0kvg20cth0nsfmd3-BR1724989652614',
    'dpr': '1',
    'vh': '945',
    'vw': '1920',
    'K-ACTION': 'null',
    'ud': '6.vlZgohnaUd0_DVPJq-kjaqeuc6RFJeXx-nDLXrBlhpSZGvVUSz1l9PZqUsey8ZRycrIK9WebfLb4dQzOirCR5UR3tEwccUGGeCgRtGWjYUcceX-DmXVxBfFIvgMOmb5YMMNlI-GzoEViGPgJqGKeWA',
    'rt': 'null',
    '_gcl_au': '1.1.1858452076.1763817017',
    'at': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCIsImtpZCI6IjFkOTYzYzUwLTM0YjctNDA1OC1iMTNmLWY2NDhiODFjYTBkYSJ9.eyJleHAiOjE3NjcwODE1MzUsImlhdCI6MTc2NTM1MzUzNSwiaXNzIjoia2V2bGFyIiwianRpIjoiZTBhYTllZmEtOTIwYi00ZjEwLWEwN2QtNzJlOGI3YTIyNjQ3IiwidHlwZSI6IkFUIiwiZElkIjoiY20wZzZhdWZhMGt2ZzIwY3RoMG5zZm1kMy1CUjE3MjQ5ODk2NTI2MTQiLCJrZXZJZCI6IlZJQjJGMjk0ODI0M0E0NDkxM0IwQjE4N0FFNEVCMTM4NzciLCJ0SWQiOiJtYXBpIiwidnMiOiJMTyIsInoiOiJIWUQiLCJtIjp0cnVlLCJnZW4iOjR9.bxBNLbr6qJ_QXwobP8P84suFRD0Tx7qH3wKSV0_kMVQ',
    'AMCVS_17EB401053DAF4840A490D4C%40AdobeOrg': '1',
    'AMCV_17EB401053DAF4840A490D4C%40AdobeOrg': '-227196251%7CMCIDTS%7C20433%7CMCMID%7C82587741542336734932666411731111336920%7CMCAAMLH-1765958375%7C12%7CMCAAMB-1765958375%7C6G1ynYcLPuiQxYZrsz_pkqfLG9yMXBpb2zX5dvJdYQJzPXImdj0y%7CMCOPTOUT-1765360775s%7CNONE%7CMCAID%7CNONE',
    'vd': 'VIB2F2948243A44913B0B187AE4EB13877-1753883702287-3.1765353708.1765353535.151529277',
    'S': 'd1t15QFM/az8JYT8KVjI/WHg4P7Yol4n39JzbQZ2K5bge60p1GsvvOo5EGmlCwYCLqPexG7vH5OakEuuqQzdGCxCBnA==',
    'SN': 'VIB2F2948243A44913B0B187AE4EB13877.TOK2807FE1A1AEA4470BB2C1D71341F72A4.1765353718194.LO',
    's_sq': 'flipkart-prd%3D%2526pid%253Dwww.flipkart.com%25253Amobiles%25253Apr%2526pidt%253D1%2526oid%253DfunctionJr%252528%252529%25257B%25257D%2526oidt%253D2%2526ot%253DDIV',
}

headers = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Accept-Language': 'en-US,en;q=0.9,hi;q=0.8',
    'Cache-Control': 'max-age=0',
    'Connection': 'keep-alive',
    'Referer': 'https://www.flipkart.com/mobile-phones-store',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'same-origin',
    'Sec-Fetch-User': '?1',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
    'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    'sec-ch-ua-arch': '"x86"',
    'sec-ch-ua-full-version': '"142.0.7444.176"',
    'sec-ch-ua-full-version-list': '"Chromium";v="142.0.7444.176", "Google Chrome";v="142.0.7444.176", "Not_A Brand";v="99.0.0.0"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-model': '""',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-ua-platform-version': '"15.0.0"',
    # 'Cookie': 'Network-Type=3g; T=cm0g6aufa0kvg20cth0nsfmd3-BR1724989652614; dpr=1; vh=945; vw=1920; K-ACTION=null; ud=6.vlZgohnaUd0_DVPJq-kjaqeuc6RFJeXx-nDLXrBlhpSZGvVUSz1l9PZqUsey8ZRycrIK9WebfLb4dQzOirCR5UR3tEwccUGGeCgRtGWjYUcceX-DmXVxBfFIvgMOmb5YMMNlI-GzoEViGPgJqGKeWA; rt=null; _gcl_au=1.1.1858452076.1763817017; at=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCIsImtpZCI6IjFkOTYzYzUwLTM0YjctNDA1OC1iMTNmLWY2NDhiODFjYTBkYSJ9.eyJleHAiOjE3NjcwODE1MzUsImlhdCI6MTc2NTM1MzUzNSwiaXNzIjoia2V2bGFyIiwianRpIjoiZTBhYTllZmEtOTIwYi00ZjEwLWEwN2QtNzJlOGI3YTIyNjQ3IiwidHlwZSI6IkFUIiwiZElkIjoiY20wZzZhdWZhMGt2ZzIwY3RoMG5zZm1kMy1CUjE3MjQ5ODk2NTI2MTQiLCJrZXZJZCI6IlZJQjJGMjk0ODI0M0E0NDkxM0IwQjE4N0FFNEVCMTM4NzciLCJ0SWQiOiJtYXBpIiwidnMiOiJMTyIsInoiOiJIWUQiLCJtIjp0cnVlLCJnZW4iOjR9.bxBNLbr6qJ_QXwobP8P84suFRD0Tx7qH3wKSV0_kMVQ; AMCVS_17EB401053DAF4840A490D4C%40AdobeOrg=1; AMCV_17EB401053DAF4840A490D4C%40AdobeOrg=-227196251%7CMCIDTS%7C20433%7CMCMID%7C82587741542336734932666411731111336920%7CMCAAMLH-1765958375%7C12%7CMCAAMB-1765958375%7C6G1ynYcLPuiQxYZrsz_pkqfLG9yMXBpb2zX5dvJdYQJzPXImdj0y%7CMCOPTOUT-1765360775s%7CNONE%7CMCAID%7CNONE; vd=VIB2F2948243A44913B0B187AE4EB13877-1753883702287-3.1765353708.1765353535.151529277; S=d1t15QFM/az8JYT8KVjI/WHg4P7Yol4n39JzbQZ2K5bge60p1GsvvOo5EGmlCwYCLqPexG7vH5OakEuuqQzdGCxCBnA==; SN=VIB2F2948243A44913B0B187AE4EB13877.TOK2807FE1A1AEA4470BB2C1D71341F72A4.1765353718194.LO; s_sq=flipkart-prd%3D%2526pid%253Dwww.flipkart.com%25253Amobiles%25253Apr%2526pidt%253D1%2526oid%253DfunctionJr%252528%252529%25257B%25257D%2526oidt%253D2%2526ot%253DDIV',
}
for page_no in range(1, 11):
    print (f"processing page {page_no}")

    params = {
        'sid': 'tyy,4io',
        'otracker': 'categorytree',
        'page': str(page_no),
    }

    response = requests.get('https://www.flipkart.com/mobiles/pr', params=params, cookies=cookies, headers=headers)

    selector = Selector(text=response.text)

    products_data = selector.xpath('.//div[@class="jIjQ8S"]')
    print(f'found:{len(products_data)}products')

    for product in products_data:
        name = product.xpath('.//div[@class="RG5Slk"]/text()').get()
        name = name.strip() if name else 'N/A'
        product_description = product.xpath('.//ul//li/text()').get()
        product_description = ' '.join(product_description)
        ratings = product.xpath('.//div[@class="MKiFS6"]/text()').get()
        ratings = ratings.strip() if ratings else 'N/A'
        price = product.xpath('.//div[@class="hZ3P6w DeU9vF"]/text()').get()
        price = price.strip() if price else 'N/A'
        bank_offer = product.xpath('.//div[@class="HZ0E6r Rm9_cy"]/text()').getall()
        image = product.xpath('.//div[@class="lWX0_T"]//img/@src').get()

        product_details = {
            'name': name,
            'description': product_description,
            'price': price,
            'bank_offer': bank_offer,
            'image': image,
            'ratings': ratings,
        }

        collection.insert_one(product_details)
        print(f"name={name}inserted")
        print(f'price={price}inserted')
        print(f'bank_offer={bank_offer}inserted')
        print(f'image={image}inserted')
        print(f'ratings={ratings}inserted')



