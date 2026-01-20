from curl_cffi import requests
from pymongo import MongoClient
import json
import pydash
from datetime import datetime

client = MongoClient("mongodb://localhost:27017/")
db = client["flipkart"]
collection = db["Protein_Sample"]

cookies = {
    'T': 'cm0g6aufa0kvg20cth0nsfmd3-BR1724989652614',
    'K-ACTION': 'null',
    'ud': '6.vlZgohnaUd0_DVPJq-kjaqeuc6RFJeXx-nDLXrBlhpSZGvVUSz1l9PZqUsey8ZRycrIK9WebfLb4dQzOirCR5UR3tEwccUGGeCgRtGWjYUcceX-DmXVxBfFIvgMOmb5YMMNlI-GzoEViGPgJqGKeWA',
    'rt': 'null',
    '_gcl_au': '1.1.1858452076.1763817017',
    'at': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCIsImtpZCI6IjFkOTYzYzUwLTM0YjctNDA1OC1iMTNmLWY2NDhiODFjYTBkYSJ9.eyJleHAiOjE3Njg4ODg2MTEsImlhdCI6MTc2NzE2MDYxMSwiaXNzIjoia2V2bGFyIiwianRpIjoiMzk5NmRjZTktMTI5Mi00NjE5LWJlMzEtZTY2ZDUzYzI0MTczIiwidHlwZSI6IkFUIiwiZElkIjoiY20wZzZhdWZhMGt2ZzIwY3RoMG5zZm1kMy1CUjE3MjQ5ODk2NTI2MTQiLCJrZXZJZCI6IlZJQjJGMjk0ODI0M0E0NDkxM0IwQjE4N0FFNEVCMTM4NzciLCJ0SWQiOiJtYXBpIiwidnMiOiJMTyIsInoiOiJIWUQiLCJtIjp0cnVlLCJnZW4iOjR9.7LMforfpHmSXONMO2JWAIYP-5CUD2cD4O5Ufjh_bJUY',
    'vh': '730',
    'vw': '1536',
    'dpr': '1.25',
    'AMCVS_17EB401053DAF4840A490D4C%40AdobeOrg': '1',
    'AMCV_17EB401053DAF4840A490D4C%40AdobeOrg': '-227196251%7CMCIDTS%7C20457%7CMCMID%7C82587741542336734932666411731111336920%7CMCAAMLH-1767765414%7C12%7CMCAAMB-1768030589%7C6G1ynYcLPuiQxYZrsz_pkqfLG9yMXBpb2zX5dvJdYQJzPXImdj0y%7CMCOPTOUT-1767432989s%7CNONE%7CMCAID%7CNONE',
    'Network-Type': '4g',
    's_sq': 'flipkart-prd%3D%2526pid%253Dwww.flipkart.com%25253Asearch%2526pidt%253D1%2526oid%253Dhttps%25253A%25252F%25252Fwww.flipkart.com%25252Fmuscleblaze-200-xtreme-200mg-caffeine-2000mg-beta-alanine-3000mg-citrulline%2526ot%253DA',
    'vd': 'VIB2F2948243A44913B0B187AE4EB13877-1753883702287-6.1767437927.1767437410.151742281',
    'S': 'd1t15Pz98IS8FZXA/OT8/Lj8SP3SjXayOhLB7DGjQUsYrYHff2lPOI+caB/Vf9OcjR6M++mFAJ1DsKId0H69RWtn8hw==',
    'SN': 'VIB2F2948243A44913B0B187AE4EB13877.TOK445878192CDF437DA40CE8E93A1E05DD.1767437929982.LO',
}

headers = {
    'Accept': '*/*',
    'Accept-Language': 'en-US,en;q=0.9,hi;q=0.8',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json',
    'Origin': 'https://www.flipkart.com',
    'Referer': 'https://www.flipkart.com/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-site',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    'X-User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 FKUA/website/42/website/Desktop',
    'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    # 'Cookie': 'T=cm0g6aufa0kvg20cth0nsfmd3-BR1724989652614; K-ACTION=null; ud=6.vlZgohnaUd0_DVPJq-kjaqeuc6RFJeXx-nDLXrBlhpSZGvVUSz1l9PZqUsey8ZRycrIK9WebfLb4dQzOirCR5UR3tEwccUGGeCgRtGWjYUcceX-DmXVxBfFIvgMOmb5YMMNlI-GzoEViGPgJqGKeWA; rt=null; _gcl_au=1.1.1858452076.1763817017; at=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCIsImtpZCI6IjFkOTYzYzUwLTM0YjctNDA1OC1iMTNmLWY2NDhiODFjYTBkYSJ9.eyJleHAiOjE3Njg4ODg2MTEsImlhdCI6MTc2NzE2MDYxMSwiaXNzIjoia2V2bGFyIiwianRpIjoiMzk5NmRjZTktMTI5Mi00NjE5LWJlMzEtZTY2ZDUzYzI0MTczIiwidHlwZSI6IkFUIiwiZElkIjoiY20wZzZhdWZhMGt2ZzIwY3RoMG5zZm1kMy1CUjE3MjQ5ODk2NTI2MTQiLCJrZXZJZCI6IlZJQjJGMjk0ODI0M0E0NDkxM0IwQjE4N0FFNEVCMTM4NzciLCJ0SWQiOiJtYXBpIiwidnMiOiJMTyIsInoiOiJIWUQiLCJtIjp0cnVlLCJnZW4iOjR9.7LMforfpHmSXONMO2JWAIYP-5CUD2cD4O5Ufjh_bJUY; vh=730; vw=1536; dpr=1.25; AMCVS_17EB401053DAF4840A490D4C%40AdobeOrg=1; AMCV_17EB401053DAF4840A490D4C%40AdobeOrg=-227196251%7CMCIDTS%7C20457%7CMCMID%7C82587741542336734932666411731111336920%7CMCAAMLH-1767765414%7C12%7CMCAAMB-1768030589%7C6G1ynYcLPuiQxYZrsz_pkqfLG9yMXBpb2zX5dvJdYQJzPXImdj0y%7CMCOPTOUT-1767432989s%7CNONE%7CMCAID%7CNONE; Network-Type=4g; s_sq=flipkart-prd%3D%2526pid%253Dwww.flipkart.com%25253Asearch%2526pidt%253D1%2526oid%253Dhttps%25253A%25252F%25252Fwww.flipkart.com%25252Fmuscleblaze-200-xtreme-200mg-caffeine-2000mg-beta-alanine-3000mg-citrulline%2526ot%253DA; vd=VIB2F2948243A44913B0B187AE4EB13877-1753883702287-6.1767437927.1767437410.151742281; S=d1t15Pz98IS8FZXA/OT8/Lj8SP3SjXayOhLB7DGjQUsYrYHff2lPOI+caB/Vf9OcjR6M++mFAJ1DsKId0H69RWtn8hw==; SN=VIB2F2948243A44913B0B187AE4EB13877.TOK445878192CDF437DA40CE8E93A1E05DD.1767437929982.LO',
}
for page_num in range (1,11):
    print(f"extracting page {page_num}")
    json_data = {
        'pageUri': '/search?q=protein+suppliment+&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page=1',
        'pageContext': {
            'fetchSeoData': True,
            'paginatedFetch': True,
            'pageNumber': str(page_num),
            'paginationContextMap': {
                'federator': {
                    'SHOP_CARD': 0,
                    'ccsi': 'H4sIAAAAAAAA/51VW2+jOhD+Kys/U23CvXkjDtjkSrg10FQRBSdBS4DFZLtVlf++NrkcHannaJsnm5n5Zr65mQ9Ql2AgCqBu8gwMwGuqSEmSvj489mXxQX7t9x50KSEPqihLRH1U1EztAWbdphQM9L4A3tip9JikAgNVE8DheiH8whWkO9qkO96YUGGwPE1rMCiPRSGApk47XcaOD0B/5HVNMiOjOKF7j7RXs4vCaarsmLbUIY2T7AiHiGDw/AGKnLZ5ubN5GlPPd7wpmhsrFLhLFC6Xc89HurcANz8uSWjFcgcjcxQ4JlMckuYHaesiSZlXYE1tZ2K4Ps/2HBImLdlVzbv/znPipE4vp5MA0p/MnNm0JC+/0WNdF+RAypYBtwdOzzMNF+KNZZqjoQEnG2i4I8YY9MELQ9csF4b/zGjQlZoy9fMLKxNlFQP7Iv1O2t33fvObB6DX6hzovzlXlIe+CQZyn8X6VefZDVHQjh5PIE07opY99U13MzdCGxm+vZiDAWuVMfLYKQvAMZA97+SboeF2ugvCW7j+ZuFwldfJHXcxCiALq6oC8PDCuSTNumzOHD/anNPtbDv1BfCP2edF40mwehUdXVpU7YZ3fdNRfJb7giwKsibIusBmTBEFRRMUXVD7gioKbCZVXdD6giaey56wcQMfa1Anu7xM2rwq4bGhVbNmvtcg7e681eybfVZly3rKhu9XnpHmailweMMULvl5JLS1s876b7aoAzMSezIh7+tLU9ag2m4pade8BmuwT+isagg8B2fCtjmSE8dVRUFSznlG2sQut9WU1WHNB+XEmp9ee3wkt/k4FOVt40pSb8v9zSrJ6O62jDT5r22KRDxRlghBbGgQw7kF+Tbtq7fS/M225lxDPsp48TQHJ+EzJ5YSoTlysBaFkTZeQWsZft0JhlD0n+LRcIZmbuBLke7cwSQIR4HhhnHk4sliOvYn4zuYiM6TFUxE9KQg5EwwCqQ7nUSrJXunpMjqafGj8XUnCI0if4JFXXJx4EhTiOw7mJgolmNrOX/EGNvm1FHiO5hEsqtqyBnDyEK2P3ZV/w4nnz/dX3cieTHGyHWRh+2lM7yjJkMRRliMTS1EnhMoi555BxMczYfj1QoiGMfh1IQxvmNiQ92VwgiaarCMZoGla+7/OnnhP4/tdbGzuuiehz9sj9Z28gcAAA==',
                    'store.path': 'search.flipkart.com',
                    'layout': 'grid',
                    'SHOP_PRODUCT_CARD': 0,
                },
            },
        },
        'requestContext': {
            'type': 'BROWSE_PAGE',
            'ssid': 'b9rgtgl0rk0000001767437760863',
            'sqid': 'f9rh3nrz2o0000001767437929259',
        },
    }


    def flipkart_scraper():
        try:
            response = requests.post(
                'https://2.rome.api.flipkart.com/api/4/page/fetch',
                cookies=cookies,
                headers=headers,
                json=json_data
            )
            json_response = response.json()
        except Exception as e:
            print(f"Error making request: {e}")
            return

        products_list = []
        total_product_count = 0

        for slot_num in range(2, 12):
            print(f"\nExtracting slot {slot_num}")

            product_data = pydash.get(json_response, f'RESPONSE.slots.{slot_num}.widget.data.products')

            if not product_data:
                print(f"No product data found in slot {slot_num}")
                continue

            print(f"Found {len(product_data)} products in slot {slot_num}")

            for index, product in enumerate(product_data):
                try:
                    product_info = pydash.get(product, 'productInfo.value', {})

                    name = pydash.get(product_info, 'titles.title', '')
                    new_title = pydash.get(product_info, 'titles.newTitle', '')
                    subtitle = pydash.get(product_info, 'titles.subtitle', '')
                    brand = pydash.get(product_info, 'titles.superTitle', '')

                    pricing = pydash.get(product_info, 'pricing', {})
                    mrp = pydash.get(pricing, 'mrp.decimalValue', '0.00')
                    final_price = pydash.get(pricing, 'finalPrice.decimalValue', '0.00')
                    total_discount = pydash.get(pricing, 'totalDiscount', 0)
                    discount_amount = pydash.get(pricing, 'discountAmount', 0)

                    price_per_unit = pydash.get(pricing, 'pricePerUnit', {})
                    price_per_unit_value = pydash.get(price_per_unit, 'pricePerUnit', 0)
                    pivot_qualifier = pydash.get(price_per_unit, 'pivotQualifier', '')

                    prices_list = pydash.get(pricing, 'prices', [])
                    selling_price = next(
                        (price['decimalValue'] for price in prices_list if price.get('priceType') == 'FSP'),
                        '0.00')
                    special_price = next(
                        (price['decimalValue'] for price in prices_list if price.get('priceType') == 'SPECIAL_PRICE'),
                        '0.00')

                    rating_info = pydash.get(product_info, 'rating', {})
                    rating = pydash.get(rating_info, 'average', 0)
                    rating_count = pydash.get(rating_info, 'count', 0)
                    review_count = pydash.get(rating_info, 'reviewCount', 0)
                    round_off_count = pydash.get(rating_info, 'roundOffCount', '')

                    base_url = pydash.get(product_info, 'baseUrl', '')
                    smart_url = pydash.get(product_info, 'smartUrl', '')
                    product_id = pydash.get(product_info, 'id', '')
                    item_id = pydash.get(product_info, 'itemId', '')
                    listing_id = pydash.get(product_info, 'listingId', '')

                    key_specs = pydash.get(product_info, 'keySpecs', [])
                    product_brand = pydash.get(product_info, 'productBrand', '')
                    vertical = pydash.get(product_info, 'vertical', '')

                    analytics_data = pydash.get(product_info, 'analyticsData', {})
                    category = pydash.get(analytics_data, 'category', '')
                    sub_category = pydash.get(analytics_data, 'subCategory', '')
                    super_category = pydash.get(analytics_data, 'superCategory', '')
                    suppliment_type = pydash.get(analytics_data, 'vertical', '')

                    flags = pydash.get(product_info, 'flags', {})
                    enable_chat = pydash.get(flags, 'enableChat', False)
                    enable_wishlist = pydash.get(flags, 'enableWishlist', False)

                    media = pydash.get(product_info, 'media', {})
                    images = pydash.get(media, 'images', [])
                    image_urls = [img.get('url', '') for img in images if img.get('url')]

                    product_card_tags = pydash.get(product_info, 'productCardTagDetails', [])
                    tags = [tag.get('type', '') for tag in product_card_tags if tag.get('type')]

                    max_order_quantity = pydash.get(product_info, 'maxOrderQuantityAllowed', 0)

                    snippets = pydash.get(product, 'snippets', [])
                    deal_tags = []
                    for snippet in snippets:
                        if isinstance(snippet, dict) and snippet.get('type') == 'FormattedMessageValue':
                            data = snippet.get('data', [])
                            for item in data:
                                if isinstance(item, dict) and item.get('type') == 'FormattedRichTextData':
                                    value = item.get('value', {})
                                    if isinstance(value, dict):
                                        deal_tags.append(value.get('text', ''))

                    ad_info = pydash.get(product, 'adInfo', {})
                    ad_symbol_disabled = pydash.get(ad_info, 'adSymbolDisabled', 'None')
                    banner_id = pydash.get(ad_info, 'bannerId', '')

                    product_dict = {
                        'scraped_at': datetime.now().isoformat(),
                        # 'slot_number': slot_num,
                        # 'position_in_slot': index + 1,
                        # 'total_position': total_product_count + 1,
                        'product_id': product_id,
                        # 'item_id': item_id,
                        # 'listing_id': listing_id,
                        'name': name,
                        # 'new_title': new_title,
                        'subtitle': subtitle,
                        # 'brand': brand,
                        'product_brand': product_brand,
                        'pricing': {
                            'mrp': mrp,
                            # 'final_price': final_price,
                            # 'selling_price': selling_price,
                            'special_price': special_price,
                            # 'total_discount': total_discount,
                            'discount_amount': discount_amount,
                            # 'price_per_unit': price_per_unit_value,
                            # 'pivot_qualifier': pivot_qualifier,
                            # 'currency': 'INR'
                        },
                        'rating_info': {
                            'rating': rating,
                            # 'total_ratings': rating_count,
                            # 'review_count': review_count,
                            'rating_count': round_off_count
                        },
                        'urls': {
                            'url': f"https://www.flipkart.com{base_url}" if base_url else '',
                            # 'smart_url': smart_url
                        },
                        'specifications': {
                            'Form': key_specs,
                            'Source ': vertical,
                            # 'max_order_quantity': max_order_quantity
                        },
                        # 'categories': {
                            # 'category': category,
                            # 'sub_category': sub_category,
                            # 'super_category': super_category,
                            # 'supplement_type': suppliment_type
                        # },
                        # 'features': {
                        #     'chat_enabled': enable_chat,
                        #     'wishlist_enabled': enable_wishlist
                        # },
                        # 'images': image_urls,
                        # 'tags': tags,
                        'deal_tags': deal_tags,
                        # 'ad_info': {
                        #     'ad_symbol_disabled': ad_symbol_disabled,
                        #     'banner_id': banner_id
                        # }
                    }

                    print(f"Product {total_product_count + 1}: {name}")

                    products_list.append(product_dict)
                    total_product_count += 1

                except Exception as e:
                    print(f"Error processing product in slot {slot_num}, position {index}: {e}")
                    continue

        print(f"\n=== SUMMARY ===")
        print(f"Total products extracted: {total_product_count}")
        print(f"Total slots processed: 10 (slots 2-11)")

        if products_list:
            try:
                result = collection.insert_many(products_list)
                print(f"\nSuccessfully inserted {len(result.inserted_ids)} products into MongoDB")
            except Exception as e:
                print(f"Error inserting into MongoDB: {e}")

        return products_list


    if __name__ == '__main__':
        scraped_products = flipkart_scraper()