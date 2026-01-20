from curl_cffi import requests
from parsel import Selector
import json
import pydash,datetime,os
from pymongo import MongoClient

date_str = datetime.datetime.now().strftime("%Y-%m-%d")
mydir = fr'D:\PageSave'
save_page = fr'{mydir}\etsycloth\{date_str}'
os.makedirs(save_page, exist_ok=True)

client = MongoClient("mongodb://localhost:27017/")
db = client["etsy_cloth"]
collection = db["etsy_cloth_sample"]


cookies = {
    'uaid': 'pen-9_RFDsSrvJ0oUICqcH6PDitjZACCzOyEMzC6Wqk0MTNFyUrJ3dsvxNnXJNWgMDXcPLnCMMokssI80sU8pKjcRKmWAQA.',
    'user_prefs': '7cz7pPIWokb2Hl17HAB-pahSULFjZACCzOyEMzA6WsnTL0hJJ680J0dHKTVP19NPSUcJRIBFjCAULiKWAQA.',
    'fve': '1768644812.0',
    '_fbp': 'fb.1.1768644812098.2677316733140533',
    'exp_ebid': 'm=LKRivUw2h4Ntorx1N12sWDuwUlWfilBZx8b2J1BZQMM%3D,v=R2qiQEcUJhEk00gi1_pzALpGeBTO1H49',
    'ua': '531227642bc86f3b5fd7103a0c0b4fd6',
    '_gcl_au': '1.1.882565480.1768644826',
    '_axwrt': '381a666d-ae93-446e-b47a-860e26a9e514',
    '_ga': 'GA1.1.1483056052.1768644827',
    'lantern': '19481fa9-bbb6-493d-a2ed-a4a586fe46f7',
    '_pin_unauth': 'dWlkPVlUa3pObU0zT1dVdFkyRTJNaTAwWVRZekxXSm1ZVGN0TnpNMU9HTTFaamhsWldOaQ',
    '_ga_KR3J610VYM': 'GS2.1.s1768644827$o1$g1$t1768644899$j59$l0$h0',
    '_uetsid': '36f94600f38d11f09ad875c350c78003',
    '_uetvid': '36f98a50f38d11f09db8f3e53c20d4eb',
    'datadome': 'iUyQUaUYsiJQcf__5sJSiKiM5uUVgI7ks0ZADRtpUete4l5pAtLvPKwcKS8Vq6QmDVV5ElfCfQFoudWC6NExAXR5I20ywHiks2qkgDR57YeS4OYMU5R~LOQJKzBhxeMg',
    'ax_visitor': '%7B%22firstVisitTs%22%3A1768644826868%2C%22lastVisitTs%22%3Anull%2C%22currentVisitStartTs%22%3A1768644826868%2C%22ts%22%3A1768644906227%2C%22visitCount%22%3A1%7D',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9,hi;q=0.8',
    'cache-control': 'max-age=0',
    'downlink': '3.9',
    'dpr': '1.25',
    'ect': '4g',
    'priority': 'u=0, i',
    'referer': 'https://www.etsy.com/in-en/c/clothing/mens-clothing/shirts-and-tees?explicit=1&ref=catcard-444-543535285',
    'rtt': '200',
    'sec-ch-dpr': '1.25',
    'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    'sec-ch-ua-arch': '"x86"',
    'sec-ch-ua-bitness': '"64"',
    'sec-ch-ua-full-version-list': '"Google Chrome";v="143.0.7499.170", "Chromium";v="143.0.7499.170", "Not A(Brand";v="24.0.0.0"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-ua-platform-version': '"15.0.0"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    # 'cookie': 'uaid=pen-9_RFDsSrvJ0oUICqcH6PDitjZACCzOyEMzC6Wqk0MTNFyUrJ3dsvxNnXJNWgMDXcPLnCMMokssI80sU8pKjcRKmWAQA.; user_prefs=7cz7pPIWokb2Hl17HAB-pahSULFjZACCzOyEMzA6WsnTL0hJJ680J0dHKTVP19NPSUcJRIBFjCAULiKWAQA.; fve=1768644812.0; _fbp=fb.1.1768644812098.2677316733140533; exp_ebid=m=LKRivUw2h4Ntorx1N12sWDuwUlWfilBZx8b2J1BZQMM%3D,v=R2qiQEcUJhEk00gi1_pzALpGeBTO1H49; ua=531227642bc86f3b5fd7103a0c0b4fd6; _gcl_au=1.1.882565480.1768644826; _axwrt=381a666d-ae93-446e-b47a-860e26a9e514; _ga=GA1.1.1483056052.1768644827; lantern=19481fa9-bbb6-493d-a2ed-a4a586fe46f7; _pin_unauth=dWlkPVlUa3pObU0zT1dVdFkyRTJNaTAwWVRZekxXSm1ZVGN0TnpNMU9HTTFaamhsWldOaQ; _ga_KR3J610VYM=GS2.1.s1768644827$o1$g1$t1768644899$j59$l0$h0; _uetsid=36f94600f38d11f09ad875c350c78003; _uetvid=36f98a50f38d11f09db8f3e53c20d4eb; datadome=iUyQUaUYsiJQcf__5sJSiKiM5uUVgI7ks0ZADRtpUete4l5pAtLvPKwcKS8Vq6QmDVV5ElfCfQFoudWC6NExAXR5I20ywHiks2qkgDR57YeS4OYMU5R~LOQJKzBhxeMg; ax_visitor=%7B%22firstVisitTs%22%3A1768644826868%2C%22lastVisitTs%22%3Anull%2C%22currentVisitStartTs%22%3A1768644826868%2C%22ts%22%3A1768644906227%2C%22visitCount%22%3A1%7D',
}


def etsy_cloth():
    for page_num in range(1,8):
        print(f"Page Number: {page_num}")
        params = {
            'explicit': '1',
            'ref': 'pagination',
            'page':str(page_num),
        }
        try:
            response = requests.get(
                'https://www.etsy.com/in-en/c/clothing/mens-clothing/shirts-and-tees',
                params=params,
                cookies=cookies,
                headers=headers,
                impersonate="chrome120"
            )
            selector = Selector(text=response.text)
            print(f"Status Code: {response.status_code}")
        except Exception as e:
            print(f"Request Error: {e}")
            return

        json_ld_scripts = selector.xpath('//script[@type="application/ld+json"]')

        # print(f"Found {len(json_ld_scripts)} JSON-LD scripts")

        for i, script in enumerate(json_ld_scripts, 1):
            script_content = script.get()
            json_content = None
            try:
                json_str = script_content.replace('<script type="application/ld+json">', '').replace('</script>',
                                                                                                     '').strip()
                json_content = json.loads(json_str)
            except json.JSONDecodeError:
                import re
                json_match = re.search(r'<script[^>]*>([\s\S]*?)</script>', script_content)
                if json_match:
                    try:
                        json_content = json.loads(json_match.group(1).strip())
                    except:
                        continue

            if json_content:
                if isinstance(json_content, dict):
                    if json_content.get('@type') == 'ItemList' or \
                            ('@graph' in json_content and any(
                                item.get('@type') == 'ItemList' for item in json_content.get('@graph', []))):

                        print(f"\n=== Found ItemList JSON-LD (Script #{i}) ===")
                        item_list = None
                        if json_content.get('@type') == 'ItemList':
                            item_list = json_content
                        elif '@graph' in json_content:
                            for item in json_content['@graph']:
                                if item.get('@type') == 'ItemList':
                                    item_list = item
                                    break

                        if item_list and 'itemListElement' in item_list:
                            timestamp = datetime.datetime.now().strftime("%H%M%S")
                            file_name = f"{save_page}/etsy_clothes_tees_page_{timestamp}_{'1'}.json"
                            with open(file_name, 'w', encoding="utf-8") as f:
                                json.dump(item_list, f, indent=2, ensure_ascii=False)
                            # print(
                            #     f"Total Items in List: {item_list.get('numberOfItems', len(item_list.get('itemListElement', [])))}")
                            # print(item_list)
                            data_list= pydash.get(item_list, 'itemListElement')

                            print("DataLIst::",data_list)
                            for data in data_list:
                                id = pydash.get(data, 'position')
                                name = pydash.get(data, '.item.name')
                                image = pydash.get(data, '.item.image')
                                url = pydash.get(data, '.item.url')
                                brand = pydash.get(data, '.item.brand.name')
                                offer_price = pydash.get(data, '.item.offers.price')
                                mrp_price = pydash.get(data, '.item.offers.priceSpecification.price')
                                # print(name)
                                # print(image)
                                # print(url)
                                # print(brand)
                                # print(offer_price)
                                # print(mrp_price)
                                #
                                data_dict ={
                                    'name': name,
                                    'image': image,
                                    'url': url,
                                    'brand': brand,
                                    'offer_price': offer_price,
                                    'mrp_price': mrp_price,
                                }

                                print("Data Inserted",data_dict)

                                collection.insert_one(data_dict)

if __name__ == '__main__':
    etsy_cloth()


