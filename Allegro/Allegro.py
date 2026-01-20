from curl_cffi import requests
from pymongo import MongoClient
from parsel import Selector
import json
import pydash

client = MongoClient("mongodb://localhost:27017/")
db = client["Allegro"]
collection = db["Allegro_Sample"]

cookies = {
    '_cmuid': '905fc4e3-a150-4d98-ba2e-89a858165a03',
    'wdctx': 'v5.WDaJ_FGXqaiZqw8hOxBjNc55N6Gi30Nhxbo41BbNmUT6d86crJjY_B76v6QwblF3yPXBBX7dbEcub8RHPlJiwGcW5AmS7tbaMExNsnJsYSTiuDjAhzWwQrpVwzYwHdMTl6JJsF4JqPtf1UtCPdPhfUoLJhzNrNZCJDQjmWZTSDOabTtYSWPxDLJAFPeRusqxLlNi93dsRAmIIp0P2xsO00sBD6Fg-whghpta55fk-HE.v9dat6fYRfaMbX4JQGCiOw.AXOmk5lbVag',
    'gdpr_permission_given': '1',
    '_gcl_au': '1.1.1699598236.1767851973',
    '_clck': 'yllc0u%5E2%5Eg2j%5E0%5E2199',
    '__gfp_64b': 'vsEgB1FKNzBna5OizkecPtg3hG98roiDjrNF47QsGor.V7|1767851978|2|||8:1:32',
    'OptOutOnRequest': 'groups=googleAnalytics:1,googleAdvertisingProducts:1,tikTok:1,allegroAdsNetwork:1,facebook:1,rtbHouse:1,rasp:1',
    '_fbp': 'fb.1.1767852010538.1612282827',
    '_meta_facebookTag_sync': '1767852010538',
    '_meta_googleGtag_session_id': '1767852010',
    '_meta_googleGtag_ga_session_count': '1',
    '_ttp': 'hAvohCtgY1V_UvO7_nMHqCovARe',
    '_meta_ringierAxelSpringerPoland_adp_session_failure': 'timeout',
    '_meta_cross_domain_id': 'cc879f13-47ba-4e0a-bbef-e481dce5a2bd',
    '_meta_cross_domain_recheck': '1767852011563',
    '_meta_rtbHouse_fired': '2026-01-08T06:00:12.908Z',
    '_meta_rtbHouse_settings': '0068112d251e1e69e6b4a574d8e435d8a1978e67',
    '__gads': 'ID=53da042e6a10f55a:T=1767852807:RT=1767852807:S=ALNI_MaswqxTud-YAvDcyzrwHViUuzq-wA',
    '__gpi': 'UID=000011df23ec3b63:T=1767852807:RT=1767852807:S=ALNI_Mb6xdkPT327WJJquB5YDhCMP68Zyw',
    '__eoi': 'ID=10bda3c56a345294:T=1767852807:RT=1767852807:S=AA-AfjYeqhqVTgL_gyl1qPwG6eOz',
    '_meta_googleGtag_ga': 'GA1.2.1874192708.1767852010',
    '_meta_googleGtag_ga_library_loaded': '1767852978761',
    'datadome': '8pDL8yLAP5ZOJ9OeuSRLgb4XfgnXPf8MwB2aCjzONUB7HVSkTLDNZpKJbrOvRq0nZfhgNKyqVKL1zxkPscoh8vCeB5WzpOCRa7JwjaVO7x6WR2ElfbHSgfSlwFXSMkzg',
    '_uetsid': '37842340ec5711f0b64581322524862f',
    '_uetvid': '378446b0ec5711f0b16c935b1b41d16e',
    '_clsk': '1iz9jka%5E1767852982593%5E9%5E0%5Ei.clarity.ms%2Fcollect',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9,hi;q=0.8',
    'dpr': '1.25',
    'priority': 'u=0, i',
    'referer': 'https://allegro.pl/dzial/elektronika',
    'sec-ch-device-memory': '8',
    'sec-ch-prefers-color-scheme': 'light',
    'sec-ch-prefers-reduced-motion': 'reduce',
    'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    'sec-ch-ua-arch': '"x86"',
    'sec-ch-ua-full-version-list': '"Google Chrome";v="143.0.7499.170", "Chromium";v="143.0.7499.170", "Not A(Brand";v="24.0.0.0"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-model': '""',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-viewport-height': '372',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    'viewport-width': '1536',
    # 'cookie': '_cmuid=905fc4e3-a150-4d98-ba2e-89a858165a03; wdctx=v5.WDaJ_FGXqaiZqw8hOxBjNc55N6Gi30Nhxbo41BbNmUT6d86crJjY_B76v6QwblF3yPXBBX7dbEcub8RHPlJiwGcW5AmS7tbaMExNsnJsYSTiuDjAhzWwQrpVwzYwHdMTl6JJsF4JqPtf1UtCPdPhfUoLJhzNrNZCJDQjmWZTSDOabTtYSWPxDLJAFPeRusqxLlNi93dsRAmIIp0P2xsO00sBD6Fg-whghpta55fk-HE.v9dat6fYRfaMbX4JQGCiOw.AXOmk5lbVag; gdpr_permission_given=1; _gcl_au=1.1.1699598236.1767851973; _clck=yllc0u%5E2%5Eg2j%5E0%5E2199; __gfp_64b=vsEgB1FKNzBna5OizkecPtg3hG98roiDjrNF47QsGor.V7|1767851978|2|||8:1:32; OptOutOnRequest=groups=googleAnalytics:1,googleAdvertisingProducts:1,tikTok:1,allegroAdsNetwork:1,facebook:1,rtbHouse:1,rasp:1; _fbp=fb.1.1767852010538.1612282827; _meta_facebookTag_sync=1767852010538; _meta_googleGtag_session_id=1767852010; _meta_googleGtag_ga_session_count=1; _ttp=hAvohCtgY1V_UvO7_nMHqCovARe; _meta_ringierAxelSpringerPoland_adp_session_failure=timeout; _meta_cross_domain_id=cc879f13-47ba-4e0a-bbef-e481dce5a2bd; _meta_cross_domain_recheck=1767852011563; _meta_rtbHouse_fired=2026-01-08T06:00:12.908Z; _meta_rtbHouse_settings=0068112d251e1e69e6b4a574d8e435d8a1978e67; __gads=ID=53da042e6a10f55a:T=1767852807:RT=1767852807:S=ALNI_MaswqxTud-YAvDcyzrwHViUuzq-wA; __gpi=UID=000011df23ec3b63:T=1767852807:RT=1767852807:S=ALNI_Mb6xdkPT327WJJquB5YDhCMP68Zyw; __eoi=ID=10bda3c56a345294:T=1767852807:RT=1767852807:S=AA-AfjYeqhqVTgL_gyl1qPwG6eOz; _meta_googleGtag_ga=GA1.2.1874192708.1767852010; _meta_googleGtag_ga_library_loaded=1767852978761; datadome=8pDL8yLAP5ZOJ9OeuSRLgb4XfgnXPf8MwB2aCjzONUB7HVSkTLDNZpKJbrOvRq0nZfhgNKyqVKL1zxkPscoh8vCeB5WzpOCRa7JwjaVO7x6WR2ElfbHSgfSlwFXSMkzg; _uetsid=37842340ec5711f0b64581322524862f; _uetvid=378446b0ec5711f0b16c935b1b41d16e; _clsk=1iz9jka%5E1767852982593%5E9%5E0%5Ei.clarity.ms%2Fcollect',
}



def Allegro():
    for page_num in range(1, 9):
        print(f"scraping page {page_num}")
        params = {
                'p': str(page_num),
            }
        response = requests.get('https://allegro.pl/kategoria/telefony-i-akcesoria', params=params, cookies=cookies, headers=headers,impersonate="chrome101")
        print(response.status_code)
        selector = Selector(text=response.text)

        json_sturcture = selector.xpath('//script[@data-serialize-box-id="ocbRWQ3PTKaIFLZz-B_RGQ=="]/text()').get()
        json_data = json.loads(json_sturcture)


        with open(f'Allegro_json_page{page_num}.json', 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False)

        data_list  = pydash.get(json_data, '__listing_StoreState.items.elements')
        print(f"found {len(data_list)} items")
        for data in data_list:
            name = pydash.get(data, 'alt')
            price_amount = pydash.get(data, 'price.mainPrice.amount')
            if price_amount == None:
                print("N/A")
                continue
            currency = pydash.get(data, 'price.mainPrice.currency')
            final_price = price_amount + currency
            recently_people_bought = pydash.get(data, 'productPopularity.label')
            seller_id = pydash.get(data, 'seller.id')
            product_url = pydash.get(data, 'url')

            product_data ={
                'name': name,
                'price': final_price,
                'recently_people': recently_people_bought,
                'seller_id': seller_id,
                'product_url': product_url,
            }
            collection.insert_one(product_data)
            print(f"inserted {name}")
            print(f"inserted {final_price}")
            print(f"inserted {recently_people_bought}")
            print(f"inserted {seller_id}")
            print(f"inserted {product_url}")


if __name__ == '__main__':
        Allegro()


