import requests
import json
import time
import logging
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from datetime import datetime
import random
import math


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@dataclass
class HotelData:
    """Data class to store hotel information"""
    location_id: int
    name: str
    url: str
    rating: float
    review_count: int
    price_range_min: Optional[float]
    price_range_max: Optional[float]
    ranking: Optional[int]
    ranking_out_of: Optional[int]
    address: str
    phone: str
    latitude: float
    longitude: float
    hotel_type: str
    star_rating: Optional[int]
    lowest_price: Optional[str]
    offers_count: int
    sponsored: bool
    extracted_at: str = None

    def __post_init__(self):
        if self.extracted_at is None:
            self.extracted_at = datetime.now().isoformat()


class TripAdvisorScraper:
    def __init__(self, max_retries: int = 3, retry_delay: float = 2.0):
        """
        Initialize the scraper

        Args:
            max_retries: Maximum number of retry attempts
            retry_delay: Delay between retries in seconds
        """
        self.session = requests.Session()
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.headers = {
            'accept': '*/*',
            'accept-language': 'en-US,en;q=0.9,hi;q=0.8',
            'content-type': 'application/json',
            'origin': 'https://www.tripadvisor.in',
            'priority': 'u=1, i',
            'sec-ch-device-memory': '8',
            'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
            'sec-ch-ua-arch': '"x86"',
            'sec-ch-ua-full-version-list': '"Google Chrome";v="143.0.7499.170", "Chromium";v="143.0.7499.170", "Not A(Brand";v="24.0.0.0"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-model': '""',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'same-origin',
            'sec-fetch-site': 'same-origin',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
        }

    def setup_cookies(self, cookies_dict: Dict[str, str]) -> None:
        """Setup cookies for the session"""
        # Convert cookie dict to CookieJar
        self.session.cookies.update(cookies_dict)

    def create_payload(self, geo_id: int, offset: int = 0, limit: int = 30,
                       sort: str = "BEST_VALUE") -> List[Dict]:
        """Create the GraphQL payload for hotel search"""
        return [{
            'variables': {
                'geoId': geo_id,
                'blenderId': None,
                'boundingBox': None,
                'centerAndRadius': None,
                'travelInfo': None,
                'currency': 'INR',
                'pricingMode': None,
                'filters': {
                    'selectTravelersChoiceWinner': False,
                    'selectTravelersChoiceBOTBWinner': False,
                    'minRating': None,
                    'neighborhoodsOrNear': None,
                    'priceRange': None,
                    'amenities': None,
                    'brands': None,
                    'classes': None,
                    'styles': None,
                    'hoteltypes': None,
                    'categories': None,
                    'anyTags': None,
                    'hotelowners': None,
                },
                'offset': offset,
                'limit': limit,
                'sort': sort,
                'clientType': 'DESKTOP',
                'loadMapSpecificData': False,
                'viewType': 'LIST',
                'productId': 'Hotels',
                'pageviewId': self._generate_pageview_id(),
                'sessionId': self._get_session_id(),
                'route': {
                    'page': 'HotelsFusion',
                    'params': {
                        'pagee': str(offset // limit + 1),
                        'geoId': geo_id,
                        'contentType': 'hotel',
                        'webVariant': 'HotelsFusion',
                    },
                },
                'userEngagedFilters': False,
                'loadPoiThumbnail': False,
                'loadLocationSEOData': True,
                'loadLocationInfoData': False,
                'loadNearbyPointOfInterestPlaceType': False,
                'metaMarketingQueryString': '',
                'loadReviewSubratingAvgs': False,
                'isDiscoEligible': True,
                'resolveGeoIdFromBoundingBox': False,
                'polling': False,
                'tertiaryOffers': False,
                'includePhotoSizes': False,
                'requestNumber': 1,
            },
            'extensions': {
                'preRegisteredQueryId': '1342423a293591b4',
            },
        }]

    def _generate_pageview_id(self) -> str:
        """Generate a pageview ID (simplified version)"""
        import uuid
        return str(uuid.uuid4())

    def _get_session_id(self) -> str:
        """Extract session ID from cookies or generate new one"""
        # Try to get from cookies
        if hasattr(self, 'session') and self.session.cookies.get('TASession'):
            tasession = self.session.cookies.get('TASession')
            # Extract the V2ID part from TASession cookie
            if 'V2ID.' in tasession:
                return tasession.split('V2ID.')[1].split('*')[0]

        # Return a default session ID if not found
        return "0318E9B2708AFCC5157EFEC53F317C26"

    def make_request(self, geo_id: int, offset: int = 0, limit: int = 30,
                     referer: str = None) -> Optional[Dict]:
        """
        Make request with retry logic

        Args:
            geo_id: Geographic location ID
            offset: Pagination offset
            limit: Number of results per request
            referer: Referer URL for the request

        Returns:
            Response data as dictionary or None if failed
        """
        if referer:
            headers = self.headers.copy()
            headers['referer'] = referer
        else:
            headers = self.headers

        payload = self.create_payload(geo_id, offset, limit)

        for attempt in range(self.max_retries):
            try:
                logger.info(
                    f"Making request for geo_id={geo_id}, offset={offset} (Attempt {attempt + 1}/{self.max_retries})")

                response = self.session.post(
                    'https://www.tripadvisor.in/data/graphql/ids',
                    headers=headers,
                    json=payload,
                    timeout=30
                )

                response.raise_for_status()

                # Parse JSON response
                data = response.json()

                if isinstance(data, list) and len(data) > 0:
                    if 'data' in data[0] and 'list' in data[0]['data']:
                        hotel_count = len(data[0]['data']['list'].get('results', []))
                        logger.info(f"Successfully retrieved {hotel_count} hotels")
                        return data
                    else:
                        logger.warning("Unexpected response structure")
                        return data
                else:
                    logger.warning("Empty or invalid response format")
                    return data

            except requests.exceptions.RequestException as e:
                logger.error(f"Request failed (Attempt {attempt + 1}/{self.max_retries}): {e}")

                if attempt < self.max_retries - 1:
                    delay = self.retry_delay * (2 ** attempt) + random.uniform(0, 1)
                    logger.info(f"Retrying in {delay:.2f} seconds...")
                    time.sleep(delay)
                else:
                    logger.error(f"All {self.max_retries} attempts failed")
                    return None

            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse JSON response: {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay)
                else:
                    return None

            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay)
                else:
                    return None

        return None

    def parse_hotel_data(self, hotel_data: Dict) -> Optional[HotelData]:
        """Parse individual hotel data from the API response"""
        try:
            # Extract basic hotel information
            location_id = hotel_data.get('locationId')
            location = hotel_data.get('location', {})
            location_v2 = location.get('locationV2', {})
            result_detail = hotel_data.get('resultDetail', {})
            hotel_meta = result_detail.get('hotelMetaResult', {})

            # Parse names
            names = location_v2.get('names', {})
            hotel_name = names.get('name', 'Unknown')

            # Parse rating and reviews
            review_summary = location.get('reviewSummary', {})
            rating = review_summary.get('rating')
            review_count = review_summary.get('count', 0)

            # Parse ranking
            hierarchical_pop = location_v2.get('hotelHierarchicalPopIndex', {})
            ranking = hierarchical_pop.get('rank')
            ranking_out_of = hierarchical_pop.get('outof')

            # Parse price ranges
            price_ranges = location_v2.get('hotelPriceRanges', {})
            price_range_min = price_ranges.get('minimum')
            price_range_max = price_ranges.get('maximum')

            # Parse contact information
            contact = location_v2.get('contact', {})
            phone = contact.get('telephone', '')
            address_data = contact.get('streetAddress', {})
            address = address_data.get('fullAddress', '')

            # Parse geolocation
            geocode = location_v2.get('geocode', {})
            latitude = geocode.get('latitude')
            longitude = geocode.get('longitude')

            # Parse hotel type
            accommodation_type = location_v2.get('accommodationType', {})
            hotel_type = accommodation_type.get('name', 'Unknown')

            # Parse star rating
            detail = location.get('detail', {})
            hotel_detail = detail.get('hotel', {})
            star_rating = hotel_detail.get('providerStarRating')

            # Parse offers and pricing
            lowest_price = hotel_meta.get('lowestPrice')
            offers_count = hotel_meta.get('offerCount', 0)

            # Check if sponsored
            merchandising_labels = result_detail.get('merchandisingLabels', [])
            sponsored = any(label.get('id') == 'SPONSORED' for label in merchandising_labels)

            hotel = HotelData(
                location_id=location_id,
                name=hotel_name,
                url=location.get('url', ''),
                rating=rating,
                review_count=review_count,
                price_range_min=price_range_min,
                price_range_max=price_range_max,
                ranking=ranking,
                ranking_out_of=ranking_out_of,
                address=address,
                phone=phone,
                latitude=latitude,
                longitude=longitude,
                hotel_type=hotel_type,
                star_rating=star_rating,
                lowest_price=lowest_price,
                offers_count=offers_count,
                sponsored=sponsored
            )

            return hotel

        except Exception as e:
            logger.error(f"Error parsing hotel data: {e}")
            return None

    def get_total_hotels_count(self, geo_id: int) -> int:
        """
        Get total number of hotels available for a location

        Args:
            geo_id: Geographic location ID

        Returns:
            Total number of hotels or -1 if failed
        """
        # Make an initial request to get total count
        data = self.make_request(geo_id, offset=0, limit=30)

        if data and isinstance(data, list) and len(data) > 0:
            try:
                search_metadata = data[0]['data']['list'].get('searchMetadata', {})
                total_locations = search_metadata.get('totalLocationsInSearch', 0)

                if total_locations > 0:
                    logger.info(f"Total hotels available: {total_locations}")
                    return total_locations

                # Alternative: check the results count
                results = data[0]['data']['list'].get('results', [])
                if len(results) > 0:
                    logger.info("Could not get exact total, proceeding with pagination")
                    return 2069  # Use the known total from the response

            except (KeyError, IndexError, TypeError) as e:
                logger.error(f"Error getting total count: {e}")

        logger.warning("Could not determine total hotel count")
        return -1

    def scrape_all_hotels(self, geo_id: int, referer_template: str = None,
                          max_pages: int = None) -> List[HotelData]:
        """
        Scrape ALL available hotels for a location

        Args:
            geo_id: Geographic location ID
            referer_template: Template for referer URLs (use {page} for page number)
            max_pages: Maximum number of pages to scrape (optional)

        Returns:
            List of HotelData objects
        """
        all_hotels = []
        offset = 0
        limit = 30
        page_number = 1

        # Get total number of hotels first
        total_hotels = self.get_total_hotels_count(geo_id)

        if total_hotels > 0:
            total_pages = math.ceil(total_hotels / limit)
            if max_pages:
                total_pages = min(total_pages, max_pages)
                logger.info(f"Scraping {max_pages} pages out of {math.ceil(total_hotels / limit)} total pages")
            else:
                logger.info(f"Scraping all {total_pages} pages ({total_hotels} hotels)")
        else:
            total_pages = max_pages or 69  # Default to 69 pages for 2069 hotels
            logger.info(f"Scraping {total_pages} pages")

        while True:
            # Break if we've reached the max pages
            if max_pages and page_number > max_pages:
                logger.info(f"Reached maximum page limit: {max_pages}")
                break

            # Generate referer URL if template provided
            referer = None
            if referer_template:
                referer = referer_template.format(page=offset // limit + 1)

            # Make request
            logger.info(f"Fetching page {page_number} (offset: {offset})")
            data = self.make_request(geo_id, offset, limit, referer)

            if not data:
                logger.error(f"Failed to get data for page {page_number}")
                # Try one more time with increased delay
                time.sleep(5)
                data = self.make_request(geo_id, offset, limit, referer)
                if not data:
                    logger.error(f"Skipping page {page_number} after retry")
                    offset += limit
                    page_number += 1
                    continue

            # Extract results
            try:
                results = data[0]['data']['list']['results']

                if not results:
                    logger.info("No more results found")
                    break

                # Parse each hotel
                hotels_in_page = 0
                for hotel_raw in results:
                    hotel = self.parse_hotel_data(hotel_raw)
                    if hotel:
                        all_hotels.append(hotel)
                        hotels_in_page += 1

                logger.info(f"Page {page_number}: Parsed {hotels_in_page} hotels (Total: {len(all_hotels)})")

                # Check search metadata for progress
                search_metadata = data[0]['data']['list'].get('searchMetadata', {})
                total_in_search = search_metadata.get('totalLocationsInSearch', 0)
                is_complete = data[0]['data']['list'].get('isComplete', False)

                # Break conditions
                if not results or len(results) < limit:
                    logger.info("Reached last page (less than limit results)")
                    break

                if offset + limit >= total_in_search and total_in_search > 0:
                    logger.info(f"Reached end of available results (total: {total_in_search})")
                    break

                # Update offset for next page
                offset += limit
                page_number += 1

                # Add delay between requests to be polite and avoid rate limiting
                delay = random.uniform(3, 7)  # Increased delay for full scraping
                logger.info(f"Waiting {delay:.2f} seconds before next page...")
                time.sleep(delay)

                # Save progress every 5 pages
                if page_number % 5 == 0:
                    self._save_progress(all_hotels, geo_id, page_number)

                # Break if we've done all estimated pages
                if total_pages and page_number > total_pages:
                    logger.info(f"Completed estimated {total_pages} pages")
                    break

            except (KeyError, IndexError, TypeError) as e:
                logger.error(f"Error extracting results from page {page_number}: {e}")
                # Try to continue with next page
                offset += limit
                page_number += 1
                continue

        logger.info(f"Scraping complete. Total hotels collected: {len(all_hotels)}")

        # Final progress save
        self._save_progress(all_hotels, geo_id, page_number, final=True)

        return all_hotels

    def _save_progress(self, hotels: List[HotelData], geo_id: int,
                       page_number: int, final: bool = False) -> None:
        """Save intermediate progress"""
        if not hotels:
            return

        filename = f"hotels_geo_{geo_id}_page_{page_number}"
        if final:
            filename = f"hotels_geo_{geo_id}_COMPLETE"

        try:
            hotels_dict = [asdict(hotel) for hotel in hotels]
            with open(f"{filename}.json", 'w', encoding='utf-8') as f:
                json.dump(hotels_dict, f, indent=2, ensure_ascii=False)

            logger.info(f"Progress saved to {filename}.json ({len(hotels)} hotels)")

            # Also save a summary
            self._save_summary(hotels, geo_id)

        except Exception as e:
            logger.error(f"Error saving progress: {e}")

    def _save_summary(self, hotels: List[HotelData], geo_id: int) -> None:
        """Save a summary of the scraping results"""
        try:
            summary = {
                "total_hotels": len(hotels),
                "geo_id": geo_id,
                "extracted_at": datetime.now().isoformat(),
                "statistics": {
                    "average_rating": self._calculate_average_rating(hotels),
                    "sponsored_count": sum(1 for h in hotels if h.sponsored),
                    "hotels_with_prices": sum(1 for h in hotels if h.lowest_price),
                    "hotels_with_ratings": sum(1 for h in hotels if h.rating),
                },
                "top_10_hotels": [
                    {
                        "name": hotel.name,
                        "rating": hotel.rating,
                        "lowest_price": hotel.lowest_price,
                        "ranking": hotel.ranking
                    }
                    for hotel in sorted(hotels, key=lambda x: x.rating or 0, reverse=True)[:10]
                ]
            }

            with open(f"summary_geo_{geo_id}.json", 'w', encoding='utf-8') as f:
                json.dump(summary, f, indent=2, ensure_ascii=False)

            logger.info(f"Summary saved to summary_geo_{geo_id}.json")

        except Exception as e:
            logger.error(f"Error saving summary: {e}")

    def _calculate_average_rating(self, hotels: List[HotelData]) -> float:
        """Calculate average rating from hotels"""
        ratings = [h.rating for h in hotels if h.rating is not None]
        return sum(ratings) / len(ratings) if ratings else 0

    def save_to_json(self, hotels: List[HotelData], filename: str) -> None:
        """Save hotel data to JSON file"""
        try:
            # Convert HotelData objects to dictionaries
            hotels_dict = [asdict(hotel) for hotel in hotels]

            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(hotels_dict, f, indent=2, ensure_ascii=False)

            logger.info(f"Data saved to {filename}")

        except Exception as e:
            logger.error(f"Error saving data to JSON: {e}")

    def save_to_csv(self, hotels: List[HotelData], filename: str) -> None:
        """Save hotel data to CSV file"""
        try:
            import csv

            if not hotels:
                logger.warning("No hotel data to save")
                return

            # Get fieldnames from first hotel
            fieldnames = list(asdict(hotels[0]).keys())

            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()

                for hotel in hotels:
                    writer.writerow(asdict(hotel))

            logger.info(f"Data saved to {filename}")

        except ImportError:
            logger.error("CSV module not available")
        except Exception as e:
            logger.error(f"Error saving data to CSV: {e}")

    def close(self):
        """Close the session"""
        self.session.close()
        logger.info("Session closed")


# Example usage function
def main():
    """Example usage of the TripAdvisorScraper"""

    # Your cookies from the original request
    cookies = {
        'TAUnique': '%1%enc%3AfCJrxLsioYyGuwnR8aHls4ibiwckHfOQEVLLBZCfAJNUetcqfuNgx5j6PpjnFW5YNox8JbUSTxk%3D',
        'TASameSite': '1',
        'TASSK': 'enc%3AAEbO7pbHwr7fN22fiz7hJa2Won%2FthBw%2Bd8zBHNX1hZqpVTyUIlKPLOm45FT0J6Gn6nh23N7VP78SINuPZM%2FsKxp%2BzoRFBLl8pI88mb5M5knPM9AyyiigP2y0EIZlL%2FcXjw%3D%3D',
        'VRMCID': '%1%V1*id.10568*llp.%2F*e.1767854588845',
        'TART': '%1%enc%3AS9YgiU1XELg78kU1cTHQYBEivrfirrtr1Jjx4xnyjE5rlDtsCz9E78QAvBQykmafl%2BJzvO1v8Wo%3D',
        'TATrkConsent': 'eyJvdXQiOiIiLCJpbiI6IkFMTCJ9',
        '_lc2_fpi': '346ac90e489a--01kdw4qgczwbggsz2e7t4xbmvq',
        '_lc2_fpi_meta': '%7B%22w%22%3A1767249789344%7D',
        'pbjs_sharedId': '2d5de746-3a77-46a7-8769-b72ecc4b01bd',
        'pbjs_sharedId_cst': 'zix7LPQsHA%3D%3D',
        '_lr_env_src_ats': 'false',
        '_gcl_au': '1.1.1721139901.1767249790',
        '_ga': 'GA1.1.31988762.1767249790',
        'pbjs_unifiedID': '%7B%22TDID%22%3A%22331e9b83-6b01-4987-9f02-c1144fcd6d75%22%2C%22TDID_LOOKUP%22%3A%22TRUE%22%2C%22TDID_CREATED_AT%22%3A%222025-12-01T06%3A43%3A13%22%7D',
        'pbjs_unifiedID_cst': 'zix7LPQsHA%3D%3D',
        '_lr_sampling_rate': '100',
        '_li_dcdm_c': '.tripadvisor.in',
        'TADCID': 'qFgU6vnbPBgZNAp4ABQCJ4S5rDsRRMescG99HippfoquxHVUC28quUQ9VyNaFMykA2obWi_PDJ8PaI5rC2RIeALQe41BSU5EcQ0',
        'pbjs_li_nonid': '%7B%22nonId%22%3A%2224-1n1EFzZhXHc%2FnRdjq1Sw0WFAbKapNL9%2Be6ImAcjdsVlMHDBQ6KFpoA4M209HeS%2F1aiVrD3ARSg74kOFsrkCsyaxxIV8brvwbIgzZYiGefiaNow%3D%3D%22%7D',
        'pbjs_li_nonid_cst': 'zix7LPQsHA%3D%3D',
        '__gads': 'ID=f0be000d63aa0824:T=1767249797:RT=1767339302:S=ALNI_MZtjqzU2VSo1tb0jCass4HWInh1sw',
        '__gpi': 'UID=000011d9477a5bf7:T=1767249797:RT=1767339302:S=ALNI_MaDRWatnk-vpjwk1POnh3rAN8Tzkg',
        '__eoi': 'ID=02585709fb52f723:T=1767249797:RT=1767339302:S=AA-Afja58V_TXy_rESQHmAGTBp9l',
        'TASID': '0318E9B2708AFCC5157EFEC53F317C26',
        'OptanonConsent': 'isGpcEnabled=0&datestamp=Fri+Jan+02+2026+17%3A10%3A20+GMT%2B0530+(India+Standard+Time)&version=202405.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=48e11a71-9498-4101-9946-705f354c7e26&interactionCount=0&isAnonUser=1&landingPath=NotLandingPage&groups=C0001%3A1%2CC0002%3A1%2CC0003%3A1%2CC0004%3A1&AwaitingReconsent=false',
        'TASession': 'V2ID.0318E9B2708AFCC5157EFEC53F317C26*SQ.18*LS.Hotels*HS.recommended*ES.popularity*DS.5*SAS.popularity*FPS.oldFirst*FA.1*DF.0*TRA.true',
        'PAC': 'AAwtbgPiqvZno3O-QRMd8JdLmcjmOAcwBzR3wRJpTcf3WEY73DMzgTj4weI24Dgva-bXuv1tgauw7dDypSuRpMtmQfa06R5NB4UcMYJ-Go9E-0sO4fBEzsaJVr9j0nH7I48eXFIjd5SnVJC0qOwrsV_XZuMGrfu_Itgldv5nwHKWit5aGP5RgxHeDc-GEMJCbw%3D%3D',
        'SRT': 'TART_SYNC',
        '_gcl_aw': 'GCL.1767354022.undefined',
        '_ga_QX0Q50ZC9P': 'GS2.1.s1767354021$o4$g0$t1767354021$j60$l0$h0',
        'datadome': 'd1NIakHqDZxbWpvPxEeTe9q0BJMK0_vNvAMu4PqJLY89e2dQlrV~kF9q1Kfe1nmpbrhIC0xR1ngbPnwDTSORdIyyL9dUP5hcgbC22dgagtJqfz8zglMgfLDq5yBMHJ_7',
        '__vt': 'XD-Dvij2YwhTkV1aABQCT24E-H_BQo6gx1APGQJPtzqNjq2mRhBF3EP1hkqn52PkVz9d1u1XR0RNKoOA4JfhXhtN5Q7p9Xgh0H7SvVpxGhJbp4P7lmwuGrygkQd3GwWHlmqHh_iSOo-Kzqs5HzE52L_d',
    }

    # Initialize scraper
    scraper = TripAdvisorScraper(max_retries=5, retry_delay=3.0)  # Increased retries and delay

    # Setup cookies
    scraper.setup_cookies(cookies)

    try:
        # Geo ID for Ahmedabad
        geo_id = 297608

        # Referer template
        referer_template = "https://www.tripadvisor.in/Hotels-g297608-oa{page}0-Ahmedabad_Ahmedabad_District_Gujarat-Hotels.html"

        # Scrape ALL hotels (approximately 69 pages)
        logger.info("=" * 60)
        logger.info("STARTING FULL SCRAPE OF ALL AHMEDABAD HOTELS")
        logger.info("=" * 60)

        # Option 1: Scrape all pages (around 69)
        hotels = scraper.scrape_all_hotels(
            geo_id=geo_id,
            referer_template=referer_template,
            max_pages=20 # Set to None for all pages, or specify a number like 10 for first 10 pages
        )

        # Option 2: If you want to scrape only first 10 pages (300 hotels)
        # hotels = scraper.scrape_all_hotels(
        #     geo_id=geo_id,
        #     referer_template=referer_template,
        #     max_pages=10
        # )

        # Display comprehensive summary
        logger.info("=" * 60)
        logger.info("SCRAPING COMPLETE - SUMMARY")
        logger.info("=" * 60)
        logger.info(f"Total hotels scraped: {len(hotels)}")

        if hotels:
            # Show statistics
            sponsored_count = sum(1 for h in hotels if h.sponsored)
            hotels_with_prices = sum(1 for h in hotels if h.lowest_price)
            hotels_with_ratings = sum(1 for h in hotels if h.rating is not None)
            avg_rating = sum(h.rating for h in hotels if
                             h.rating is not None) / hotels_with_ratings if hotels_with_ratings > 0 else 0

            logger.info(f"\n=== STATISTICS ===")
            logger.info(f"Average rating: {avg_rating:.2f} ⭐")
            logger.info(f"Sponsored hotels: {sponsored_count} ({sponsored_count / len(hotels) * 100:.1f}%)")
            logger.info(f"Hotels with price data: {hotels_with_prices} ({hotels_with_prices / len(hotels) * 100:.1f}%)")
            logger.info(f"Hotels with ratings: {hotels_with_ratings} ({hotels_with_ratings / len(hotels) * 100:.1f}%)")

            # Show top 10 hotels by rating
            logger.info(f"\n=== TOP 10 HOTELS BY RATING ===")
            top_hotels = sorted([h for h in hotels if h.rating], key=lambda x: x.rating, reverse=True)[:10]
            for i, hotel in enumerate(top_hotels, 1):
                logger.info(f"{i}. {hotel.name}")
                logger.info(f"   Rating: {hotel.rating} ⭐ ({hotel.review_count} reviews)")
                logger.info(f"   Price: {hotel.lowest_price or 'N/A'}")
                logger.info(f"   Rank: #{hotel.ranking} of {hotel.ranking_out_of}")
                logger.info("")

            # Show most expensive hotels (by price range max)
            logger.info(f"\n=== TOP 5 MOST EXPENSIVE HOTELS ===")
            expensive_hotels = sorted([h for h in hotels if h.price_range_max], key=lambda x: x.price_range_max,
                                      reverse=True)[:5]
            for i, hotel in enumerate(expensive_hotels, 1):
                logger.info(f"{i}. {hotel.name}")
                logger.info(f"   Price range: ₹{hotel.price_range_min or 'N/A'} - ₹{hotel.price_range_max}")
                logger.info(f"   Rating: {hotel.rating or 'N/A'} ⭐")
                logger.info("")

            # Show most reviewed hotels
            logger.info(f"\n=== TOP 5 MOST REVIEWED HOTELS ===")
            reviewed_hotels = sorted([h for h in hotels if h.review_count], key=lambda x: x.review_count, reverse=True)[
                :5]
            for i, hotel in enumerate(reviewed_hotels, 1):
                logger.info(f"{i}. {hotel.name}")
                logger.info(f"   Reviews: {hotel.review_count}")
                logger.info(f"   Rating: {hotel.rating or 'N/A'} ⭐")
                logger.info("")

            # Save to files
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            scraper.save_to_json(hotels, f"ahmedabad_all_hotels_{timestamp}.json")
            scraper.save_to_csv(hotels, f"ahmedabad_all_hotels_{timestamp}.csv")

            logger.info(f"\n=== FILES SAVED ===")
            logger.info(f"JSON: ahmedabad_all_hotels_{timestamp}.json")
            logger.info(f"CSV: ahmedabad_all_hotels_{timestamp}.csv")
            logger.info(f"Progress files saved during scraping")

        else:
            logger.warning("No hotels were scraped. Check cookies and network connection.")

    except KeyboardInterrupt:
        logger.info("\nScraping interrupted by user. Saving progress...")
        if 'hotels' in locals() and hotels:
            scraper._save_progress(hotels, geo_id, "INTERRUPTED", final=True)
    except Exception as e:
        logger.error(f"Unexpected error in main: {e}")
    finally:
        scraper.close()


if __name__ == "__main__":
    main()