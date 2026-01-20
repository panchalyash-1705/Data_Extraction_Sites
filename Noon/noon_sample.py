import pymongo
import requests
import json
from pymongo import MongoClient,errors

client = MongoClient('mongodb://localhost:27017/')
db = client['noon_db']
collection = db['Noon_pl_url']
collection.create_index("url", unique=True)


cookies = {
    'bm_mi': 'AF57F55C335892CF194D8997E7734CB2~YAAQNhzFFyUllKqaAQAAR8HryR2ilaDxYb9d+ma27dyQ5E4olHQaiz1ofC6MGqLMuFBlEOGloT8lgP9b3/e4ZWxniqmWVggI1PvzqWNiIHckSKXvXsH6oEZISb3kWdmJEpvpgpMq8Hzbpj80ViLNFCvAWJ7LD6sHdlKsgbu8eeZyOypFU1aLM6kybBMR+ZfxgWhVbiMdWsiTr8vF9sfkrZ1dhz5kdE2ojhM9ItjX2p9f9UPxn6VeKlHy5D0hGatNOFvAJFuQfwo1r7ogiKzWq2H4qhyjL3ZrCvoDjHGTEjUaWa/eszyaTlTeNdPWtQrp7E1x~1',
    'ak_bmsc': 'C2B7AE942638C6EB4E6776B30CC97DAB~000000000000000000000000000000~YAAQNhzFF2gslKqaAQAA10PsyR16pjR4VWX8tdehr94SH9X/l1zCJLrH6x6h1VEdBxOfYDkxcR8PouZ3VlW1GmZZ4ha4NOU2WYEWu/ykqCm8XjGQV4LkSqmpbjc9O5eUzrU6uD6wCkFMx8AsXaI4Bx6o5ba6xGvlCINohEjp19zDLck1KqZkzcZWl6uHCGXTogpnrSemdFIzTfmhpZRIoidIoo2QmkCsgxvxTX7sZR4RPPl/eBBuLK8a+Ztv4PXL16x8Gb0WFyUqzcqlMJbWWA+ER0hepAJDpK7f5M7Elum3scUXnLSWJGvbs6tEyf6WDzZGjhUZ0+EckX5nzssttVWny3itbq0EcTxnu37kz4D+oZkLVt0yg3Vq1+hssVmrhJIK5jANvam18Xugcul+dN2dA42vEs6oSsCHZD1iV4KwHAnJb5fKAjJxssTujqwXboYbLsUl4sIFe1BN03fI2DqFvQPcmsUXA7gIRCalEvFnUhBcXBg=',
    'visitor_id': 'b30b2c45-b4f0-4c4a-a70f-943f4cf059fe',
    'nloc': 'en-ae',
    'visitorId': '8e0845c4-b515-43bc-8842-aadfe776cc62',
    '_gcl_au': '1.1.1283035557.1764324312',
    'x-available-ae': 'ecom',
    'nguestv2': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJraWQiOiIxZTM5ZDI2MTE0MjY0MjljYTJmYmUxOWJlYzcyM2RiOCIsImlhdCI6MTc2NDMyNDMxNiwiZXhwIjoxNzY0MzI0NjE2fQ.khKwCoA8GhtG4U_087KIkXDu-jgo0BggiIUFK2CVXnk',
    '_scid': 'R8DX2nOeUN9kYduVjMWM1iPVk1xJuC6B',
    '_ScCbts': '%5B%5D',
    '_fbp': 'fb.1.1764324314929.81747319343628492',
    '_sctr': '1%7C1764268200000',
    '_ym_uid': '1764324317944844709',
    '_ym_d': '1764324317',
    'noonengr-_zldp': 'dbw5UOFoeCxXWapjVqbz6iyro3OV2z2Z8RiHpiq1ds7r81peXMu3tRWC9%252B8%252FYD%252FjmKwM1K1ctjo%253D',
    'ZLD887450000000002180avuid': 'edf79720-944d-4c09-b65c-633ede058d3f',
    'ZLDsiq663f5c2580454f7ed6b7bbe12e575c5570eb9b21832ce32b902ca6cbca6ffc2bavuid': 'edf79720-944d-4c09-b65c-633ede058d3f',
    '_pin_unauth': 'dWlkPVlUa3pObU0zT1dVdFkyRTJNaTAwWVRZekxXSm1ZVGN0TnpNMU9HTTFaamhsWldOaQ',
    '__rtbh.lid': '%7B%22eventType%22%3A%22lid%22%2C%22id%22%3A%22sonM3gEd4mj4wyvcdqUG%22%2C%22expiryDate%22%3A%222026-11-28T10%3A06%3A42.242Z%22%7D',
    '_scid_r': 'UEDX2nOeUN9kYduVjMWM1iPVk1xJuC6BR72ZFQ',
    'x-whoami-data': 'eyJpc0Nvb2tpZURhdGEiOnRydWUsImhlYWRlcnMiOnsieC1sYXQiOiIyNTE5OTg0OTUiLCJ4LWxuZyI6IjU1MjcxNTk4NSIsIngtYWItdGVzdCI6WzE4MTEsMjAyMSwyMDMwLDE4MDEsMjE0MCwyMzcxLDIzODEsMjQwMSwyNDEwLDE3MDEsMjEwMSwyNDkxLDI1NTEsMTk1MCwyMjcxLDEyNTAsMTY1MSwyMjEyLDExNjIsMTMwMSwxNDUxLDE3NTAsMTg0MSwxOTgwLDEyMTEsMTg4MSwyMTIxLDIyMDEsMjIzMSwyMjYxLDE5NDIsMjE2MCwyMzA0LDE4OTEsMjAxMSwyMTcxLDI1NDIsMTYyMSwxNzcxLDI1MDEsMTkxNCwyMjIxLDIzMTIsMTMzMSwyMDAxLDIzNTAsMjQ2MiwyMTgwLDI0MjMsMTQ3MSwyMDQxLDE5NjFdLCJ4LWJvcmRlci1lbmFibGVkIjp0cnVlLCJ4LWVjb20tem9uZWNvZGUiOiJBRV9EWEItUzE0IiwieC1tcC1jb3VudHJ5IjoiYWUiLCJ4LXJvY2tldC1lbmFibGVkIjp0cnVlLCJ4LXJvY2tldC16b25lY29kZSI6IlcwMDA2ODc2NUEifSwiY3VzdG9tZXIiOnt9LCJzZWxlY3RlZFBpbiI6eyJsYXQiOjI1MTk5ODQ5NSwibG5nIjo1NTI3MTU5ODUsImFyZWEiOiJEdWJhaSJ9LCJkeW5hbWljVGFiIjp7InRpdGxlIjoiRGVhbHMiLCJsaW5rVXJsIjoiL3llbGxvdy1mcmlkYXktc2FsZS1vZmZlcnMiLCJpY29uIjoiZGVhbHMtYmFnIiwiaWNvblVybFNlbGVjdGVkIjoiaHR0cHM6Ly9mLm5vb25jZG4uY29tL21wY21zL0VOMDAwMS9hc3NldHMvZTMwODMyM2UtZWJhOS00NzI2LWE0MTMtYjJhM2FmYzM1ODZmLnBuZyIsImljb25VcmxVbnNlbGVjdGVkIjoiaHR0cHM6Ly9mLm5vb25jZG4uY29tL21wY21zL0VOMDAwMS9hc3NldHMvZTMwODMyM2UtZWJhOS00NzI2LWE0MTMtYjJhM2FmYzM1ODZmLnBuZyIsImljb25DYWNoZVR0bEhycyI6MjQsInNob3dJY29uT25seSI6dHJ1ZX19',
    '_uetsid': 'bc825930cc4111f0bffe479f28188c27',
    '_uetvid': 'bc8280d0cc4111f08759f70b514da354',
    '_etc': 'vHiCg6wbMiSQt0zJ',
    '_clck': '1ipfzgi%5E2%5Eg1e%5E0%5E2158',
    '__rtbh.uid': '%7B%22eventType%22%3A%22uid%22%2C%22id%22%3Anull%2C%22expiryDate%22%3A%222026-11-28T10%3A07%3A21.572Z%22%7D',
    '_clsk': '6qsspy%5E1764324442293%5E2%5E0%5Ek.clarity.ms%2Fcollect',
    'bm_sv': '23D2A696FC9C7697AB45D3BEA4330174~YAAQNRzFF+tUXLeaAQAA6//uyR3vz4OrU6s6i1WwekgMKGVfPg5lbMBUR4cdi/MQkkf0OxumO8UXJ8STRu4zy1Ilyr2xwZZ6mdZQC+65iCDHbOAltbnJvD0IVbvM6RJl3iaqBemWI2BtpDj9K9CynAUv7xz85GEg47tIaZW8FdOK24wH1whqgspPrwTVtfAcbyW1ZG9aBgc4Ja/IuQUDFHvKa3GZTJpi7vhkkqnPVFiDNvY1Trv9usK3Z3KCTpU=~1',
    'RT': '"z=1&dm=noon.com&si=fyyaz21zops&ss=miip4r95&sl=2&tt=25d0&rl=1&ld=2rm8&nu=7cd0324ae46d42e03a079db8677b652e&cl=3vk7"',
}

headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'en-US,en;q=0.9,hi;q=0.8',
    'baggage': 'sentry-environment=cloudrun,sentry-release=com%404.1.48,sentry-public_key=7b7a99a633ce48be2de6269da900186c,sentry-trace_id=ea2903c80e6f44d98aa77709b37f24fd,sentry-replay_id=8a27d3eacb1148d4bc9b95552c80d60c,sentry-sample_rate=0.4,sentry-sampled=false',
    'cache-control': 'no-cache, max-age=0, must-revalidate, no-store',
    'priority': 'u=1, i',
    'referer': 'https://www.noon.com/uae-en/electronics-and-mobiles/mobiles-and-accessories/mobiles-20905/',
    'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'sentry-trace': 'ea2903c80e6f44d98aa77709b37f24fd-8150f5ca66905834-0',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
    'x-ab-test': '1250,2160,2171,2401,1881,2030,2041,2140,2201,2212,1451,1801,2261,2304,2350,2371,2410,1211,1891,2001,2491,1811,1961,2462,2501,1750,2231,2542,1841,1701,2312,2551,1331,1771,1980,2121,2271,2381,1621,2021,2423,1301,1950,2011,1942,1914,2180,1162,1471,1651,2101,2221',
    'x-border-enabled': 'true',
    'x-cms': 'v2',
    'x-content': 'desktop',
    'x-ecom-zonecode': 'AE_DXB-S14',
    'x-lat': '251998495',
    'x-lng': '552715985',
    'x-locale': 'en-ae',
    'x-mp-country': 'ae',
    'x-platform': 'web',
    'x-rocket-enabled': 'true',
    'x-rocket-zonecode': 'W00068765A',
    'x-visitor-id': 'b30b2c45-b4f0-4c4a-a70f-943f4cf059fe',
    # 'cookie': 'bm_mi=AF57F55C335892CF194D8997E7734CB2~YAAQNhzFFyUllKqaAQAAR8HryR2ilaDxYb9d+ma27dyQ5E4olHQaiz1ofC6MGqLMuFBlEOGloT8lgP9b3/e4ZWxniqmWVggI1PvzqWNiIHckSKXvXsH6oEZISb3kWdmJEpvpgpMq8Hzbpj80ViLNFCvAWJ7LD6sHdlKsgbu8eeZyOypFU1aLM6kybBMR+ZfxgWhVbiMdWsiTr8vF9sfkrZ1dhz5kdE2ojhM9ItjX2p9f9UPxn6VeKlHy5D0hGatNOFvAJFuQfwo1r7ogiKzWq2H4qhyjL3ZrCvoDjHGTEjUaWa/eszyaTlTeNdPWtQrp7E1x~1; ak_bmsc=C2B7AE942638C6EB4E6776B30CC97DAB~000000000000000000000000000000~YAAQNhzFF2gslKqaAQAA10PsyR16pjR4VWX8tdehr94SH9X/l1zCJLrH6x6h1VEdBxOfYDkxcR8PouZ3VlW1GmZZ4ha4NOU2WYEWu/ykqCm8XjGQV4LkSqmpbjc9O5eUzrU6uD6wCkFMx8AsXaI4Bx6o5ba6xGvlCINohEjp19zDLck1KqZkzcZWl6uHCGXTogpnrSemdFIzTfmhpZRIoidIoo2QmkCsgxvxTX7sZR4RPPl/eBBuLK8a+Ztv4PXL16x8Gb0WFyUqzcqlMJbWWA+ER0hepAJDpK7f5M7Elum3scUXnLSWJGvbs6tEyf6WDzZGjhUZ0+EckX5nzssttVWny3itbq0EcTxnu37kz4D+oZkLVt0yg3Vq1+hssVmrhJIK5jANvam18Xugcul+dN2dA42vEs6oSsCHZD1iV4KwHAnJb5fKAjJxssTujqwXboYbLsUl4sIFe1BN03fI2DqFvQPcmsUXA7gIRCalEvFnUhBcXBg=; visitor_id=b30b2c45-b4f0-4c4a-a70f-943f4cf059fe; nloc=en-ae; visitorId=8e0845c4-b515-43bc-8842-aadfe776cc62; _gcl_au=1.1.1283035557.1764324312; x-available-ae=ecom; nguestv2=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJraWQiOiIxZTM5ZDI2MTE0MjY0MjljYTJmYmUxOWJlYzcyM2RiOCIsImlhdCI6MTc2NDMyNDMxNiwiZXhwIjoxNzY0MzI0NjE2fQ.khKwCoA8GhtG4U_087KIkXDu-jgo0BggiIUFK2CVXnk; _scid=R8DX2nOeUN9kYduVjMWM1iPVk1xJuC6B; _ScCbts=%5B%5D; _fbp=fb.1.1764324314929.81747319343628492; _sctr=1%7C1764268200000; _ym_uid=1764324317944844709; _ym_d=1764324317; noonengr-_zldp=dbw5UOFoeCxXWapjVqbz6iyro3OV2z2Z8RiHpiq1ds7r81peXMu3tRWC9%252B8%252FYD%252FjmKwM1K1ctjo%253D; ZLD887450000000002180avuid=edf79720-944d-4c09-b65c-633ede058d3f; ZLDsiq663f5c2580454f7ed6b7bbe12e575c5570eb9b21832ce32b902ca6cbca6ffc2bavuid=edf79720-944d-4c09-b65c-633ede058d3f; _pin_unauth=dWlkPVlUa3pObU0zT1dVdFkyRTJNaTAwWVRZekxXSm1ZVGN0TnpNMU9HTTFaamhsWldOaQ; __rtbh.lid=%7B%22eventType%22%3A%22lid%22%2C%22id%22%3A%22sonM3gEd4mj4wyvcdqUG%22%2C%22expiryDate%22%3A%222026-11-28T10%3A06%3A42.242Z%22%7D; _scid_r=UEDX2nOeUN9kYduVjMWM1iPVk1xJuC6BR72ZFQ; x-whoami-data=eyJpc0Nvb2tpZURhdGEiOnRydWUsImhlYWRlcnMiOnsieC1sYXQiOiIyNTE5OTg0OTUiLCJ4LWxuZyI6IjU1MjcxNTk4NSIsIngtYWItdGVzdCI6WzE4MTEsMjAyMSwyMDMwLDE4MDEsMjE0MCwyMzcxLDIzODEsMjQwMSwyNDEwLDE3MDEsMjEwMSwyNDkxLDI1NTEsMTk1MCwyMjcxLDEyNTAsMTY1MSwyMjEyLDExNjIsMTMwMSwxNDUxLDE3NTAsMTg0MSwxOTgwLDEyMTEsMTg4MSwyMTIxLDIyMDEsMjIzMSwyMjYxLDE5NDIsMjE2MCwyMzA0LDE4OTEsMjAxMSwyMTcxLDI1NDIsMTYyMSwxNzcxLDI1MDEsMTkxNCwyMjIxLDIzMTIsMTMzMSwyMDAxLDIzNTAsMjQ2MiwyMTgwLDI0MjMsMTQ3MSwyMDQxLDE5NjFdLCJ4LWJvcmRlci1lbmFibGVkIjp0cnVlLCJ4LWVjb20tem9uZWNvZGUiOiJBRV9EWEItUzE0IiwieC1tcC1jb3VudHJ5IjoiYWUiLCJ4LXJvY2tldC1lbmFibGVkIjp0cnVlLCJ4LXJvY2tldC16b25lY29kZSI6IlcwMDA2ODc2NUEifSwiY3VzdG9tZXIiOnt9LCJzZWxlY3RlZFBpbiI6eyJsYXQiOjI1MTk5ODQ5NSwibG5nIjo1NTI3MTU5ODUsImFyZWEiOiJEdWJhaSJ9LCJkeW5hbWljVGFiIjp7InRpdGxlIjoiRGVhbHMiLCJsaW5rVXJsIjoiL3llbGxvdy1mcmlkYXktc2FsZS1vZmZlcnMiLCJpY29uIjoiZGVhbHMtYmFnIiwiaWNvblVybFNlbGVjdGVkIjoiaHR0cHM6Ly9mLm5vb25jZG4uY29tL21wY21zL0VOMDAwMS9hc3NldHMvZTMwODMyM2UtZWJhOS00NzI2LWE0MTMtYjJhM2FmYzM1ODZmLnBuZyIsImljb25VcmxVbnNlbGVjdGVkIjoiaHR0cHM6Ly9mLm5vb25jZG4uY29tL21wY21zL0VOMDAwMS9hc3NldHMvZTMwODMyM2UtZWJhOS00NzI2LWE0MTMtYjJhM2FmYzM1ODZmLnBuZyIsImljb25DYWNoZVR0bEhycyI6MjQsInNob3dJY29uT25seSI6dHJ1ZX19; _uetsid=bc825930cc4111f0bffe479f28188c27; _uetvid=bc8280d0cc4111f08759f70b514da354; _etc=vHiCg6wbMiSQt0zJ; _clck=1ipfzgi%5E2%5Eg1e%5E0%5E2158; __rtbh.uid=%7B%22eventType%22%3A%22uid%22%2C%22id%22%3Anull%2C%22expiryDate%22%3A%222026-11-28T10%3A07%3A21.572Z%22%7D; _clsk=6qsspy%5E1764324442293%5E2%5E0%5Ek.clarity.ms%2Fcollect; bm_sv=23D2A696FC9C7697AB45D3BEA4330174~YAAQNRzFF+tUXLeaAQAA6//uyR3vz4OrU6s6i1WwekgMKGVfPg5lbMBUR4cdi/MQkkf0OxumO8UXJ8STRu4zy1Ilyr2xwZZ6mdZQC+65iCDHbOAltbnJvD0IVbvM6RJl3iaqBemWI2BtpDj9K9CynAUv7xz85GEg47tIaZW8FdOK24wH1whqgspPrwTVtfAcbyW1ZG9aBgc4Ja/IuQUDFHvKa3GZTJpi7vhkkqnPVFiDNvY1Trv9usK3Z3KCTpU=~1; RT="z=1&dm=noon.com&si=fyyaz21zops&ss=miip4r95&sl=2&tt=25d0&rl=1&ld=2rm8&nu=7cd0324ae46d42e03a079db8677b652e&cl=3vk7"',
}
for page_no in range(1,31):
    print(f"\n{'=' * 60}")
    print(f"FETCHING PAGE {page_no}")
    print(f"{'=' * 60}")

    params = {
        'page': str(page_no),
    }

    response = requests.get(
        'https://www.noon.com/_vs/nc/mp-customer-catalog-api/api/v3/u/electronics-and-mobiles/mobiles-and-accessories/mobiles-20905/',
        params=params,
        cookies=cookies,
        headers=headers,
    )
    base_url ="https://www.noon.com/uae-en/"
    json_response = response.json()

    with open('noon_response.json', 'w', encoding='utf-8') as f:
        json.dump(json_response, f, indent=2, ensure_ascii=False)


    product_detail= json_response.get('hits',[])

    for product in product_detail:
        product_url =product.get('url')
        product_sku= product.get('sku')
        product_offer_code = product.get('offer_code')
        completeurl = base_url + product_url + "/" + product_sku + "/p/?o=" + product_offer_code
        print(completeurl)

        url_collection={
            'url': completeurl,

        }

        try:
            collection.insert_one(url_collection)
            print(f"INSERTED: {completeurl}")
        except pymongo.errors.DuplicateKeyError:
            print(f"SKIPPED (Duplicate): {completeurl}")


