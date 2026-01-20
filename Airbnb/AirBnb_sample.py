import requests
from pymongo import MongoClient
import json
from parsel import Selector
import time


client = MongoClient("mongodb://localhost:27017/")
db = client["Airbnb_Data"]
collection = db["Airbnb_Sample"]

cookies = {
        '_user_attributes': '%7B%22curr%22%3A%22INR%22%7D',
        'bev': '1764225260_EAYjEwN2UwMzkyYj',
        'everest_cookie': '1764225260.EANTdhNjg2ZTlhYmQ4Mz.MEcaAbIm_THoHzbPpKJOT9n_784GV1QARrQRYbdsQWo',
        'cdn_exp_fff04c39fb7a140b7': 'treatment',
        '_cci': 'cban%3Aac-9a670719-9016-42ee-9fa0-f50ba03ef1c1',
        '_ccv': 'cban%3A0_183215%3D1%2C0_200000%3D1%2C0_183345%3D1%2C0_183243%3D1%2C0_183216%3D1%2C0_179751%3D1%2C0_200003%3D1%2C0_200005%3D1%2C0_179754%3D1%2C0_179750%3D1%2C0_179737%3D1%2C0_179744%3D1%2C0_179739%3D1%2C0_179743%3D1%2C0_179749%3D1%2C0_200012%3D1%2C0_200011%3D1%2C0_183217%3D1%2C0_183219%3D1%2C0_183096%3D1%2C0_179747%3D1%2C0_179740%3D1%2C0_179752%3D1%2C0_183241%3D1%2C0_200007%3D1%2C0_183346%3D1%2C0_183095%3D1%2C0_210000%3D1%2C0_210001%3D1%2C0_210002%3D1%2C0_210003%3D1%2C0_210004%3D1%2C0_210010%3D1%2C0_210012%3D1%2C0_210008%3D1%2C0_210016%3D1%2C0_210017%3D1%2C0_210018%3D1%2C0_210020%3D1%2C0_210021%3D1%2C0_210022%3D1',
        '_gcl_au': '1.1.1885858697.1764225283',
        'cfrmfctr': 'DESKTOP',
        'cbkp': '4',
        '_ga': 'GA1.1.765917026.1764225290',
        'FPID': 'FPID2.3.m9O6WcqtcA8SsUXm4%2F8xHtDUFcp6xfMzoWDpJZygTdU%3D.1764225290',
        'FPAU': '1.1.1885858697.1764225283',
        'FPLC': 'W4O%2BrCPCBbfdbEkwSfZzpBFW4cIyODB%2F4kmrtyryRUZF830s01RuwckYwaIb7YAYI7ar7fa6c3J95KYaiNI67960kZN%2BRCrTzvkRgIDiQLn4V0tyPH3GCAfnIFaxcg%3D%3D',
        '_scid': '44f92b3d-9fab-45b6-0eda-3b57884928a5',
        '_uetmsclkid': 'CjwKCAiA55rJBhByEiwAFkY1QIE9vZ1AHSj3iLe5Kp0ukGw6RyUrTNVL9aV1IEySyoqhtV99t-u4WBoCHIcQAvD_BwE',
        'tzo': '330',
        'previousTab': '%7B%22id%22%3A%22745e9ebd-f2f7-46bb-8122-6ab377134757%22%7D',
        'isLowEndDevice': '1',
        '_gcl_gs': '2.1.k1$i1764228028$u168229809',
        'FPGCLGS': '2.1.k1$i1764228031$u168229809',
        'datadome': 'kZqheu~M5P~i6e2GATfVWn_uE7ccu0JiR3QFyPyfsYfD3DNrT03GgYqUS6HF0fsyG7hn8zPuaT3LIwJrakhwR59KDELtgVH4KSLEUV3QLwuBF~7MJlEIV47ne5iP0gXCXvKBHUO110EkmWmv~ql1GG',
        '_gcl_aw': 'GCL.1764228246.CjwKCAiA55rJBhByEiwAFkY1QIE9vZ1AHSj3iLe5Kp0ukGw6RyUrTNVL9aV1IEySyoqhtV99t-u4WBoCHIcQAvD_BwE',
        'FPGCLAW': '2.1.kCjwKCAiA55rJBhByEiwAFkY1QIE9vZ1AHSj3iLe5Kp0ukGw6RyUrTNVL9aV1IEySyoqhtV99t-u4WBoCHIcQAvD_BwE$i1764228249',
        'frmfctr': 'compact',
        'ak_bmsc': 'A188B88A3306B50F8E52CDF0FF47B9D3~000000000000000000000000000000~YAAQNXLBF8HwcKyaAQAANTh2xB36kJeu0jZvNF90U8lac/Hu8FGsrrC7y3nD92MriNATbMk20XLK5+1PTOASorRBj1N6q3waZtZqAPlAaQEb/RnZsoYOkwMKk/uWTX7qC8cOQIEY6z4RcMwMIp8tPqmjVhFGJYxlRjN1o726dh2wlls9igQwx+DmkzD3aY2ZXuMKeWnkt/ud7Zx1zClJJGnA1jZrpjvz1WAF+TrBGum95+e6N2/iTNuISSF9WGbHHUgmlE+B0GAA6rUKuU0gI/98KbT8KQOjlofnrHqZsWhzor8BL1vRAiWN3rvX3tg7u/O35gFnUegDYbCfHKN2duOoQvhc4tyEDIG8o1sKcb7q3WNTq0tPHArh/q4QAtG8bdn4vjo=',
        'jitney_client_session_id': '1aa01d68-6c20-479b-baf5-b4bc23ab7680',
        'jitney_client_session_created_at': '1764233136.17',
        'FPGSID': '1.1764233145.1764233309.G-2P6Q8PGG16.JEooYViXmkWlhXeyRInLUA',
        'jitney_client_session_updated_at': '1764233314.251',
        '_ga_2P6Q8PGG16': 'GS2.1.s1764233142$o3$g1$t1764233317$j41$l0$h225965713',
        'bm_sv': '49FD54026F92218C528CC986EB2CD378~YAAQNXLBF78UcqyaAQAAFh+AxB1eWnaHm8WtTfcShkrE5MHO7HimQZR9wWvQNDAfE5YpcIeYUn34xRKVlm96dVPiB001AxnQJHGY7Jv/i3m59XPutVTEO1vopzQVgNr0rGznQfG5ssXb0RS0Poxk+yXaX8J3f1wgUsu7ZlA77YFBGkPF9In6O/o5/lvTtsNsoV5e4KPCLxsMBK+RE7nAMK6Uv4XiePELLWnHqFKrHEyk1D0fddNCRBFM672AKr40PkHQ~1',
    }

headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'en-US,en;q=0.9,hi;q=0.8',
        'cache-control': 'max-age=0',
        'ect': '3g',
        'priority': 'u=0, i',
        'referer': 'https://www.airbnb.co.in/s/South-Goa/homes?place_id=ChIJixLkOu6zvzsRgGFikAr04_w&refinement_paths%5B%5D=%2Fhomes&flexible_trip_lengths%5B%5D=weekend_trip&date_picker_type=flexible_dates&search_type=user_map_move&query=South%20Goa&monthly_start_date=2025-12-01&monthly_length=3&monthly_end_date=2026-03-01&search_mode=regular_search&price_filter_input_type=2&price_filter_num_nights=2&channel=EXPLORE&ne_lat=16.343250788391998&ne_lng=75.53043438047473&sw_lat=13.632483952072578&sw_lng=73.1254854470659&zoom=8.574816986591372&zoom_level=8.574816986591372&search_by_map=true',
        'sec-ch-device-memory': '8',
        'sec-ch-dpr': '1',
        'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-ch-ua-platform-version': '"15.0.0"',
        'sec-ch-viewport-width': '1920',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
        # 'cookie': '_user_attributes=%7B%22curr%22%3A%22INR%22%7D; bev=1764225260_EAYjEwN2UwMzkyYj; everest_cookie=1764225260.EANTdhNjg2ZTlhYmQ4Mz.MEcaAbIm_THoHzbPpKJOT9n_784GV1QARrQRYbdsQWo; cdn_exp_fff04c39fb7a140b7=treatment; _cci=cban%3Aac-9a670719-9016-42ee-9fa0-f50ba03ef1c1; _ccv=cban%3A0_183215%3D1%2C0_200000%3D1%2C0_183345%3D1%2C0_183243%3D1%2C0_183216%3D1%2C0_179751%3D1%2C0_200003%3D1%2C0_200005%3D1%2C0_179754%3D1%2C0_179750%3D1%2C0_179737%3D1%2C0_179744%3D1%2C0_179739%3D1%2C0_179743%3D1%2C0_179749%3D1%2C0_200012%3D1%2C0_200011%3D1%2C0_183217%3D1%2C0_183219%3D1%2C0_183096%3D1%2C0_179747%3D1%2C0_179740%3D1%2C0_179752%3D1%2C0_183241%3D1%2C0_200007%3D1%2C0_183346%3D1%2C0_183095%3D1%2C0_210000%3D1%2C0_210001%3D1%2C0_210002%3D1%2C0_210003%3D1%2C0_210004%3D1%2C0_210010%3D1%2C0_210012%3D1%2C0_210008%3D1%2C0_210016%3D1%2C0_210017%3D1%2C0_210018%3D1%2C0_210020%3D1%2C0_210021%3D1%2C0_210022%3D1; _gcl_au=1.1.1885858697.1764225283; cfrmfctr=DESKTOP; cbkp=4; _ga=GA1.1.765917026.1764225290; FPID=FPID2.3.m9O6WcqtcA8SsUXm4%2F8xHtDUFcp6xfMzoWDpJZygTdU%3D.1764225290; FPAU=1.1.1885858697.1764225283; FPLC=W4O%2BrCPCBbfdbEkwSfZzpBFW4cIyODB%2F4kmrtyryRUZF830s01RuwckYwaIb7YAYI7ar7fa6c3J95KYaiNI67960kZN%2BRCrTzvkRgIDiQLn4V0tyPH3GCAfnIFaxcg%3D%3D; _scid=44f92b3d-9fab-45b6-0eda-3b57884928a5; _uetmsclkid=CjwKCAiA55rJBhByEiwAFkY1QIE9vZ1AHSj3iLe5Kp0ukGw6RyUrTNVL9aV1IEySyoqhtV99t-u4WBoCHIcQAvD_BwE; tzo=330; previousTab=%7B%22id%22%3A%22745e9ebd-f2f7-46bb-8122-6ab377134757%22%7D; isLowEndDevice=1; _gcl_gs=2.1.k1$i1764228028$u168229809; FPGCLGS=2.1.k1$i1764228031$u168229809; datadome=kZqheu~M5P~i6e2GATfVWn_uE7ccu0JiR3QFyPyfsYfD3DNrT03GgYqUS6HF0fsyG7hn8zPuaT3LIwJrakhwR59KDELtgVH4KSLEUV3QLwuBF~7MJlEIV47ne5iP0gXCXvKBHUO110EkmWmv~ql1GG; _gcl_aw=GCL.1764228246.CjwKCAiA55rJBhByEiwAFkY1QIE9vZ1AHSj3iLe5Kp0ukGw6RyUrTNVL9aV1IEySyoqhtV99t-u4WBoCHIcQAvD_BwE; FPGCLAW=2.1.kCjwKCAiA55rJBhByEiwAFkY1QIE9vZ1AHSj3iLe5Kp0ukGw6RyUrTNVL9aV1IEySyoqhtV99t-u4WBoCHIcQAvD_BwE$i1764228249; frmfctr=compact; ak_bmsc=A188B88A3306B50F8E52CDF0FF47B9D3~000000000000000000000000000000~YAAQNXLBF8HwcKyaAQAANTh2xB36kJeu0jZvNF90U8lac/Hu8FGsrrC7y3nD92MriNATbMk20XLK5+1PTOASorRBj1N6q3waZtZqAPlAaQEb/RnZsoYOkwMKk/uWTX7qC8cOQIEY6z4RcMwMIp8tPqmjVhFGJYxlRjN1o726dh2wlls9igQwx+DmkzD3aY2ZXuMKeWnkt/ud7Zx1zClJJGnA1jZrpjvz1WAF+TrBGum95+e6N2/iTNuISSF9WGbHHUgmlE+B0GAA6rUKuU0gI/98KbT8KQOjlofnrHqZsWhzor8BL1vRAiWN3rvX3tg7u/O35gFnUegDYbCfHKN2duOoQvhc4tyEDIG8o1sKcb7q3WNTq0tPHArh/q4QAtG8bdn4vjo=; jitney_client_session_id=1aa01d68-6c20-479b-baf5-b4bc23ab7680; jitney_client_session_created_at=1764233136.17; FPGSID=1.1764233145.1764233309.G-2P6Q8PGG16.JEooYViXmkWlhXeyRInLUA; jitney_client_session_updated_at=1764233314.251; _ga_2P6Q8PGG16=GS2.1.s1764233142$o3$g1$t1764233317$j41$l0$h225965713; bm_sv=49FD54026F92218C528CC986EB2CD378~YAAQNXLBF78UcqyaAQAAFh+AxB1eWnaHm8WtTfcShkrE5MHO7HimQZR9wWvQNDAfE5YpcIeYUn34xRKVlm96dVPiB001AxnQJHGY7Jv/i3m59XPutVTEO1vopzQVgNr0rGznQfG5ssXb0RS0Poxk+yXaX8J3f1wgUsu7ZlA77YFBGkPF9In6O/o5/lvTtsNsoV5e4KPCLxsMBK+RE7nAMK6Uv4XiePELLWnHqFKrHEyk1D0fddNCRBFM672AKr40PkHQ~1',
    }

params = {
        'place_id': 'ChIJS7hRgYfvZzkRqIBNSSK_3AM',
        'refinement_paths[]': '/homes',
        'flexible_trip_lengths[]': 'weekend_trip',
        'date_picker_type': 'flexible_dates',
        'query': 'South Goa',
        'monthly_start_date': '2025-12-01',
        'monthly_length': '3',
        'monthly_end_date': '2026-03-01',
        'price_filter_input_type': '2',
        'price_filter_num_nights': '2',
        'channel': 'EXPLORE',
        'ne_lat': '15.749599119618878',
        'ne_lng': '74.43647382410143',
        'sw_lat': '14.751557635499543',
        'sw_lng': '73.55001147589863',
        'zoom': '10.014691986591371',
        'zoom_level': '10',
        'search_by_map': 'true',
        'federated_search_session_id': '6f024e77-3eba-4f9f-98fc-296cb790c18a',
        'pagination_search': 'true',
        'cursor': 'eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxOCwidmVyc2lvbiI6MX0=',
    }

current_cursor = 'eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxOCwidmVyc2lvbiI6MX0='

all_listings = []
page_number = 1

while page_number <= 15:
    print(f"Scraping page {page_number}...")

    params['cursor'] = current_cursor

    response = requests.get(
        'https://www.airbnb.co.in/s/South-Goa/homes',
        params=params,
        cookies=cookies,
        headers=headers
    )

    selector = Selector(text=response.text)
    script_content = selector.xpath('//script[@id="data-deferred-state-0"]/text()').get()

    if script_content:
        data = json.loads(script_content)
        stays_search_data = data['niobeClientData'][0][1]['data']['presentation']['staysSearch']
        search_results = stays_search_data['results']['searchResults']

        for listing in search_results:
            listing_info = {
                'title': listing.get('title'),
                'subtitle': listing.get('subtitle'),
                'avg_rating': listing.get('avgRatingLocalized'),
                'price': listing.get('structuredDisplayPrice', {}).get('primaryLine', {}).get('price'),
                'price_qualifier': listing.get('structuredDisplayPrice', {}).get('primaryLine', {}).get('qualifier'),
                'badges': [badge.get('text') for badge in listing.get('badges', [])],
                'property_type': listing.get('title', '').split(' in ')[0] if ' in ' in listing.get('title',
                                                                                                    '') else None,
                'location': listing.get('title', '').split(' in ')[1] if ' in ' in listing.get('title', '') else None,
                'bedrooms': None,
                'beds': None,
                'coordinates': {
                    'latitude': listing.get('demandStayListing', {}).get('location', {}).get('coordinate', {}).get(
                        'latitude'),
                    'longitude': listing.get('demandStayListing', {}).get('location', {}).get('coordinate', {}).get(
                        'longitude')
                },
                'listing_id': listing.get('demandStayListing', {}).get('id'),
                'images': [pic.get('picture') for pic in listing.get('contextualPictures', [])[:3]],
                'page': page_number
            }

            for content in listing.get('structuredContent', {}).get('primaryLine', []):
                if 'bedroom' in content.get('body', '').lower():
                    listing_info['bedrooms'] = content.get('body')
                elif 'bed' in content.get('body', '').lower():
                    listing_info['beds'] = content.get('body')

            all_listings.append(listing_info)

        print(f"Found {len(search_results)} listings on page {page_number}")

        # Get next cursor for pagination
        next_cursor = stays_search_data.get('results', {}).get('paginationInfo', {}).get('nextPageCursor')

        if next_cursor:
            current_cursor = next_cursor
            page_number += 1
            time.sleep(2)
        else:
            print("No more pages available")
            break
    else:
        print("No data found on this page")
        break

if all_listings:
    collection.insert_many(all_listings)
    print(f"Saved {len(all_listings)} listings to MongoDB")


print(f"\nTotal pages scraped: {page_number - 1}")
print(f"Total listings found: {len(all_listings)}")


print("\nSample from each page:")
for page in range(1, page_number):
    page_listings = [l for l in all_listings if l['page'] == page]
    if page_listings:
        print(f"Page {page}: {len(page_listings)} listings - Sample: {page_listings[0]['title'][:50]}...")