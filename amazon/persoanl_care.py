from curl_cffi import requests
from parsel import Selector
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["Amazon"]
collection = db["Personal_care_Sample"]

cookies = {
    'session-id': '520-9834953-1780039',
    'i18n-prefs': 'INR',
    'ubid-acbin': '523-8966862-0633837',
    'sso-state-acbin': 'Xdsso|ZQGpM_PjAWpu_q-w-I7uObsfh5W8GsGPzfqSUC-OHBFg5eeLOxjTLOnccmdjjFoWL5TSGPl6zuEVtKXMbVh2t4VqJfBuRPw_96cygTYVoqxt-7HX',
    'sst-acbin': 'Sst1|PQFd6PXmslAWpYkcglgaXxQRCZnFHcneYN67tPi7gVRRUFLzyW6Se3mh2mkBWG87Zzqfhddz7CrTJtKqUeXht7yGvmVT59lkit3MVx2idY627jV68c-SwaNrh-TnajFg77ezTPmIhCEq2CeDz7qVKjJxvKOVjOD88a3tKKoqJa3rnbVDE7DIn13ZADb2H99opO_81-N0QyEfn3EJJt4otnwqzfaZUOj0FowNMT7j0h9sp8yH6Kp-t4O-ruW2-HP0yEXeANhzvjjvU8k4n7rh3oc7rKjapjNvQybLBwbckkWOSd8',
    'at-acbin': 'Atza|gQAITCluAwEBAvutEPKrfq9FUzDwqyFFo8F1WechwCogWDFbx9R00CWAX4cLI_XiOZZirgWWuwaBBZIwHgtpbglF-TNRJF-3CyrncBPQBHYCoDji18N2e1T7o_8XXYISsrmXwrIOA_Qaw8dGzoSwAWic9BcU5OwYQpNJIu3dFdVHspXfXU5IwPZKqwB0jVfWHUGZSfPFD4fb5K7tbZT2k_sRQT1Ui7JpB1VZ_EWzPDWLrWGlKpUDUT7sUL6Fgx5A2SWoeaSnOFfPf7oESrus4bHClXdi7cdcoUG4OBaVUXTiBs0PkGkkSuKkj4RNXIcxWr55NdtjVsbt4oXHrg03eA',
    'sess-at-acbin': '"+N0rIibpkLJRBVL7R7oLVJUVE4MjzvNuEkP7IQ4ZRyE="',
    'session-id-time': '2082787201l',
    'lc-acbin': 'en_IN',
    'x-acbin': '"iauml?I6JhWj?ek2Bz6dRqFZqHWsr@7qQNiH9lsuLJTP9kg0H1e0QWtOaexVpUbP"',
    'session-token': 'qz+QcsOZONLsnFTdu6sBnOrlN2/5RMoZpM8nGdLK/QBdNAo/viCU8kf3Ym0QEQl/fkJt16jVpwdsHwYPK6h4crD7IYtLDo8ktUolYhM5C5DLTOkQcEQ+Y0NgoyE9Fw6Q2CQpGmxNi7gxjRxPGWyXzZec2h2oZcrQK6OHnFyXuzfiyHDOxiVuDMcGiYKrMwxAGSKFQXj/0dOMUxy7BEy9Syo7m9av0BMqWTGo57PY8uz7WokugqYGBs7yrlKrwsAsIsoxpH5DErDOpZ7Z2d3S6udcXIv9Xx6S7vo6kyGTmcEBQ7Rp38eklNf7cQ8FOS9eQ1/p/EaW5Kl0gBm0Gp/NopfMIBCXN/4dWGxXS7GVRt5jkuoWcZi2ChzAyS0rjquN',
    'csm-hit': 'tb:3KPCYJFBF75DV8ENTNDB+sa-JJ4K3J1FG8NSD251E53E-XCJTT2PN8HSQQ771M6ND|1767786484488&t:1767786484488&adb:adblk_no',
    'rxc': 'ABI446OkHBvks/gXIU0',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9,hi;q=0.8',
    'cache-control': 'max-age=0',
    'device-memory': '8',
    'downlink': '8.85',
    'dpr': '1.25',
    'ect': '4g',
    'priority': 'u=0, i',
    'referer': 'https://www.amazon.in/?&tag=googhydrabk1-21&ref=pd_sl_5szpgfto9i_e&adgrpid=155259813593&hvpone=&hvptwo=&hvadid=674893540034&hvpos=&hvnetw=g&hvrand=9830208632814154254&hvqmt=e&hvdev=c&hvdvcmdl=&hvlocint=&hvlocphy=9197679&hvtargid=kwd-64107830&hydadcr=14452_2316413&gad_source=1',
    'rtt': '300',
    'sec-ch-device-memory': '8',
    'sec-ch-dpr': '1.25',
    'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    'sec-ch-ua-full-version-list': '"Google Chrome";v="143.0.7499.170", "Chromium";v="143.0.7499.170", "Not A(Brand";v="24.0.0.0"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-ua-platform-version': '"15.0.0"',
    'sec-ch-viewport-width': '1536',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    'viewport-width': '1536',
}
for page_num in range(1,6):
    print(f"scraping page {page_num}")
    params = {
        'k': 'personal care products',
        'page': str(page_num),
        'xpid': 'HujnJPMceYuZ4',
        'crid': 'RKF6S22V0P72',
        'qid': '1767786290',
        'sprefix': 'perosnal care ,aps,663',
        'ref': 'sr_pg_2',
    }

    response = requests.get('https://www.amazon.in/s', params=params, cookies=cookies, headers=headers)
    selector = Selector(response.text)


    product_selectors = selector.xpath('//div[@class="a-section a-spacing-base desktop-grid-content-view"]')

    print(f"Found {len(product_selectors)} products")

    for product in product_selectors:

        name = product.xpath('.//h2[@class="a-size-base-plus a-spacing-none a-color-base a-text-normal"]//span/text()').get()
        brand = product.xpath('.//span[@class="a-size-base-plus a-color-base"]/text()').get()
        rating = product.xpath('.//span[@class="a-size-small a-color-base"]/text()').get()
        rating_count = product.xpath('.//span[@class="a-size-mini puis-normal-weight-text s-underline-text"]/text()').get()
        # price_symbol = product.xpath('.//span[@class="a-price-symbol"]/text()').get()
        price = product.xpath('.//span[@class="a-price-whole"]/text()').get()
        discount = product.xpath('.//span[contains(text(), "%")]/text()').get()
        image_url= product.xpath('.//img[@class="s-image"]/@src').get()

        product_data ={
        'name':name,
        'brand':brand,
        'rating':rating,
        'rating_count':rating_count,
        'price':price,
        'discount':discount,
        'image_url':image_url,
        }

        collection.insert_one(product_data)
        print(f"{name} added to MongoDB")
        print(f"{brand} added to MongoDB")
        print(f"{rating} added to MongoDB")
        print(f"{rating_count} added to MongoDB")
        print(f"{price} added to MongoDB")
        print(f"{discount} added to MongoDB")
        print(f"{image_url} added to MongoDB")
