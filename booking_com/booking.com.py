from curl_cffi import requests
from pymongo import MongoClient
import json
import time

def store_in_mongodb(data):
    try:
        client = MongoClient('mongodb://localhost:27017/')
        db = client['booking_database']
        collection = db['hotels_1']

        if data:
            collection.insert_many(data)
            print(f"Successfully stored {len(data)} hotels in MongoDB")
        client.close()
    except Exception as e:
        print(f"Error storing data in MongoDB: {e}")

cookies = {
    'pcm_consent': 'analytical%3Dtrue%26countryCode%3DIN%26consentId%3D179ecfb9-e9f4-47c1-8a86-eb69fda13146%26consentedAt%3D2026-01-06T09%3A04%3A51.415Z%26expiresAt%3D2026-07-05T09%3A04%3A51.415Z%26implicit%3Dtrue%26marketing%3Dtrue%26regionCode%3DGJ%26regulation%3Dnone%26legacyRegulation%3Dnone',
    'bkng_prue': '1',
    'bkng_sso_session': 'e30',
    'bkng_sso_ses': 'e30',
    '_yjsu_yjad': '1767690323.32256bc7-5809-4c97-84e6-d9c153950b07',
    '_gcl_au': '1.1.1225597463.1767690324',
    'fasc': '174bd8f4-00f9-4cec-862a-0042e84c67c1',
    'pc_payer_id': '540ed12f-b7c0-4f20-a4a9-dd9c00a43553',
    'fsc': 's%3A8b5ccba97f48ff9cdbe825c260f5ff07.b145Suw5zeCPwOB3BmS6Xjmsw2%2FqyRCQfOk4nuCoNbc',
    'FPID': 'FPID2.2.oCd%2BYPLScn2aECzDsTD6UwMPjGtaRMGPvOdbw1URXa8%3D.1767690414',
    'FPAU': '1.1.1225597463.1767690324',
    'FPLC': 'M2J4HDlp5Sa%2F%2Bcs1z7%2F5g3i89sg6PiJD%2BAafFtwcEdhOpU5UjsOrd4RmCRlA1inbMAhLpyI7ar0aSlSBaju6oxcZnN2lhng96Xevej%2BwjaJwmyh%2FFEabmIoJYXlmKw%3D%3D',
    'fsc': 's%3A8b5ccba97f48ff9cdbe825c260f5ff07.b145Suw5zeCPwOB3BmS6Xjmsw2%2FqyRCQfOk4nuCoNbc',
    'pcm_personalization_disabled': '0',
    'cors_js': '1',
    'BJS': '-',
    '_gid': 'GA1.2.919693348.1767693407',
    'pcm_pac': '%5B%229e602d37f1c757c9af528fcb77e925d54096fe6a9be1a87efb53a95b6e18afbb%22%2C6%5D',
    '__gads': 'ID=70fec096df64a6bf:T=1767690318:RT=1767696395:S=ALNI_MavNZEccJXkeQubO5MBcS2xqXSpRw',
    '__gpi': 'UID=000011ddadf6352d:T=1767690318:RT=1767696395:S=ALNI_MbBsAPx4PWJ8lpCeMkFHHm3UlVENA',
    '__eoi': 'ID=09d418986b2a140c:T=1767690318:RT=1767696395:S=AA-AfjZFWyWKXA1vxu7prcGEDo3q',
    'OptanonConsent': 'isGpcEnabled=0&datestamp=Tue+Jan+06+2026+16%3A16%3A45+GMT%2B0530+(India+Standard+Time)&version=202501.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=c7c0ef77-e921-4e78-9272-ba3c13dd21a2&interactionCount=1&isAnonUser=1&landingPath=https%3A%2F%2Fwww.booking.com%2F%3Fchal_t%3D1767690291534%26force_referer%3D&groups=C0001%3A1%2CC0002%3A1%2CC0004%3A1&implicitConsentCountry=nonGDPR&implicitConsentDate=1767690321739',
    'OptanonConsent': 'isGpcEnabled=0&datestamp=Tue+Jan+06+2026+16%3A17%3A09+GMT%2B0530+(India+Standard+Time)&version=202501.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=c7c0ef77-e921-4e78-9272-ba3c13dd21a2&interactionCount=1&isAnonUser=1&landingPath=https%3A%2F%2Fwww.booking.com%2F%3Fchal_t%3D1767690291534%26force_referer%3D&groups=C0001%3A1%2CC0002%3A1%2CC0004%3A1&implicitConsentCountry=nonGDPR&implicitConsentDate=1767690321739',
    'g_state': '{"i_l":0,"i_ll":1767696430799,"i_b":"8ZWHdO8kvBkxo4uZl85tAbFVUxoTYJhhOFpJD+hdIcU","i_e":{"enable_itp_optimization":0}}',
    '_ga': 'GA1.1.61420224.1767690414',
    '_ga_A12345': 'GS2.1.s1767693395$o2$g1$t1767696431$j54$l0$h771125516',
    '_uetsid': 'ebdcc8d0eade11f0a254959c1184ad21',
    '_uetvid': 'ebdd0360eade11f08613ed320cf37c02',
    'cto_bundle': 'ThMpaF9FY0hxbTVVTko2aHpIazNRaG1GaHlGZWFFYzVYNlNxd1BJY1FQMmY4TzJOc0czSjZsdGdpcU9lYk03WXRjQUJ1MzZBVEhabVVyczRUV2tGR2ZFZ3dnclolMkZDZXh5VUxXZkhSaWRvNm1GcE14R0s0SkMxS2QwbmxHJTJCMTBUYVpxT2I4bVZMaTd5eldpa2g4WnlCWDZuSUhRJTNEJTNE',
    'bkng_sso_auth': 'CAIQm8CWywYaZpEinJxYbJChKZgMOqScS0kOb8ojHV0N0Sc8zb2ddqbwofnFwXNmrixVEksRns2Fwxinqvvlun0qVb8a5g5ruSW2XwW2iD4vg3Jq5q/VBLwDYGgxzoXoAihs2yiWtYp4+i/Ae1AjaQ==',
    'aws-waf-token': '67de0f33-b276-47f5-8458-617e88b70aa7:BQoAgG9L2jYbAAAA:rMlvTU+22fzhP9v4m4Ioid/Ld8cLvvw24EAAMgOK8qyedAV/ZuKZAaYko86vW7xtau6AcJxIX1wFcGJFxclmUGX05ztPowipcvJOF58YaijIbcLYfTqmzbkpuBBYWa0cbBSQo0GO/DO0sQycAL2yxujze8tl9AeDd7rYUN8IxM/Ttcalz5yU9FkO8jGT11VdLoXwM7qSt4JJ9m64NkgsHgszE2N6jXAHLdOR3vRh/7CHeIW5RyTQv4n01ABnVS6vkb8=',
    'bkng': '11UmFuZG9tSVYkc2RlIyh9Yaa29%2F3xUOLbXpFeYC4TUhAtjA9B%2BDOC5c4dEZ64owZ6wwmfpqcr1zg8BlSUdXwgmjA5IOlDYwENMGw2%2FkOrhf60xZhZhSlA66ICpEEbK0XdECXujDgB7DY%2F739A9PWCACLAbkPVtCOFV0O6HSnNZcSeB7iWFJrz2%2BJL%2BY9qm1BkQGOBtdFAZjg%3D',
}

headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9,hi;q=0.8',
    'apollographql-client-name': 'b-search-web-searchresults_rust',
    'apollographql-client-version': 'aNDBODNW',
    'content-type': 'application/json',
    'ect': '4g',
    'origin': 'https://www.booking.com',
    'priority': 'u=1, i',
    'referer': 'https://www.booking.com/searchresults.html?ss=Ahmedabad%2C+India&ssne=New+Delhi&ssne_untouched=New+Delhi&efdco=1&label=gen173nr-10CAEoggI46AdIM1gEaGyIAQGYATO4ARfIAQzYAQPoAQH4AQGIAgGoAgG4AsCg88oGwAIB0gIkNzRmZmE5ZWItNTcyYi00MTcwLWJmZjctZDQ0YjQyNjcyMTM52AIB4AIB&sid=5681251a7d88e4e2d380947a82ed289d&aid=304142&lang=en-us&sb=1&src_elem=sb&src=index&dest_id=-2088270&dest_type=city&checkin=2026-01-07&checkout=2026-01-08&group_adults=2&no_rooms=1&group_children=0',
    'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    'x-booking-context-action-name': 'searchresults_irene',
    'x-booking-context-aid': '304142',
    'x-booking-csrf-token': 'eyJhbGciOiJIUzUxMiJ9.eyJpc3MiOiJjb250ZXh0LWVucmljaG1lbnQtYXBpIiwic3ViIjoiY3NyZi10b2tlbiIsImlhdCI6MTc2NzY5NjQyNSwiZXhwIjoxNzY3NzgyODI1fQ.yLoNZDuOCZpyRSRMBMUWBFT7mM64Vhom_f5n5majpbi3pQeqc0WVgxT1VCTj4ThPIXxh4gUY6slxOTfK1hFF1A',
    'x-booking-dml-cluster': 'rust',
    'x-booking-et-serialized-state': 'ErXaOEXvuWMkCLaBf7TYE83M6zPxyKX8u3beghnE1nmkJdoJTANCHtPfm2xn3SDc2',
    'x-booking-pageview-id': '38324bd4a54a103d',
    'x-booking-site-type-id': '1',
    'x-booking-topic': 'capla_browser_b-search-web-searchresults',
    # 'cookie': 'pcm_consent=analytical%3Dtrue%26countryCode%3DIN%26consentId%3D179ecfb9-e9f4-47c1-8a86-eb69fda13146%26consentedAt%3D2026-01-06T09%3A04%3A51.415Z%26expiresAt%3D2026-07-05T09%3A04%3A51.415Z%26implicit%3Dtrue%26marketing%3Dtrue%26regionCode%3DGJ%26regulation%3Dnone%26legacyRegulation%3Dnone; bkng_prue=1; bkng_sso_session=e30; bkng_sso_ses=e30; _yjsu_yjad=1767690323.32256bc7-5809-4c97-84e6-d9c153950b07; _gcl_au=1.1.1225597463.1767690324; fasc=174bd8f4-00f9-4cec-862a-0042e84c67c1; pc_payer_id=540ed12f-b7c0-4f20-a4a9-dd9c00a43553; fsc=s%3A8b5ccba97f48ff9cdbe825c260f5ff07.b145Suw5zeCPwOB3BmS6Xjmsw2%2FqyRCQfOk4nuCoNbc; FPID=FPID2.2.oCd%2BYPLScn2aECzDsTD6UwMPjGtaRMGPvOdbw1URXa8%3D.1767690414; FPAU=1.1.1225597463.1767690324; FPLC=M2J4HDlp5Sa%2F%2Bcs1z7%2F5g3i89sg6PiJD%2BAafFtwcEdhOpU5UjsOrd4RmCRlA1inbMAhLpyI7ar0aSlSBaju6oxcZnN2lhng96Xevej%2BwjaJwmyh%2FFEabmIoJYXlmKw%3D%3D; fsc=s%3A8b5ccba97f48ff9cdbe825c260f5ff07.b145Suw5zeCPwOB3BmS6Xjmsw2%2FqyRCQfOk4nuCoNbc; pcm_personalization_disabled=0; cors_js=1; BJS=-; _gid=GA1.2.919693348.1767693407; pcm_pac=%5B%229e602d37f1c757c9af528fcb77e925d54096fe6a9be1a87efb53a95b6e18afbb%22%2C6%5D; __gads=ID=70fec096df64a6bf:T=1767690318:RT=1767696395:S=ALNI_MavNZEccJXkeQubO5MBcS2xqXSpRw; __gpi=UID=000011ddadf6352d:T=1767690318:RT=1767696395:S=ALNI_MbBsAPx4PWJ8lpCeMkFHHm3UlVENA; __eoi=ID=09d418986b2a140c:T=1767690318:RT=1767696395:S=AA-AfjZFWyWKXA1vxu7prcGEDo3q; OptanonConsent=isGpcEnabled=0&datestamp=Tue+Jan+06+2026+16%3A16%3A45+GMT%2B0530+(India+Standard+Time)&version=202501.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=c7c0ef77-e921-4e78-9272-ba3c13dd21a2&interactionCount=1&isAnonUser=1&landingPath=https%3A%2F%2Fwww.booking.com%2F%3Fchal_t%3D1767690291534%26force_referer%3D&groups=C0001%3A1%2CC0002%3A1%2CC0004%3A1&implicitConsentCountry=nonGDPR&implicitConsentDate=1767690321739; OptanonConsent=isGpcEnabled=0&datestamp=Tue+Jan+06+2026+16%3A17%3A09+GMT%2B0530+(India+Standard+Time)&version=202501.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=c7c0ef77-e921-4e78-9272-ba3c13dd21a2&interactionCount=1&isAnonUser=1&landingPath=https%3A%2F%2Fwww.booking.com%2F%3Fchal_t%3D1767690291534%26force_referer%3D&groups=C0001%3A1%2CC0002%3A1%2CC0004%3A1&implicitConsentCountry=nonGDPR&implicitConsentDate=1767690321739; g_state={"i_l":0,"i_ll":1767696430799,"i_b":"8ZWHdO8kvBkxo4uZl85tAbFVUxoTYJhhOFpJD+hdIcU","i_e":{"enable_itp_optimization":0}}; _ga=GA1.1.61420224.1767690414; _ga_A12345=GS2.1.s1767693395$o2$g1$t1767696431$j54$l0$h771125516; _uetsid=ebdcc8d0eade11f0a254959c1184ad21; _uetvid=ebdd0360eade11f08613ed320cf37c02; cto_bundle=ThMpaF9FY0hxbTVVTko2aHpIazNRaG1GaHlGZWFFYzVYNlNxd1BJY1FQMmY4TzJOc0czSjZsdGdpcU9lYk03WXRjQUJ1MzZBVEhabVVyczRUV2tGR2ZFZ3dnclolMkZDZXh5VUxXZkhSaWRvNm1GcE14R0s0SkMxS2QwbmxHJTJCMTBUYVpxT2I4bVZMaTd5eldpa2g4WnlCWDZuSUhRJTNEJTNE; bkng_sso_auth=CAIQm8CWywYaZpEinJxYbJChKZgMOqScS0kOb8ojHV0N0Sc8zb2ddqbwofnFwXNmrixVEksRns2Fwxinqvvlun0qVb8a5g5ruSW2XwW2iD4vg3Jq5q/VBLwDYGgxzoXoAihs2yiWtYp4+i/Ae1AjaQ==; aws-waf-token=67de0f33-b276-47f5-8458-617e88b70aa7:BQoAgG9L2jYbAAAA:rMlvTU+22fzhP9v4m4Ioid/Ld8cLvvw24EAAMgOK8qyedAV/ZuKZAaYko86vW7xtau6AcJxIX1wFcGJFxclmUGX05ztPowipcvJOF58YaijIbcLYfTqmzbkpuBBYWa0cbBSQo0GO/DO0sQycAL2yxujze8tl9AeDd7rYUN8IxM/Ttcalz5yU9FkO8jGT11VdLoXwM7qSt4JJ9m64NkgsHgszE2N6jXAHLdOR3vRh/7CHeIW5RyTQv4n01ABnVS6vkb8=; bkng=11UmFuZG9tSVYkc2RlIyh9Yaa29%2F3xUOLbXpFeYC4TUhAtjA9B%2BDOC5c4dEZ64owZ6wwmfpqcr1zg8BlSUdXwgmjA5IOlDYwENMGw2%2FkOrhf60xZhZhSlA66ICpEEbK0XdECXujDgB7DY%2F739A9PWCACLAbkPVtCOFV0O6HSnNZcSeB7iWFJrz2%2BJL%2BY9qm1BkQGOBtdFAZjg%3D',
}

params = {
    'ss': 'Ahmedabad, India',
    'ssne': 'New Delhi',
    'ssne_untouched': 'New Delhi',
    'efdco': '1',
    'label': 'gen173nr-10CAEoggI46AdIM1gEaGyIAQGYATO4ARfIAQzYAQPoAQH4AQGIAgGoAgG4AsCg88oGwAIB0gIkNzRmZmE5ZWItNTcyYi00MTcwLWJmZjctZDQ0YjQyNjcyMTM52AIB4AIB',
    'sid': '5681251a7d88e4e2d380947a82ed289d',
    'aid': '304142',
    'lang': 'en-us',
    'sb': '1',
    'src_elem': 'sb',
    'src': 'index',
    'dest_id': '-2088270',
    'dest_type': 'city',
    'checkin': '2026-01-07',
    'checkout': '2026-01-08',
    'group_adults': '2',
    'no_rooms': '1',
    'group_children': '0',
}

json_data = {
    'operationName': 'FullSearch',
    'variables': {
        'includeBundle': False,
        'input': {
            'acidCarouselContext': None,
            'childrenAges': [],
            'dates': {
                'checkin': '2026-01-07',
                'checkout': '2026-01-08',
            },
            'doAvailabilityCheck': False,
            'encodedAutocompleteMeta': None,
            'enableCampaigns': True,
            'filters': {},
            'flexibleDatesConfig': {
                'broadDatesCalendar': {
                    'checkinMonths': [],
                    'los': [],
                    'startWeekdays': [],
                },
                'dateFlexUseCase': 'DATE_RANGE',
                'dateRangeCalendar': {
                    'checkin': [
                        '2026-01-07',
                    ],
                    'checkout': [
                        '2026-01-08',
                    ],
                },
            },
            'forcedBlocks': None,
            'location': {
                'searchString': 'Ahmedabad, India',
                'destType': 'CITY',
                'destId': -2088270,
            },
            'metaContext': {
                'metaCampaignId': 0,
                'externalTotalPrice': None,
                'feedPrice': None,
                'hotelCenterAccountId': None,
                'rateRuleId': None,
                'dragongateTraceId': None,
                'pricingProductsTag': None,
            },
            'nbRooms': 1,
            'nbAdults': 2,
            'nbChildren': 0,
            'showAparthotelAsHotel': True,
            'needsRoomsMatch': False,
            'optionalFeatures': {
                'forceArpExperiments': True,
                'testProperties': False,
            },
            'pagination': {
                'rowsPerPage': 25,
                'offset': 50,
            },
            'rawQueryForSession': '/searchresults.html?label=gen173nr-10CAEoggI46AdIM1gEaGyIAQGYATO4ARfIAQzYAQPoAQH4AQGIAgGoAgG4AsCg88oGwAIB0gIkNzRmZmE5ZWItNTcyYi00MTcwLWJmZjctZDQ0YjQyNjcyMTM52AIB4AIB&sid=5681251a7d88e4e2d380947a82ed289d&aid=304142&ss=Ahmedabad%2C+India&ssne=New+Delhi&ssne_untouched=New+Delhi&efdco=1&lang=en-us&sb=1&src_elem=sb&src=index&dest_id=-2088270&dest_type=city&checkin=2026-01-07&checkout=2026-01-08&group_adults=2&no_rooms=1&group_children=0',
            'referrerBlock': {
                'blockName': 'searchbox',
            },
            'sbCalendarOpen': True,
            'sorters': {
                'selectedSorter': None,
                'referenceGeoId': None,
                'tripTypeIntentId': None,
            },
            'travelPurpose': 2,
            'seoThemeIds': [],
            'useSearchParamsFromSession': True,
            'merchInput': {
                'testCampaignIds': [],
            },
            'webSearchContext': {
                'reason': 'CLIENT_SIDE_UPDATE',
                'source': 'SEARCH_RESULTS',
                'outcome': 'SEARCH_RESULTS',
            },
            'clientSideRequestId': '38324bd4a54a103d',
        },
        'carouselLowCodeExp': False,
    },
    'extensions': {},
    'query': 'query FullSearch($input: SearchQueryInput!, $carouselLowCodeExp: Boolean!, $includeBundle: Boolean = false) {\n  searchQueries {\n    search(input: $input) {\n      ...FullSearchFragment\n      __typename\n    }\n    __typename\n  }\n}\n\nfragment FullSearchFragment on SearchQueryOutput {\n  banners {\n    ...Banner\n    __typename\n  }\n  breadcrumbs {\n    ... on SearchResultsBreadcrumb {\n      ...SearchResultsBreadcrumb\n      __typename\n    }\n    ... on LandingPageBreadcrumb {\n      ...LandingPageBreadcrumb\n      __typename\n    }\n    __typename\n  }\n  carousels {\n    ...Carousel\n    __typename\n  }\n  destinationLocation {\n    ...DestinationLocation\n    __typename\n  }\n  entireHomesSearchEnabled\n  dateFlexibilityOptions {\n    enabled\n    __typename\n  }\n  flexibleDatesConfig {\n    broadDatesCalendar {\n      checkinMonths\n      los\n      startWeekdays\n      losType\n      __typename\n    }\n    dateFlexUseCase\n    dateRangeCalendar {\n      flexWindow\n      checkin\n      checkout\n      __typename\n    }\n    __typename\n  }\n  filters {\n    ...FilterData\n    __typename\n  }\n  filtersTrackOnView {\n    type\n    experimentHash\n    value\n    __typename\n  }\n  appliedFilterOptions {\n    ...FilterOption\n    __typename\n  }\n  recommendedFilterOptions {\n    ...FilterOption\n    __typename\n  }\n  pagination {\n    nbResultsPerPage\n    nbResultsTotal\n    __typename\n  }\n  tripTypes {\n    ...TripTypesData\n    __typename\n  }\n  results {\n    ...ReviewSummary\n    ...BasicPropertyData\n    ...PropertyUspBadges\n    ...MatchingUnitConfigurations\n    ...NeedsProfileNeeds\n    ...PropertyBlocks\n    ...BookerExperienceData\n    ...TopPhotos\n    ...CardLabels\n    ...PersonalizedPhotos\n    generatedPropertyTitle\n    descriptionSummary\n    priceDisplayInfoIrene {\n      ...PriceDisplayInfoIrene\n      __typename\n    }\n    licenseDetails {\n      nextToHotelName\n      __typename\n    }\n    isTpiExclusiveProperty\n    propertyCribsAvailabilityLabel\n    mlBookingHomeTags\n    trackOnView {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    __typename\n  }\n  searchMeta {\n    ...SearchMetadata\n    __typename\n  }\n  sorters {\n    option {\n      ...SorterFields\n      __typename\n    }\n    __typename\n  }\n  zeroResultsSection {\n    ...ZeroResultsSection\n    __typename\n  }\n  rocketmilesSearchUuid\n  previousSearches {\n    ...PreviousSearches\n    __typename\n  }\n  merchComponents {\n    ...MerchRegionIrene\n    __typename\n  }\n  wishlistData {\n    numProperties\n    __typename\n  }\n  seoThemes {\n    id\n    caption\n    __typename\n  }\n  gridViewPreference\n  advancedSearchWidget {\n    title\n    legalDisclaimer\n    description\n    placeholder\n    ctaText\n    helperText\n    __typename\n  }\n  visualFiltersGroups {\n    ...VisualFiltersGroup\n    __typename\n  }\n  __typename\n}\n\nfragment ReviewSummary on SearchResultProperty {\n  personalizedSummary {\n    summary\n    reviewsCount\n    segment\n    languageCode\n    __typename\n  }\n  __typename\n}\n\nfragment BasicPropertyData on SearchResultProperty {\n  acceptsWalletCredit\n  basicPropertyData {\n    accommodationTypeId\n    id\n    isTestProperty\n    location {\n      address\n      city\n      countryCode\n      latitude\n      longitude\n      __typename\n    }\n    pageName\n    ufi\n    photos {\n      main {\n        highResUrl {\n          relativeUrl\n          __typename\n        }\n        lowResUrl {\n          relativeUrl\n          __typename\n        }\n        highResJpegUrl {\n          relativeUrl\n          __typename\n        }\n        lowResJpegUrl {\n          relativeUrl\n          __typename\n        }\n        tags {\n          id\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    reviewScore: reviews {\n      score: totalScore\n      reviewCount: reviewsCount\n      totalScoreTextTag {\n        translation\n        __typename\n      }\n      showScore\n      secondaryScore\n      secondaryTextTag {\n        translation\n        __typename\n      }\n      showSecondaryScore\n      __typename\n    }\n    externalReviewScore: externalReviews {\n      score: totalScore\n      reviewCount: reviewsCount\n      showScore\n      totalScoreTextTag {\n        translation\n        __typename\n      }\n      __typename\n    }\n    starRating {\n      value\n      symbol\n      caption {\n        translation\n        __typename\n      }\n      tocLink {\n        translation\n        __typename\n      }\n      showAdditionalInfoIcon\n      __typename\n    }\n    isClosed\n    paymentConfig {\n      installments {\n        minPriceFormatted\n        maxAcceptCount\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  badges {\n    caption {\n      translation\n      __typename\n    }\n    closedFacilities {\n      startDate\n      endDate\n      __typename\n    }\n    __typename\n  }\n  customBadges {\n    showSkiToDoor\n    showBhTravelCreditBadge\n    showOnlineCheckinBadge\n    __typename\n  }\n  description {\n    text\n    __typename\n  }\n  displayName {\n    text\n    translationTag {\n      translation\n      __typename\n    }\n    __typename\n  }\n  geniusInfo {\n    benefitsCommunication {\n      header {\n        title\n        __typename\n      }\n      items {\n        title\n        __typename\n      }\n      __typename\n    }\n    geniusBenefits\n    geniusBenefitsData {\n      hotelCardHasFreeBreakfast\n      hotelCardHasFreeRoomUpgrade\n      sortedBenefits\n      __typename\n    }\n    showGeniusRateBadge\n    __typename\n  }\n  location {\n    displayLocation\n    mainDistance\n    mainDistanceDescription\n    publicTransportDistanceDescription\n    skiLiftDistance\n    beachDistance\n    nearbyBeachNames\n    beachWalkingTime\n    geoDistanceMeters\n    isCentrallyLocated\n    isWithinBestLocationScoreArea\n    popularFreeDistrictName\n    nearbyUsNaturalParkText\n    __typename\n  }\n  mealPlanIncluded {\n    mealPlanType\n    text\n    __typename\n  }\n  persuasion {\n    autoextended\n    geniusRateAvailable\n    highlighted\n    preferred\n    preferredPlus\n    showNativeAdLabel\n    nativeAdId\n    nativeAdsCpc\n    nativeAdsTracking\n    sponsoredAdsData {\n      isDsaCompliant\n      legalEntityName\n      designType\n      __typename\n    }\n    __typename\n  }\n  policies {\n    showFreeCancellation\n    showNoPrepayment\n    showPetsAllowedForFree\n    enableJapaneseUsersSpecialCase\n    __typename\n  }\n  ribbon {\n    ribbonType\n    text\n    __typename\n  }\n  recommendedDate {\n    checkin\n    checkout\n    lengthOfStay\n    __typename\n  }\n  showGeniusLoginMessage\n  hostTraderLabel\n  soldOutInfo {\n    isSoldOut\n    messages {\n      text\n      __typename\n    }\n    alternativeDatesMessages {\n      text\n      __typename\n    }\n    __typename\n  }\n  nbWishlists\n  nonMatchingFlexibleFilterOptions {\n    label\n    __typename\n  }\n  visibilityBoosterEnabled\n  showAdLabel\n  isNewlyOpened\n  propertySustainability {\n    isSustainable\n    certifications {\n      name\n      __typename\n    }\n    __typename\n  }\n  seoThemes {\n    caption\n    __typename\n  }\n  relocationMode {\n    distanceToCityCenterKm\n    distanceToCityCenterMiles\n    distanceToOriginalHotelKm\n    distanceToOriginalHotelMiles\n    phoneNumber\n    __typename\n  }\n  bundleRatesAvailable\n  __typename\n}\n\nfragment Banner on Banner {\n  name\n  type\n  isDismissible\n  showAfterDismissedDuration\n  position\n  requestAlternativeDates\n  merchId\n  title {\n    text\n    __typename\n  }\n  imageUrl\n  paragraphs {\n    text\n    __typename\n  }\n  metadata {\n    key\n    value\n    __typename\n  }\n  pendingReviewInfo {\n    propertyPhoto {\n      lowResUrl {\n        relativeUrl\n        __typename\n      }\n      lowResJpegUrl {\n        relativeUrl\n        __typename\n      }\n      __typename\n    }\n    propertyName\n    urlAccessCode\n    __typename\n  }\n  nbDeals\n  primaryAction {\n    text {\n      text\n      __typename\n    }\n    action {\n      name\n      context {\n        key\n        value\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  secondaryAction {\n    text {\n      text\n      __typename\n    }\n    action {\n      name\n      context {\n        key\n        value\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  iconName\n  flexibleFilterOptions {\n    optionId\n    filterName\n    __typename\n  }\n  trackOnView {\n    type\n    experimentHash\n    value\n    __typename\n  }\n  dateFlexQueryOptions {\n    text {\n      text\n      __typename\n    }\n    action {\n      name\n      context {\n        key\n        value\n        __typename\n      }\n      __typename\n    }\n    isApplied\n    __typename\n  }\n  __typename\n}\n\nfragment Carousel on Carousel {\n  aggregatedCountsByFilterId\n  carouselId\n  position\n  contentType\n  hotelId\n  name\n  soldoutProperties\n  priority\n  themeId\n  title {\n    text\n    __typename\n  }\n  slides {\n    captionText {\n      text\n      __typename\n    }\n    name\n    photoUrl\n    subtitle {\n      text\n      __typename\n    }\n    type\n    title {\n      text\n      __typename\n    }\n    action {\n      context {\n        key\n        value\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment DestinationLocation on DestinationLocation {\n  name {\n    text\n    __typename\n  }\n  inName {\n    text\n    __typename\n  }\n  countryCode\n  ufi\n  __typename\n}\n\nfragment FilterData on Filter {\n  trackOnView {\n    type\n    experimentHash\n    value\n    __typename\n  }\n  trackOnClick {\n    type\n    experimentHash\n    value\n    __typename\n  }\n  name\n  field\n  category\n  filterStyle\n  title {\n    text\n    translationTag {\n      translation\n      __typename\n    }\n    __typename\n  }\n  subtitle\n  options {\n    parentId\n    genericId\n    trackOnView {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    trackOnClick {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    trackOnSelect {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    trackOnDeSelect {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    trackOnViewPopular {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    trackOnClickPopular {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    trackOnSelectPopular {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    trackOnDeSelectPopular {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    ...FilterOption\n    __typename\n  }\n  filterLayout {\n    isCollapsable\n    collapsedCount\n    __typename\n  }\n  stepperOptions {\n    min\n    max\n    default\n    selected\n    title {\n      text\n      translationTag {\n        translation\n        __typename\n      }\n      __typename\n    }\n    field\n    labels {\n      text\n      translationTag {\n        translation\n        __typename\n      }\n      __typename\n    }\n    trackOnView {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    trackOnClick {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    trackOnSelect {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    trackOnDeSelect {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    trackOnClickDecrease {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    trackOnClickIncrease {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    trackOnDecrease {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    trackOnIncrease {\n      type\n      experimentHash\n      value\n      __typename\n    }\n    __typename\n  }\n  sliderOptions {\n    min\n    max\n    minSelected\n    maxSelected\n    minPriceStep\n    minSelectedFormatted\n    currency\n    histogram\n    selectedRange {\n      translation\n      __typename\n    }\n    __typename\n  }\n  distanceToPoiData {\n    options {\n      text\n      value\n      isDefault\n      __typename\n    }\n    poiNotFound\n    poiPlaceholder\n    poiHelper\n    isSelected\n    selectedOptionValue\n    selectedPlaceId {\n      numValue\n      stringValue\n      __typename\n    }\n    selectedPoiType {\n      destType\n      source\n      __typename\n    }\n    selectedPoiText\n    selectedPoiLatitude\n    selectedPoiLongitude\n    __typename\n  }\n  __typename\n}\n\nfragment FilterOption on Option {\n  optionId: id\n  count\n  selected\n  urlId\n  source\n  field\n  additionalLabel {\n    text\n    translationTag {\n      translation\n      __typename\n    }\n    __typename\n  }\n  value {\n    text\n    translationTag {\n      translation\n      __typename\n    }\n    __typename\n  }\n  starRating {\n    value\n    symbol\n    caption {\n      translation\n      __typename\n    }\n    showAdditionalInfoIcon\n    __typename\n  }\n  __typename\n}\n\nfragment LandingPageBreadcrumb on LandingPageBreadcrumb {\n  destType\n  name\n  urlParts\n  __typename\n}\n\nfragment MatchingUnitConfigurations on SearchResultProperty {\n  matchingUnitConfigurations {\n    commonConfiguration {\n      name\n      unitId\n      bedConfigurations {\n        beds {\n          count\n          type\n          __typename\n        }\n        nbAllBeds\n        __typename\n      }\n      nbAllBeds\n      nbBathrooms\n      nbBedrooms\n      nbKitchens\n      nbLivingrooms\n      nbUnits\n      unitTypeNames {\n        translation\n        __typename\n      }\n      localizedArea {\n        localizedArea\n        unit\n        __typename\n      }\n      __typename\n    }\n    unitConfigurations {\n      name\n      unitId\n      bedConfigurations {\n        beds {\n          count\n          type\n          __typename\n        }\n        nbAllBeds\n        __typename\n      }\n      apartmentRooms {\n        config {\n          roomId: id\n          roomType\n          bedTypeId\n          bedCount: count\n          __typename\n        }\n        roomName: tag {\n          tag\n          translation\n          __typename\n        }\n        __typename\n      }\n      nbAllBeds\n      nbBathrooms\n      nbBedrooms\n      nbKitchens\n      nbLivingrooms\n      nbUnits\n      unitTypeNames {\n        translation\n        __typename\n      }\n      localizedArea {\n        localizedArea\n        unit\n        __typename\n      }\n      unitTypeId\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment NeedsProfileNeeds on SearchResultProperty {\n  needsProfileNeeds {\n    entity {\n      name\n      id\n      type\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment PropertyBlocks on SearchResultProperty {\n  blocks {\n    blockId {\n      roomId\n      occupancy\n      policyGroupId\n      packageId\n      mealPlanId\n      bundleId\n      __typename\n    }\n    finalPrice {\n      amount\n      currency\n      __typename\n    }\n    originalPrice {\n      amount\n      currency\n      __typename\n    }\n    onlyXLeftMessage {\n      tag\n      variables {\n        key\n        value\n        __typename\n      }\n      translation\n      __typename\n    }\n    freeCancellationUntil\n    hasCrib\n    blockMatchTags {\n      childStaysForFree\n      freeStayChildrenAges\n      __typename\n    }\n    thirdPartyInventoryContext {\n      isTpiBlock\n      __typename\n    }\n    bundle @include(if: $includeBundle) {\n      highlightedText\n      generatedName\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment PriceDisplayInfoIrene on PriceDisplayInfoIrene {\n  badges {\n    name {\n      translation\n      __typename\n    }\n    tooltip {\n      translation\n      __typename\n    }\n    style\n    identifier\n    __typename\n  }\n  chargesInfo {\n    translation\n    __typename\n  }\n  displayPrice {\n    copy {\n      translation\n      __typename\n    }\n    amountPerStay {\n      amount\n      amountRounded\n      amountUnformatted\n      currency\n      __typename\n    }\n    amountPerStayHotelCurr {\n      amount\n      amountRounded\n      amountUnformatted\n      currency\n      __typename\n    }\n    __typename\n  }\n  averagePricePerNight {\n    amount\n    amountRounded\n    amountUnformatted\n    currency\n    __typename\n  }\n  priceBeforeDiscount {\n    copy {\n      translation\n      __typename\n    }\n    amountPerStay {\n      amount\n      amountRounded\n      amountUnformatted\n      currency\n      __typename\n    }\n    __typename\n  }\n  rewards {\n    rewardsList {\n      termsAndConditions\n      amountPerStay {\n        amount\n        amountRounded\n        amountUnformatted\n        currency\n        __typename\n      }\n      breakdown {\n        productType\n        amountPerStay {\n          amount\n          amountRounded\n          amountUnformatted\n          currency\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    rewardsAggregated {\n      amountPerStay {\n        amount\n        amountRounded\n        amountUnformatted\n        currency\n        __typename\n      }\n      copy {\n        translation\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  useRoundedAmount\n  discounts {\n    amount {\n      amount\n      amountRounded\n      amountUnformatted\n      currency\n      __typename\n    }\n    name {\n      translation\n      __typename\n    }\n    description {\n      translation\n      __typename\n    }\n    itemType\n    productId\n    __typename\n  }\n  excludedCharges {\n    excludeChargesAggregated {\n      copy {\n        translation\n        __typename\n      }\n      amountPerStay {\n        amount\n        amountRounded\n        amountUnformatted\n        currency\n        __typename\n      }\n      __typename\n    }\n    excludeChargesList {\n      chargeMode\n      chargeInclusion\n      chargeType\n      amountPerStay {\n        amount\n        amountRounded\n        amountUnformatted\n        currency\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  taxExceptions {\n    shortDescription {\n      translation\n      __typename\n    }\n    longDescription {\n      translation\n      __typename\n    }\n    __typename\n  }\n  displayConfig {\n    key\n    value\n    __typename\n  }\n  serverTranslations {\n    key\n    value\n    __typename\n  }\n  __typename\n}\n\nfragment BookerExperienceData on SearchResultProperty {\n  bookerExperienceContentUIComponentProps {\n    ... on BookerExperienceContentLoyaltyBadgeListProps {\n      badges {\n        amount\n        variant\n        key\n        title\n        hidePopover\n        popover\n        tncMessage\n        tncUrl\n        logoSrc\n        logoAlt\n        __typename\n      }\n      __typename\n    }\n    ... on BookerExperienceContentFinancialBadgeProps {\n      paymentMethod\n      backgroundColor\n      hideAccepted\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment TopPhotos on SearchResultProperty {\n  topPhotos {\n    highResUrl {\n      relativeUrl\n      __typename\n    }\n    lowResUrl {\n      relativeUrl\n      __typename\n    }\n    highResJpegUrl {\n      relativeUrl\n      __typename\n    }\n    lowResJpegUrl {\n      relativeUrl\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CardLabels on SearchResultProperty {\n  cardLabels {\n    label {\n      text\n      __typename\n    }\n    style\n    __typename\n  }\n  __typename\n}\n\nfragment PersonalizedPhotos on SearchResultProperty {\n  personalizedPhotos {\n    highResUrl {\n      relativeUrl\n      __typename\n    }\n    lowResUrl {\n      relativeUrl\n      __typename\n    }\n    highResJpegUrl {\n      relativeUrl\n      __typename\n    }\n    lowResJpegUrl {\n      relativeUrl\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment SearchMetadata on SearchMeta {\n  availabilityInfo {\n    hasLowAvailability\n    unavailabilityPercent\n    totalAvailableNotAutoextended\n    totalAutoextendedAvailable\n    __typename\n  }\n  boundingBoxes {\n    swLat\n    swLon\n    neLat\n    neLon\n    type\n    __typename\n  }\n  childrenAges\n  dates {\n    checkin\n    checkout\n    lengthOfStayInDays\n    __typename\n  }\n  destId\n  destType\n  guessedLocation {\n    destId\n    destType\n    destName\n    __typename\n  }\n  maxLengthOfStayInDays\n  nbRooms\n  nbAdults\n  nbChildren\n  userHasSelectedFilters\n  customerValueStatus\n  isAffiliateBookingOwned\n  affiliatePartnerChannelId\n  affiliateVerticalType\n  geniusLevel\n  __typename\n}\n\nfragment SearchResultsBreadcrumb on SearchResultsBreadcrumb {\n  destId\n  destType\n  name\n  __typename\n}\n\nfragment SorterFields on SorterOption {\n  type: name\n  captionTranslationTag {\n    translation\n    __typename\n  }\n  tooltipTranslationTag {\n    translation\n    __typename\n  }\n  isSelected: selected\n  __typename\n}\n\nfragment TripTypesData on TripTypes {\n  beach {\n    isBeachUfi\n    isEnabledBeachUfi\n    __typename\n  }\n  ski {\n    isSkiExperience\n    isSkiScaleUfi\n    __typename\n  }\n  __typename\n}\n\nfragment ZeroResultsSection on ZeroResultsSection {\n  title {\n    text\n    __typename\n  }\n  primaryAction {\n    text {\n      text\n      __typename\n    }\n    action {\n      name\n      __typename\n    }\n    __typename\n  }\n  paragraphs {\n    text\n    __typename\n  }\n  type\n  __typename\n}\n\nfragment PreviousSearches on PreviousSearch {\n  childrenAges\n  __typename\n}\n\nfragment MerchRegionIrene on MerchComponentsResultIrene {\n  regions {\n    id\n    components {\n      ... on PromotionalBannerIrene {\n        promotionalBannerCampaignId\n        contentArea {\n          title {\n            ... on PromotionalBannerSimpleTitleIrene {\n              value\n              __typename\n            }\n            __typename\n          }\n          subTitle {\n            ... on PromotionalBannerSimpleSubTitleIrene {\n              value\n              __typename\n            }\n            __typename\n          }\n          caption {\n            ... on PromotionalBannerSimpleCaptionIrene {\n              value\n              __typename\n            }\n            ... on PromotionalBannerCountdownCaptionIrene {\n              campaignEnd\n              __typename\n            }\n            __typename\n          }\n          buttons {\n            variant\n            cta {\n              ariaLabel\n              text\n              targetLanding {\n                ... on OpenContextSheet {\n                  sheet {\n                    ... on WebContextSheet {\n                      title\n                      body {\n                        items {\n                          ... on ContextSheetTextItem {\n                            text\n                            __typename\n                          }\n                          ... on ContextSheetList {\n                            items {\n                              text\n                              __typename\n                            }\n                            __typename\n                          }\n                          __typename\n                        }\n                        __typename\n                      }\n                      buttons {\n                        variant\n                        cta {\n                          text\n                          ariaLabel\n                          targetLanding {\n                            ... on DirectLinkLanding {\n                              urlPath\n                              queryParams {\n                                name\n                                value\n                                __typename\n                              }\n                              __typename\n                            }\n                            ... on LoginLanding {\n                              stub\n                              __typename\n                            }\n                            ... on DeeplinkLanding {\n                              urlPath\n                              queryParams {\n                                name\n                                value\n                                __typename\n                              }\n                              __typename\n                            }\n                            ... on ResolvedLinkLanding {\n                              url\n                              __typename\n                            }\n                            __typename\n                          }\n                          __typename\n                        }\n                        __typename\n                      }\n                      __typename\n                    }\n                    __typename\n                  }\n                  __typename\n                }\n                ... on SearchResultsLandingIrene {\n                  destType\n                  destId\n                  checkin\n                  checkout\n                  nrAdults\n                  nrChildren\n                  childrenAges\n                  nrRooms\n                  filters {\n                    name\n                    value\n                    __typename\n                  }\n                  __typename\n                }\n                ... on DirectLinkLandingIrene {\n                  urlPath\n                  queryParams {\n                    name\n                    value\n                    __typename\n                  }\n                  __typename\n                }\n                ... on LoginLandingIrene {\n                  stub\n                  __typename\n                }\n                ... on DeeplinkLandingIrene {\n                  urlPath\n                  queryParams {\n                    name\n                    value\n                    __typename\n                  }\n                  __typename\n                }\n                ... on SorterLandingIrene {\n                  sorterName\n                  __typename\n                }\n                __typename\n              }\n              __typename\n            }\n            __typename\n          }\n          __typename\n        }\n        designVariant {\n          ... on DesktopPromotionalFullBleedImageIrene {\n            image: image {\n              id\n              url(width: 1628, height: 304)\n              alt\n              overlayGradient\n              primaryColorHex\n              __typename\n            }\n            colorScheme\n            signature\n            __typename\n          }\n          ... on DesktopPromotionalImageLeftIrene {\n            imageOpt: image {\n              id\n              url(width: 248, height: 248)\n              alt\n              overlayGradient\n              primaryColorHex\n              __typename\n            }\n            colorScheme\n            signature\n            __typename\n          }\n          ... on DesktopPromotionalImageRightIrene {\n            imageOpt: image {\n              id\n              url(width: 248, height: 248)\n              alt\n              overlayGradient\n              primaryColorHex\n              __typename\n            }\n            colorScheme\n            signature\n            __typename\n          }\n          ... on MdotPromotionalFullBleedImageIrene {\n            image: image {\n              id\n              url(width: 718, height: 284)\n              alt\n              overlayGradient\n              primaryColorHex\n              __typename\n            }\n            colorScheme\n            signature\n            __typename\n          }\n          ... on MdotPromotionalImageLeftIrene {\n            imageOpt: image {\n              id\n              url(width: 128, height: 128)\n              alt\n              overlayGradient\n              primaryColorHex\n              __typename\n            }\n            colorScheme\n            signature\n            __typename\n          }\n          ... on MdotPromotionalImageRightIrene {\n            imageOpt: image {\n              id\n              url(width: 128, height: 128)\n              alt\n              overlayGradient\n              primaryColorHex\n              __typename\n            }\n            colorScheme\n            signature\n            __typename\n          }\n          ... on MdotPromotionalIllustrationLeftIrene {\n            imageOpt: image {\n              id\n              url(width: 200, height: 200)\n              alt\n              overlayGradient\n              primaryColorHex\n              __typename\n            }\n            colorScheme\n            signature\n            __typename\n          }\n          ... on MdotPromotionalIllustrationRightIrene {\n            imageOpt: image {\n              id\n              url(width: 200, height: 200)\n              alt\n              overlayGradient\n              primaryColorHex\n              __typename\n            }\n            colorScheme\n            signature\n            __typename\n          }\n          ... on MdotPromotionalImageTopIrene {\n            colorScheme\n            signature\n            __typename\n          }\n          __typename\n        }\n        __typename\n      }\n      ... on MerchCarouselIrene @include(if: $carouselLowCodeExp) {\n        carouselCampaignId\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment VisualFiltersGroup on VisualFiltersGroup {\n  groupId: id\n  position\n  title {\n    text\n    __typename\n  }\n  visualFilters {\n    title {\n      text\n      __typename\n    }\n    description {\n      text\n      __typename\n    }\n    photoUrl\n    action {\n      name\n      context {\n        key\n        value\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment PropertyUspBadges on SearchResultProperty {\n  propertyUspBadges {\n    name\n    translatedName\n    facilityId\n    __typename\n  }\n  __typename\n}\n',
}


def booking_data():
    try:
        all_hotels = []
        offset = 0
        rows_per_page = 25
        total_results = None

        while True:
            json_data_copy = json.loads(json.dumps(json_data))
            json_data_copy['variables']['input']['pagination']['offset'] = offset
            json_data_copy['variables']['input']['pagination']['rowsPerPage'] = rows_per_page

            response = requests.post('https://www.booking.com/dml/graphql', params=params, cookies=cookies,
                                     headers=headers, json=json_data_copy)

            if response.status_code != 200:
                print(f"Request failed with status code: {response.status_code}")
                break

            json_response = response.json()

            if not json_response or not json_response.get('data'):
                print("No data in response")
                break

            search_queries = json_response.get('data', {}).get('searchQueries', {})
            if not search_queries:
                break

            search = search_queries.get('search', {})
            results = search.get('results', [])
            pagination_info = search.get('pagination', {})

            if not results:
                break

            if total_results is None:
                total_results = pagination_info.get('nbResultsTotal', 0)
                print(f"Total hotels to fetch: {total_results}")

            for result in results:
                if not result:
                    continue

                hotel_info = {}

                try:
                    hotel_info['hotel_name'] = result.get('displayName', {}).get('text', '') if result.get(
                        'displayName') else ''

                    location_data = result.get('location', {}) or {}
                    display_location = location_data.get('displayLocation', '')
                    popular_district = location_data.get('popularFreeDistrictName', '')
                    if popular_district and popular_district != 'None':
                        hotel_info['location'] = f"{display_location} ({popular_district})"
                    else:
                        hotel_info['location'] = display_location

                    hotel_info['distance_from_downtown'] = location_data.get('mainDistance', '')

                    basic_data = result.get('basicPropertyData', {}) or {}
                    review_data = basic_data.get('reviewScore', {}) or {}
                    hotel_info['review_score'] = review_data.get('score', 0)
                    hotel_info['review_count'] = review_data.get('reviewCount', 0)

                    matching_config = result.get('matchingUnitConfigurations', {}) or {}
                    unit_configs = matching_config.get('unitConfigurations', [])
                    if unit_configs:
                        hotel_info['room_type'] = unit_configs[0].get('name', '') if unit_configs[0] else ''

                        bed_configs = unit_configs[0].get('bedConfigurations', []) if unit_configs[0] else []
                        if bed_configs and bed_configs[0]:
                            beds = bed_configs[0].get('beds', [])
                            bed_descriptions = []
                            bed_type_mapping = {
                                1: "single bed",
                                2: "double bed",
                                3: "king bed",
                                4: "queen bed",
                                5: "sofa bed",
                                6: "bunk bed"
                            }
                            for bed in beds:
                                if bed:
                                    bed_type = bed.get('type')
                                    count = bed.get('count', 1)
                                    bed_name = bed_type_mapping.get(bed_type, f"bed type {bed_type}")
                                    if count > 1:
                                        bed_descriptions.append(f"{count} {bed_name}s")
                                    else:
                                        bed_descriptions.append(f"{count} {bed_name}")
                            hotel_info['bed_configuration'] = ', '.join(bed_descriptions)
                        else:
                            hotel_info['bed_configuration'] = ''
                    else:
                        hotel_info['room_type'] = ''
                        hotel_info['bed_configuration'] = ''

                    policies = result.get('policies', {}) or {}
                    hotel_info['cancellation_policy'] = "Free cancellation" if policies.get(
                        'showFreeCancellation') else "No free cancellation"
                    hotel_info['prepayment_policy'] = "No prepayment needed – pay at the property" if policies.get(
                        'showNoPrepayment') else "Prepayment required"

                    price_info = result.get('priceDisplayInfoIrene', {}) or {}
                    price_before = price_info.get('priceBeforeDiscount', {}) or {}
                    amount_before = price_before.get('amountPerStay', {}) or {}
                    if amount_before.get('amount'):
                        hotel_info['original_price'] = str(amount_before.get('amount', '')).replace('₹\xa0', '₹ ')
                    else:
                        hotel_info['original_price'] = ''

                    display_price = price_info.get('displayPrice', {}) or {}
                    amount_current = display_price.get('amountPerStay', {}) or {}
                    if amount_current.get('amount'):
                        hotel_info['current_price'] = str(amount_current.get('amount', '')).replace('₹\xa0', '₹ ')
                    else:
                        hotel_info['current_price'] = ''

                    charges_info = price_info.get('chargesInfo', {}).get('translation', '')
                    if charges_info and charges_info != 'None':
                        hotel_info['taxes_and_fees'] = str(charges_info).replace('₹\xa0', '₹ ')
                    else:
                        hotel_info['taxes_and_fees'] = ''

                    hotel_info['star_rating'] = basic_data.get('starRating', {}).get('value', 0) if basic_data.get(
                        'starRating') else 0

                    accommodation_type_id = basic_data.get('accommodationTypeId', 0)
                    type_mapping = {
                        204: "Hotel",
                        201: "Apartment",
                        202: "Guest House",
                        203: "Hostel",
                        205: "Resort",
                        206: "Villa",
                        207: "Bed and Breakfast",
                        208: "Campsite",
                        209: "Chalet",
                        210: "Farm Stay"
                    }
                    hotel_info['property_type'] = type_mapping.get(accommodation_type_id, "Hotel")

                    amenities = []
                    meal_plan = result.get('mealPlanIncluded', {}) or {}
                    if meal_plan:
                        meal_plan_type = meal_plan.get('mealPlanType', '')
                        meal_plan_text = meal_plan.get('text', '')
                        if meal_plan_type == 'MEAL_PLAN' and 'breakfast' in str(meal_plan_text).lower():
                            amenities.append("Breakfast included")
                    hotel_info['amenities'] = amenities

                    blocks = result.get('blocks', [])
                    if blocks and blocks[0]:
                        hotel_info['free_cancellation_until'] = blocks[0].get('freeCancellationUntil', '')
                        message = blocks[0].get('onlyXLeftMessage', {})
                        if message:
                            hotel_info['available_rooms'] = message.get('translation', '')
                        else:
                            hotel_info['available_rooms'] = ''
                    else:
                        hotel_info['free_cancellation_until'] = ''
                        hotel_info['available_rooms'] = ''

                    location_details = basic_data.get('location', {}) or {}
                    hotel_info['address'] = location_details.get('address', '')
                    hotel_info['latitude'] = location_details.get('latitude', 0)
                    hotel_info['longitude'] = location_details.get('longitude', 0)


                    all_hotels.append(hotel_info)

                except Exception as e:
                    print(f"Error processing hotel data: {e}")
                    continue

            print(f"Fetched {offset + len(results)} of {total_results} hotels")

            if offset + rows_per_page >= total_results:
                break

            offset += rows_per_page
            time.sleep(1)

        if all_hotels:
            store_in_mongodb(all_hotels)

        return all_hotels

    except Exception as e:
        print(f"Error occurred in booking_data: {e}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == "__main__":
    hotels_data = booking_data()

    if hotels_data:
        print(f"\nTotal hotels extracted: {len(hotels_data)}")
    else:
        print("No data extracted.")







