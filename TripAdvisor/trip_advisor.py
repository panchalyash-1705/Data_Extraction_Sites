from curl_cffi import requests
from pymongo import MongoClient
from parsel import Selector
import time
import json


client = MongoClient("mongodb://localhost:27017/")
db = client["TripAdvisor_data"]
collection = db["TripAdvisor_Sample"]


class TripAdvisorScraper:
    def __init__(self):
        self.session = requests.Session(impersonate="chrome110")
        self.base_headers = {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
            'accept-language': 'en-US,en;q=0.9',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        }

    def get_with_retry(self, url, max_retries=3):
        for attempt in range(max_retries):
            try:
                if attempt > 0:
                    time.sleep(2)

                response = self.session.get(
                    url,
                    headers=self.base_headers,
                    timeout=30,
                    verify=False
                )

                if response.status_code == 200 and len(response.text) > 10000:
                    return response

            except Exception as e:
                print(f"Attempt {attempt + 1} failed: {e}")

        return None

    def extract_data(self, html_content):
        sel = Selector(text=html_content)

        hotels_json_ld_div = sel.xpath('//div[@data-test-target="hotels-json-ld"]')

        all_hotels = []

        if hotels_json_ld_div:
            script = hotels_json_ld_div[0].xpath('.//script[@type="application/ld+json"]/text()').get()

            if script:
                print("\n" + "=" * 60)
                print("FOUND HOTELS JSON-LD!")
                print("=" * 60)

                try:
                    data = json.loads(script)
                    print(f"Data type: {type(data).__name__}")

                    if isinstance(data, dict):
                        if data.get('@type') == 'ItemList':
                            print("✓ It's an ItemList - extracting hotels...")
                            hotels = self.extract_from_itemlist(data)
                            all_hotels.extend(hotels)
                except json.JSONDecodeError as e:
                    print(f"✗ Failed to parse JSON: {e}")
                except Exception as e:
                    print(f"✗ Error: {e}")
        return all_hotels

    def extract_from_itemlist(self, data):

        hotels = []

        items = data.get('itemListElement', [])
        print(f"Found {len(items)} items in ItemList")

        for i, item in enumerate(items, 1):
            item_data = item.get('item', {})
            item_type = item_data.get('@type')

            if item_type == 'Hotel':
                hotel = self.extract_hotel_details_(item_data)
                hotel['position'] = item.get('position')
                hotel['source'] = 'itemlist'

                if hotel.get('name'):
                    print(f"  {i}. {hotel['name']} - Rating: {hotel.get('rating', 'N/A')}")
                    hotels.append(hotel)

        return hotels

    def extract_hotel_details_(self, hotel_data):
        hotel = {
            'name': hotel_data.get('name'),
            'type': hotel_data.get('@type'),
            'url': hotel_data.get('url'),
            'description': hotel_data.get('description'),
            'price_range': hotel_data.get('priceRange'),
            'telephone': hotel_data.get('telephone'),
            'scraped_at': time.strftime("%Y-%m-%d %H:%M:%S")
        }

        aggregate_rating = hotel_data.get('aggregateRating', {})
        if isinstance(aggregate_rating, dict):
            hotel['rating'] = aggregate_rating.get('ratingValue')
            hotel['review_count'] = aggregate_rating.get('reviewCount')
            hotel['best_rating'] = aggregate_rating.get('bestRating')
            hotel['worst_rating'] = aggregate_rating.get('worstRating')

        address = hotel_data.get('address', {})
        if isinstance(address, dict):
            hotel['address'] = {
                'street': address.get('streetAddress'),
                'locality': address.get('addressLocality'),
                'region': address.get('addressRegion'),
                'country': address.get('addressCountry'),
                'postal_code': address.get('postalCode'),
            }
        geo = hotel_data.get('geo', {})
        if isinstance(geo, dict):
            hotel['latitude'] = geo.get('latitude')
            hotel['longitude'] = geo.get('longitude')
        image = hotel_data.get('image')
        if isinstance(image, dict):
            hotel['image'] = image.get('url')
        elif isinstance(image, str):
            hotel['image'] = image
        elif isinstance(image, list) and image:
            first_image = image[0]
            hotel['image'] = first_image.get('url') if isinstance(first_image, dict) else first_image

        hotel = {k: v for k, v in hotel.items() if v not in [None, '', {}, []]}

        return hotel

    def scrape_hotels(self):
        print("=" * 50)
        print("TRIPADVISOR HOTEL SCRAPER")
        print("=" * 50)

        print("\nGetting hotels page...")
        url = 'https://www.tripadvisor.in/Hotels-g297608-Ahmedabad_Ahmedabad_District_Gujarat-Hotels.html'
        response = self.get_with_retry(url)

        if not response:
            print("✗ Failed to get hotels page")
            return None

        print(f"✓ Success! Got {len(response.text):,} characters")

        print("\n" + "=" * 50)
        print("EXTRACTING HOTEL DATA")
        print("=" * 50)

        hotels = self.extract_data(response.text)

        print(f"\n{'=' * 50}")
        print(f"EXTRACTION COMPLETE")
        print(f"{'=' * 50}")
        print(f"Total hotels found: {len(hotels)}")

        if hotels:
            print(f"\nHOTELS EXTRACTED:")
            for i, hotel in enumerate(hotels, 1):
                print(f"{i:2}. {hotel.get('name', 'Unknown'):40} | "
                      f"Rating: {hotel.get('rating', 'N/A'):4} | "
                      f"Reviews: {hotel.get('review_count', 0):5} | "
                      f"Location: {hotel.get('address', {}).get('locality', 'N/A')}")

            print(f"\nSaving {len(hotels)} hotels to MongoDB...")
            try:
                result = collection.insert_many(hotels)
                print(f"✓ Successfully saved {len(result.inserted_ids)} documents!")
            except Exception as e:
                print(f"✗ Error saving to MongoDB: {e}")
        else:
            print("No hotels found in the JSON-LD data")

        return hotels



if __name__ == "__main__":
    scraper = TripAdvisorScraper()
    result = scraper.scrape_hotels()

    if result:
        print(f"\n✓ Scraping complete! {len(result)} hotels saved to MongoDB.")
    else:
        print("\n✗ No hotels found or scraping failed.")