import requests
from pymongo import MongoClient
import json
import pydash
import os,datetime

date_str = datetime.datetime.now().strftime("%Y-%m-%d")
mydir = fr'D:\PageSave'
save_page = fr'{mydir}\Agoda\{date_str}'
os.makedirs(save_page, exist_ok=True)

client = MongoClient("mongodb://localhost:27017/")
db = client["Agoda"]
collection = db["Agoda_hotel_sample"]

cookies = {
    't_pp': 'yasCOoYYZGoDztjJ:mSgS/oTXMzDOsmayL6BAaA==:aqnFyWJWIr8Sm1USK5zxpmIdHtmDMDy8ZavLizqf8G6pk/QzIddLn4b0CTXuDCtzeePd+srSCUR/2CIEmWuDjC38ynunRKKI0fTCDd6hNfBv16b+A92C1j49GpmWYkKQ2Iytn1qYKHZuoXzNTkCCPDkVcwcgukHjuzMk1F4WFg3nuyA5qKudvgibqpbSZ3VTKXWnFhPdRglBGkJL954pbsU6ZBkGo7pQg/X8cn1/JQF7',
    'agoda.user.03': 'UserId=4336b2ea-26bd-41a8-bc37-6b7b4406a921',
    'ASP.NET_SessionId': 'axlmxgp35l0lp1w0jdkuowm4',
    'agoda.prius': 'PriusID=0&PointsMaxTraffic=Agoda',
    'agoda.version.03': 'CookieId=de499079-62f7-45e8-a915-2bb7341bcbf6&CuLang=15&DLang=en-in&CurLabel=INR',
    'agoda.landings': '1922885|6f147157-60b8-459f-af1a-9935d44970e9||axlmxgp35l0lp1w0jdkuowm4|2026-01-19T15:58:35|True|19----1922885|6f147157-60b8-459f-af1a-9935d44970e9|CjwKCAiAybfLBhAjEiwAI0mBBvIY4ROWpW1UvJokwZj5vawuXoIGOJ875cutaHyDCuOj5wqGN3E8ghoC704QAvD_BwE|axlmxgp35l0lp1w0jdkuowm4|2026-01-19T15:58:37|True|20----1922885|6f147157-60b8-459f-af1a-9935d44970e9|CjwKCAiAybfLBhAjEiwAI0mBBvIY4ROWpW1UvJokwZj5vawuXoIGOJ875cutaHyDCuOj5wqGN3E8ghoC704QAvD_BwE|axlmxgp35l0lp1w0jdkuowm4|2026-01-19T15:58:37|True|99',
    'agoda.price.01': 'PriceView=1',
    'xsrf_token': 'CfDJ8Dkuqwv-0VhLoFfD8dw7lYzLVE90wMg5WVju_SBy5Y31u4klMQcoPo-T0bWVdENHpFKj5a7bNnx1w2z9BF6PUz1zZ09BEHL9IVkpe_hSUkqUlJhxZ5L8r1cfL9lHZ1wEyR50TYG0V3BjcT-dQTcwPPE',
    'tealiumEnable': 'true',
    '_ab50group': 'GroupA',
    '_40-40-20Split': 'Group40B',
    't_rc': 't=5&8ETD+1m6XA3NQYm7DVQvpQ=1',
    'agoda.consent': 'IN||2026-01-19 08:58:53Z',
    '_gid': 'GA1.2.1686292478.1768813146',
    'FPID': 'FPID2.2.jcOb%2Bf7zV%2BWt0d0VdbIeOxi9GD914JSchSHNFWIOrzw%3D.1768813146',
    'FPLC': '7%2BBFR2%2FfkQ%2BPFzx3OOzZzCVdfRvRLiridYddlOojLuQq0wUj%2BWUpo3WHyNuo3y1xurctDnKZ0BZmQ3PGg0kuY45iP3L5xJn2QepSw3hJoQ%2FgV%2B3vtJlTFVdYUheUsg%3D%3D',
    '_fbp': 'fb.1.1768813158290.45777446520166478',
    'agoda.familyMode': 'Mode=0',
    '__gads': 'ID=d34ecaeb1dffd1f4:T=1768813179:RT=1768814866:S=ALNI_MaIz05DmlQ_gPLGmzYhlOkfN5-Oag',
    '__gpi': 'UID=000011e79a68741a:T=1768813179:RT=1768814866:S=ALNI_MYXbc_Xugfa9YA-Kj4OoNyVjj1zrg',
    '_gcl_aw': 'GCL.1768814869.CjwKCAiAybfLBhAjEiwAI0mBBvIY4ROWpW1UvJokwZj5vawuXoIGOJ875cutaHyDCuOj5wqGN3E8ghoC704QAvD_BwE',
    'utag_main': 'v_id:019bd57a55ee00590388d7d89a800506f016206700978$_sn:1$_se:14$_ss:0$_st:1768816669473$ses_id:1768813123061%3Bexp-session$_pn:7%3Bexp-session',
    '_ga': 'GA1.2.2094896588.1768813146',
    '_gac_UA-6446424-30': '1.1768814870.CjwKCAiAybfLBhAjEiwAI0mBBvIY4ROWpW1UvJokwZj5vawuXoIGOJ875cutaHyDCuOj5wqGN3E8ghoC704QAvD_BwE',
    '_uetsid': '22604540f51511f0ba24b95f60fcccc6|uemk36|2|g2u|0|2210',
    'cto_bundle': 'hthy_19neUk4eWVGTWwxTlhlcCUyRmN2THVFT1RZU0RQQ1RXd3I4RlRxNjNlSmwyNXpucnklMkZXdWlWaDBJSjJDWnBvVVk2NVNsTGROY1BSWXZzZmh0JTJCTFo5ejVhVzdYcHRrd1pEeDV2bVZUdEN3QWJRek1vdGl1S25qeTBFOFdxVjZBTXRiS01YSW5CRms4UTFIMWcza291Y3glMkZjQSUzRCUzRA',
    '_gcl_au': '1.2.1890818874.1768813135',
    '_ga_C07L4VP9DZ': 'GS2.2.s1768813159$o1$g1$t1768814871$j60$l0$h0',
    '_uetvid': '22607f10f51511f0a21f252bfb134979|1ls6o13|1768815601899|11|1|bat.bing.com/p/conversions/c/i',
    'agoda.search.01': 'SHist=1$6613$9158$1$1$2$0$0$1768813669$$0|1$318$9158$1$1$2$0$0$1768815657$$0&H=',
    'agoda.analytics': 'Id=-1712060009476783780&Signature=-7358581465774692940&Expiry=1768819257890',
    '_ga_T408Z268D2': 'GS2.1.s1768813152$o1$g1$t1768815658$j1$l0$h48870960',
}

headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9,hi;q=0.8',
    'access-control-max-age': '7200',
    'ag-analytics-session-id': '-1712060009476783780',
    'ag-cid': '1922885',
    'ag-correlation-id': '3aadba9f-999a-4375-aebf-5be73a2170b0',
    'ag-debug-override-origin': 'IN',
    'ag-language-locale': 'en-in',
    'ag-page-type-id': '103',
    'ag-request-attempt': '1',
    'ag-request-id': '044bdd40-aec6-44d6-b61b-57aa6877ddc8',
    'ag-retry-attempt': '0',
    'content-type': 'application/json',
    'origin': 'https://www.agoda.com',
    'priority': 'u=1, i',
    'referer': 'https://www.agoda.com/en-in/search?guid=a96c1001-d51c-4815-8671-833b39b48c35&lastSearchedCity=318&asq=oSBZUdCJkTqIcAJrG1AX8Jufa9Vwpz6XltTHq4n%2B9gNpSLc%2BT%2BpB%2F8FnmmA8sOyAL%2B3H8LggHcgFT4xAzk%2BHGzH3C%2BMaP2%2FgMY8L5gp%2BYbf6yKXnnrKF51D%2Fw9my1XndFHR%2BvRnkhXZqZRRhx4z0%2BuKWkw%2BVR6ubBXVQogp%2B7J7T8qvqIdEjDDtXgHGSRn5D16gtTBiKNhSjT0nNsvMsukHb%2BKC2e3zym6tmyvlzCzM%3D&city=318&tick=639044368545&locale=en-in&ckuid=4336b2ea-26bd-41a8-bc37-6b7b4406a921&prid=0&gclid=CjwKCAiAybfLBhAjEiwAI0mBBvIY4ROWpW1UvJokwZj5vawuXoIGOJ875cutaHyDCuOj5wqGN3E8ghoC704QAvD_BwE&currency=INR&correlationId=5e0c681c-3771-43ab-92a4-6eaf505fd0d5&analyticsSessionId=-1712060009476783780&pageTypeId=103&realLanguageId=15&languageId=1&origin=IN&stateCode=GJ&cid=1922885&tag=6f147157-60b8-459f-af1a-9935d44970e9&userId=4336b2ea-26bd-41a8-bc37-6b7b4406a921&whitelabelid=1&loginLvl=0&storefrontId=3&currencyId=27&currencyCode=INR&htmlLanguage=en-in&cultureInfoName=en-in&machineName=sg-pc-6f-acm-web-user-7b65d7fcfb-m7rjb&trafficGroupId=5&trafficSubGroupId=122&aid=82361&useFullPageLogin=true&cttp=4&isRealUser=true&mode=production&browserFamily=Chrome&cdnDomain=agoda.net&checkIn=2026-01-28&checkOut=2026-01-29&rooms=1&adults=2&children=0&priceCur=INR&los=1&textToSearch=New+York+%28NY%29&travellerType=1&familyMode=off&ds=ZtHNiSXcD5HiqExY&productType=-1',
    'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    'x-gate-meta': 'MTc2ODgxNTY2MDY2MHw0MzM2YjJlYS0yNmJkLTQxYTgtYmMzNy02YjdiNDQwNmE5MjF8L2dyYXBocWwvc2VhcmNo',
    # 'cookie': 't_pp=yasCOoYYZGoDztjJ:mSgS/oTXMzDOsmayL6BAaA==:aqnFyWJWIr8Sm1USK5zxpmIdHtmDMDy8ZavLizqf8G6pk/QzIddLn4b0CTXuDCtzeePd+srSCUR/2CIEmWuDjC38ynunRKKI0fTCDd6hNfBv16b+A92C1j49GpmWYkKQ2Iytn1qYKHZuoXzNTkCCPDkVcwcgukHjuzMk1F4WFg3nuyA5qKudvgibqpbSZ3VTKXWnFhPdRglBGkJL954pbsU6ZBkGo7pQg/X8cn1/JQF7; agoda.user.03=UserId=4336b2ea-26bd-41a8-bc37-6b7b4406a921; ASP.NET_SessionId=axlmxgp35l0lp1w0jdkuowm4; agoda.prius=PriusID=0&PointsMaxTraffic=Agoda; agoda.version.03=CookieId=de499079-62f7-45e8-a915-2bb7341bcbf6&CuLang=15&DLang=en-in&CurLabel=INR; agoda.landings=1922885|6f147157-60b8-459f-af1a-9935d44970e9||axlmxgp35l0lp1w0jdkuowm4|2026-01-19T15:58:35|True|19----1922885|6f147157-60b8-459f-af1a-9935d44970e9|CjwKCAiAybfLBhAjEiwAI0mBBvIY4ROWpW1UvJokwZj5vawuXoIGOJ875cutaHyDCuOj5wqGN3E8ghoC704QAvD_BwE|axlmxgp35l0lp1w0jdkuowm4|2026-01-19T15:58:37|True|20----1922885|6f147157-60b8-459f-af1a-9935d44970e9|CjwKCAiAybfLBhAjEiwAI0mBBvIY4ROWpW1UvJokwZj5vawuXoIGOJ875cutaHyDCuOj5wqGN3E8ghoC704QAvD_BwE|axlmxgp35l0lp1w0jdkuowm4|2026-01-19T15:58:37|True|99; agoda.price.01=PriceView=1; xsrf_token=CfDJ8Dkuqwv-0VhLoFfD8dw7lYzLVE90wMg5WVju_SBy5Y31u4klMQcoPo-T0bWVdENHpFKj5a7bNnx1w2z9BF6PUz1zZ09BEHL9IVkpe_hSUkqUlJhxZ5L8r1cfL9lHZ1wEyR50TYG0V3BjcT-dQTcwPPE; tealiumEnable=true; _ab50group=GroupA; _40-40-20Split=Group40B; t_rc=t=5&8ETD+1m6XA3NQYm7DVQvpQ=1; agoda.consent=IN||2026-01-19 08:58:53Z; _gid=GA1.2.1686292478.1768813146; FPID=FPID2.2.jcOb%2Bf7zV%2BWt0d0VdbIeOxi9GD914JSchSHNFWIOrzw%3D.1768813146; FPLC=7%2BBFR2%2FfkQ%2BPFzx3OOzZzCVdfRvRLiridYddlOojLuQq0wUj%2BWUpo3WHyNuo3y1xurctDnKZ0BZmQ3PGg0kuY45iP3L5xJn2QepSw3hJoQ%2FgV%2B3vtJlTFVdYUheUsg%3D%3D; _fbp=fb.1.1768813158290.45777446520166478; agoda.familyMode=Mode=0; __gads=ID=d34ecaeb1dffd1f4:T=1768813179:RT=1768814866:S=ALNI_MaIz05DmlQ_gPLGmzYhlOkfN5-Oag; __gpi=UID=000011e79a68741a:T=1768813179:RT=1768814866:S=ALNI_MYXbc_Xugfa9YA-Kj4OoNyVjj1zrg; _gcl_aw=GCL.1768814869.CjwKCAiAybfLBhAjEiwAI0mBBvIY4ROWpW1UvJokwZj5vawuXoIGOJ875cutaHyDCuOj5wqGN3E8ghoC704QAvD_BwE; utag_main=v_id:019bd57a55ee00590388d7d89a800506f016206700978$_sn:1$_se:14$_ss:0$_st:1768816669473$ses_id:1768813123061%3Bexp-session$_pn:7%3Bexp-session; _ga=GA1.2.2094896588.1768813146; _gac_UA-6446424-30=1.1768814870.CjwKCAiAybfLBhAjEiwAI0mBBvIY4ROWpW1UvJokwZj5vawuXoIGOJ875cutaHyDCuOj5wqGN3E8ghoC704QAvD_BwE; _uetsid=22604540f51511f0ba24b95f60fcccc6|uemk36|2|g2u|0|2210; cto_bundle=hthy_19neUk4eWVGTWwxTlhlcCUyRmN2THVFT1RZU0RQQ1RXd3I4RlRxNjNlSmwyNXpucnklMkZXdWlWaDBJSjJDWnBvVVk2NVNsTGROY1BSWXZzZmh0JTJCTFo5ejVhVzdYcHRrd1pEeDV2bVZUdEN3QWJRek1vdGl1S25qeTBFOFdxVjZBTXRiS01YSW5CRms4UTFIMWcza291Y3glMkZjQSUzRCUzRA; _gcl_au=1.2.1890818874.1768813135; _ga_C07L4VP9DZ=GS2.2.s1768813159$o1$g1$t1768814871$j60$l0$h0; _uetvid=22607f10f51511f0a21f252bfb134979|1ls6o13|1768815601899|11|1|bat.bing.com/p/conversions/c/i; agoda.search.01=SHist=1$6613$9158$1$1$2$0$0$1768813669$$0|1$318$9158$1$1$2$0$0$1768815657$$0&H=; agoda.analytics=Id=-1712060009476783780&Signature=-7358581465774692940&Expiry=1768819257890; _ga_T408Z268D2=GS2.1.s1768813152$o1$g1$t1768815658$j1$l0$h48870960',
}

json_data = {
    'operationName': 'citySearch',
    'variables': {
        'CitySearchRequest': {
            'cityId': 318,
            'searchRequest': {
                'searchCriteria': {
                    'isAllowBookOnRequest': True,
                    'bookingDate': '2026-01-19T09:41:00.613Z',
                    'checkInDate': '2026-01-28T00:00:00.000Z',
                    'localCheckInDate': '2026-01-28',
                    'los': 1,
                    'rooms': 1,
                    'adults': 2,
                    'children': 0,
                    'childAges': [],
                    'ratePlans': [],
                    'featureFlagRequest': {
                        'fetchNamesForTealium': True,
                        'fiveStarDealOfTheDay': True,
                        'isAllowBookOnRequest': False,
                        'showUnAvailable': True,
                        'showRemainingProperties': True,
                        'isMultiHotelSearch': False,
                        'enableAgencySupplyForPackages': True,
                        'flags': [
                            {
                                'feature': 'FamilyChildFriendlyPopularFilter',
                                'enable': True,
                            },
                            {
                                'feature': 'FamilyChildFriendlyPropertyTypeFilter',
                                'enable': True,
                            },
                            {
                                'feature': 'FamilyMode',
                                'enable': False,
                            },
                        ],
                        'enablePageToken': True,
                        'enableDealsOfTheDayFilter': False,
                        'isEnableSupplierFinancialInfo': False,
                        'citySearchIgnoreRoomsCountForNha': False,
                        'isFlexibleMultiRoomSearch': True,
                        'enableLuxuryHotelTSP': True,
                    },
                    'isUserLoggedIn': False,
                    'currency': 'INR',
                    'travellerType': 'Couple',
                    'isAPSPeek': False,
                    'enableOpaqueChannel': False,
                    'isEnabledPartnerChannelSelection': None,
                    'sorting': {
                        'sortField': 'Ranking',
                        'sortOrder': 'Desc',
                        'sortParams': None,
                    },
                    'requiredBasis': 'PRPN',
                    'requiredPrice': 'Exclusive',
                    'suggestionLimit': 0,
                    'synchronous': False,
                    'supplierPullMetadataRequest': None,
                    'isRoomSuggestionRequested': False,
                    'isAPORequest': False,
                    'hasAPOFilter': False,
                },
                'searchContext': {
                    'userId': '4336b2ea-26bd-41a8-bc37-6b7b4406a921',
                    'memberId': 0,
                    'locale': 'en-in',
                    'cid': 1922885,
                    'origin': 'IN',
                    'platform': 1,
                    'deviceTypeId': 1,
                    'experiments': {
                        'forceByVariant': None,
                        'forceByExperiment': [
                            {
                                'id': 'JGCW-204',
                                'variant': 'B',
                            },
                        ],
                    },
                    'isRetry': False,
                    'showCMS': False,
                    'storeFrontId': 3,
                    'pageTypeId': 103,
                    'whiteLabelKey': None,
                    'ipAddress': '152.58.60.161',
                    'endpointSearchType': 'CitySearch',
                    'trackSteps': None,
                    'searchId': 'e66af36d-ba28-4a1c-b79f-1400e3da31db',
                },
                'matrix': None,
                'matrixGroup': [
                    {
                        'matrixGroup': 'FoodOptions',
                        'size': 20,
                    },
                    {
                        'matrixGroup': 'AtmosphereIds',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'ReviewLocationScore',
                        'size': 3,
                    },
                    {
                        'matrixGroup': 'CityCenterDistance',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'RecommendedByDestinationCity',
                        'size': 10,
                    },
                    {
                        'matrixGroup': 'BusStationLandmarkIds',
                        'size': 20,
                    },
                    {
                        'matrixGroup': 'GroupedBedTypes',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'BeachAccessTypeIds',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'PopularForFamily',
                        'size': 5,
                    },
                    {
                        'matrixGroup': 'TrainStationLandmarkIds',
                        'size': 20,
                    },
                    {
                        'matrixGroup': 'KidsStayForFree',
                        'size': 5,
                    },
                    {
                        'matrixGroup': 'ProductType',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'HotelFacilities',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'PaymentOptions',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'HotelChainId',
                        'size': 10,
                    },
                    {
                        'matrixGroup': 'RoomBenefits',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'HotelAreaId',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'ReviewScore',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'MetroSubwayStationLandmarkIds',
                        'size': 20,
                    },
                    {
                        'matrixGroup': 'LandmarkSubTypeCategoryIds',
                        'size': 20,
                    },
                    {
                        'matrixGroup': 'AllGuestReviewBreakdown',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'AccommodationType',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'AffordableCategory',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'LandmarkIds',
                        'size': 10,
                    },
                    {
                        'matrixGroup': 'RoomAmenities',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'TripPurpose',
                        'size': 5,
                    },
                    {
                        'matrixGroup': 'NumberOfBedrooms',
                        'size': 100,
                    },
                    {
                        'matrixGroup': 'StarRatingWithLuxury',
                        'size': 20,
                    },
                ],
                'filterRequest': {
                    'idsFilters': [],
                    'rangeFilters': [],
                    'textFilters': [],
                },
                'page': {
                    'pageSize': 45,
                    'pageNumber': 1,
                    'pageToken': '',
                },
                'apoRequest': {
                    'apoPageSize': 10,
                },
                'searchHistory': None,
                'searchDetailRequest': {
                    'priceHistogramBins': 50,
                },
                'isTrimmedResponseRequested': False,
                'featuredAgodaHomesRequest': None,
                'featuredLuxuryHotelsRequest': None,
                'highlyRatedAgodaHomesRequest': {
                    'numberOfAgodaHomes': 30,
                    'minimumReviewScore': 7.5,
                    'minimumReviewCount': 3,
                    'accommodationTypes': [
                        28,
                        29,
                        30,
                        102,
                        103,
                        106,
                        107,
                        108,
                        109,
                        110,
                        114,
                        115,
                        120,
                        131,
                    ],
                    'sortVersion': 0,
                },
                'extraAgodaHomesRequest': None,
                'extraHotels': {
                    'extraHotelIds': [],
                    'enableFiltersForExtraHotels': False,
                },
                'rankingRequest': {
                    'isNhaKeywordSearch': False,
                },
                'rocketmilesRequestV2': None,
                'featuredPulsePropertiesRequest': {
                    'numberOfPulseProperties': 15,
                },
            },
        },
        'ContentSummaryRequest': {
            'context': {
                'rawUserId': '4336b2ea-26bd-41a8-bc37-6b7b4406a921',
                'memberId': 0,
                'userOrigin': 'IN',
                'locale': 'en-in',
                'forceExperimentsByIdNew': [
                    {
                        'key': 'JGCW-204',
                        'value': 'B',
                    },
                ],
                'apo': False,
                'searchCriteria': {
                    'cityId': 318,
                },
                'platform': {
                    'id': 1,
                },
                'storeFrontId': 3,
                'cid': '1922885',
                'occupancy': {
                    'numberOfAdults': 2,
                    'numberOfChildren': 0,
                    'travelerType': 2,
                    'checkIn': '2026-01-28T00:00:00.000Z',
                },
                'deviceTypeId': 1,
                'whiteLabelKey': '',
                'correlationId': '',
            },
            'summary': {
                'highlightedFeaturesOrderPriority': None,
                'includeHotelCharacter': True,
            },
            'reviews': {
                'commentary': None,
                'demographics': {
                    'providerIds': None,
                    'filter': {
                        'defaultProviderOnly': True,
                    },
                },
                'summaries': {
                    'providerIds': None,
                    'apo': True,
                    'limit': 1,
                    'travellerType': 2,
                },
                'cumulative': {
                    'providerIds': None,
                },
                'filters': None,
            },
            'images': {
                'page': None,
                'maxWidth': 0,
                'maxHeight': 0,
                'imageSizes': None,
                'indexOffset': None,
            },
            'rooms': {
                'images': None,
                'featureLimit': 0,
                'filterCriteria': None,
                'includeMissing': False,
                'includeSoldOut': False,
                'includeDmcRoomId': False,
                'soldOutRoomCriteria': None,
                'showRoomSize': True,
                'showRoomFacilities': True,
                'showRoomName': False,
            },
            'nonHotelAccommodation': True,
            'engagement': True,
            'highlights': {
                'maxNumberOfItems': 0,
                'images': {
                    'imageSizes': [
                        {
                            'key': 'full',
                            'size': {
                                'width': 0,
                                'height': 0,
                            },
                        },
                    ],
                },
            },
            'personalizedInformation': True,
            'localInformation': {
                'images': None,
            },
            'features': None,
            'rateCategories': True,
            'contentRateCategories': {
                'escapeRateCategories': {},
            },
            'synopsis': True,
        },
        'PricingSummaryRequest': {
            'cheapestOnly': True,
            'context': {
                'isAllowBookOnRequest': True,
                'abTests': [
                    {
                        'testId': 9021,
                        'abUser': 'B',
                    },
                    {
                        'testId': 9023,
                        'abUser': 'B',
                    },
                    {
                        'testId': 9024,
                        'abUser': 'B',
                    },
                    {
                        'testId': 9025,
                        'abUser': 'B',
                    },
                    {
                        'testId': 9027,
                        'abUser': 'B',
                    },
                    {
                        'testId': 9029,
                        'abUser': 'B',
                    },
                ],
                'clientInfo': {
                    'cid': 1922885,
                    'languageId': 1,
                    'languageUse': 1,
                    'origin': 'IN',
                    'platform': 1,
                    'searchId': 'e66af36d-ba28-4a1c-b79f-1400e3da31db',
                    'storefront': 3,
                    'userId': '4336b2ea-26bd-41a8-bc37-6b7b4406a921',
                    'ipAddress': '152.58.60.161',
                },
                'experiment': [
                    {
                        'name': 'JGCW-204',
                        'variant': 'B',
                    },
                ],
                'sessionInfo': {
                    'isLogin': False,
                    'memberId': 0,
                    'sessionId': 1,
                },
            },
            'isSSR': True,
            'pricing': {
                'bookingDate': '2026-01-19T09:41:00.585Z',
                'checkIn': '2026-01-28T00:00:00.000Z',
                'checkout': '2026-01-29T00:00:00.000Z',
                'localCheckInDate': '2026-01-28',
                'localCheckoutDate': '2026-01-29',
                'currency': 'INR',
                'details': {
                    'cheapestPriceOnly': False,
                    'itemBreakdown': False,
                    'priceBreakdown': False,
                },
                'featureFlag': [
                    'ClientDiscount',
                    'PriceHistory',
                    'VipPlatinum',
                    'RatePlanPromosCumulative',
                    'PromosCumulative',
                    'MixAndSave',
                    'APSPeek',
                    'StackChannelDiscount',
                    'AutoApplyPromos',
                    'EnableAgencySupplyForPackages',
                    'EnableCashback',
                    'CreditCardPromotionPeek',
                    'EnableCofundedCashback',
                    'DispatchGoLocalForInternational',
                    'EnableGoToTravelCampaign',
                    'EnableCashbackMildlyAggressiveDisplay',
                    'EnablePriceTrend',
                ],
                'features': {
                    'crossOutRate': False,
                    'isAPSPeek': False,
                    'isAllOcc': False,
                    'isApsEnabled': False,
                    'isIncludeUsdAndLocalCurrency': False,
                    'isMSE': True,
                    'isRPM2Included': True,
                    'maxSuggestions': 0,
                    'isEnableSupplierFinancialInfo': False,
                    'isLoggingAuctionData': False,
                    'newRateModel': False,
                    'overrideOccupancy': False,
                    'filterCheapestRoomEscapesPackage': False,
                    'priusId': 0,
                    'synchronous': False,
                    'enableRichContentOffer': True,
                    'showCouponAmountInUserCurrency': False,
                    'disableEscapesPackage': False,
                    'enablePushDayUseRates': False,
                    'enableDayUseCor': False,
                    'ignoreRoomsCountForNha': False,
                    'enableSuggestPriceExclusiveWithFees': True,
                },
                'filters': {
                    'cheapestRoomFilters': [],
                    'filterAPO': False,
                    'ratePlans': [
                        1,
                    ],
                    'secretDealOnly': False,
                    'suppliers': [],
                    'nosOfBedrooms': [],
                },
                'includedPriceInfo': False,
                'occupancy': {
                    'adults': 2,
                    'children': 0,
                    'childAges': [],
                    'rooms': 1,
                    'childrenTypes': [],
                },
                'supplierPullMetadata': {
                    'requiredPrecheckAccuracyLevel': 0,
                },
                'mseHotelIds': [],
                'mseClicked': '',
                'ppLandingHotelIds': [],
                'searchedHotelIds': [],
                'paymentId': -1,
                'externalLoyaltyRequest': None,
            },
            'suggestedPrice': 'Exclusive',
        },
        'PriceStreamMetaLabRequest': {
            'attributesId': [
                8,
                1,
                18,
                7,
                11,
                2,
                3,
            ],
        },
    },
    'query': 'query citySearch($CitySearchRequest: CitySearchRequest!, $ContentSummaryRequest: ContentSummaryRequest!, $PricingSummaryRequest: PricingRequestParameters, $PriceStreamMetaLabRequest: PriceStreamMetaLabRequest) {\n  citySearch(CitySearchRequest: $CitySearchRequest) {\n    featuredPulseProperties(ContentSummaryRequest: $ContentSummaryRequest, PricingSummaryRequest: $PricingSummaryRequest) {\n      propertyId\n      propertyResultType\n      pricing {\n        pulseCampaignMetadata {\n          promotionTypeId\n          webCampaignId\n          campaignTypeId\n          campaignBadgeText\n          campaignBadgeDescText\n          dealExpiryTime\n          showPulseMerchandise\n        }\n        isAvailable\n        isReady\n        suggestPriceType {\n          suggestPrice\n          applyType\n        }\n        offers {\n          roomOffers {\n            room {\n              pricing {\n                currency\n                price {\n                  perNight {\n                    exclusive {\n                      crossedOutPrice\n                      display\n                    }\n                    inclusive {\n                      crossedOutPrice\n                      display\n                    }\n                  }\n                  perRoomPerNight {\n                    exclusive {\n                      crossedOutPrice\n                      display\n                    }\n                    inclusive {\n                      crossedOutPrice\n                      display\n                    }\n                  }\n                }\n              }\n            }\n          }\n        }\n      }\n      content {\n        reviews {\n          contentReview {\n            isDefault\n            providerId\n            cumulative {\n              reviewCount\n              score\n            }\n          }\n          cumulative {\n            reviewCount\n            score\n          }\n        }\n        images {\n          hotelImages {\n            urls {\n              value\n            }\n          }\n        }\n        informationSummary {\n          hasHostExperience\n          displayName\n          rating\n          propertyLinks {\n            propertyPage\n          }\n          address {\n            country {\n              id\n            }\n            area {\n              name\n            }\n            city {\n              name\n            }\n          }\n          nhaSummary {\n            hostType\n          }\n        }\n      }\n    }\n    searchResult {\n      sortMatrix {\n        result {\n          fieldId\n          sorting {\n            sortField\n            sortOrder\n            sortParams {\n              id\n            }\n          }\n          display {\n            name\n          }\n          childMatrix {\n            fieldId\n            sorting {\n              sortField\n              sortOrder\n              sortParams {\n                id\n              }\n            }\n            display {\n              name\n            }\n            childMatrix {\n              fieldId\n              sorting {\n                sortField\n                sortOrder\n                sortParams {\n                  id\n                }\n              }\n              display {\n                name\n              }\n            }\n          }\n        }\n      }\n      searchInfo {\n        hasSecretDeal\n        isComplete\n        totalFilteredHotels\n        hasEscapesPackage\n        searchStatus {\n          searchCriteria {\n            checkIn\n          }\n          searchStatus\n        }\n        objectInfo {\n          objectName\n          cityName\n          cityEnglishName\n          countryId\n          countryEnglishName\n          mapLatitude\n          mapLongitude\n          mapZoomLevel\n          wlPreferredCityName\n          wlPreferredCountryName\n          cityId\n          cityCenterPolygon {\n            geoPoints {\n              lon\n              lat\n            }\n            touristAreaCenterPoint {\n              lon\n              lat\n            }\n          }\n        }\n      }\n      urgencyDetail {\n        urgencyScore\n      }\n      histogram {\n        bins {\n          numOfElements\n          upperBound {\n            perNightPerRoom\n            perPax\n          }\n        }\n      }\n      nhaProbability\n    }\n    properties(ContentSummaryRequest: $ContentSummaryRequest, PricingSummaryRequest: $PricingSummaryRequest, PriceStreamMetaLabRequest: $PriceStreamMetaLabRequest) {\n      propertyId\n      sponsoredDetail {\n        sponsoredType\n        trackingData\n        isShowSponsoredFlag\n      }\n      propertyResultType\n      content {\n        informationSummary {\n          hotelCharacter {\n            hotelTag {\n              name\n              symbol\n            }\n            hotelView {\n              name\n              symbol\n            }\n          }\n          propertyLinks {\n            propertyPage\n          }\n          atmospheres {\n            id\n            name\n          }\n          isSustainableTravel\n          localeName\n          defaultName\n          displayName\n          accommodationType\n          awardYear\n          hasHostExperience\n          nhaSummary {\n            hostPropertyCount\n          }\n          address {\n            countryCode\n            country {\n              id\n              name\n            }\n            city {\n              id\n              name\n            }\n            area {\n              id\n              name\n            }\n          }\n          propertyType\n          rating\n          agodaGuaranteeProgram\n          remarks {\n            renovationInfo {\n              renovationType\n              year\n            }\n          }\n          spokenLanguages {\n            id\n          }\n          geoInfo {\n            latitude\n            longitude\n          }\n        }\n        propertyEngagement {\n          lastBooking\n          peopleLooking\n          todayBooking\n        }\n        nonHotelAccommodation {\n          masterRooms {\n            noOfBathrooms\n            noOfBedrooms\n            noOfBeds\n            roomSizeSqm\n            highlightedFacilities\n          }\n          hostLevel {\n            id\n            name\n          }\n          supportedLongStay\n        }\n        facilities {\n          id\n        }\n        images {\n          hotelImages {\n            id\n            caption\n            providerId\n            urls {\n              key\n              value\n            }\n          }\n        }\n        reviews {\n          contentReview {\n            isDefault\n            providerId\n            demographics {\n              groups {\n                id\n                grades {\n                  id\n                  score\n                }\n              }\n            }\n            summaries {\n              recommendationScores {\n                recommendationScore\n              }\n              snippets {\n                countryId\n                countryCode\n                countryName\n                date\n                demographicId\n                demographicName\n                reviewer\n                reviewRating\n                snippet\n              }\n            }\n            cumulative {\n              reviewCount\n              score\n            }\n          }\n          cumulative {\n            reviewCount\n            score\n          }\n          cumulativeForHost {\n            hostAvgHotelReviewRating\n            hostHotelReviewTotalCount\n          }\n        }\n        familyFeatures {\n          hasChildrenFreePolicy\n          isFamilyRoom\n          hasMoreThanOneBedroom\n          isInterConnectingRoom\n          isInfantCottageAvailable\n          hasKidsPool\n          hasKidsClub\n        }\n        personalizedInformation {\n          childrenFreePolicy {\n            fromAge\n            toAge\n          }\n        }\n        localInformation {\n          landmarks {\n            transportation {\n              landmarkName\n              distanceInM\n            }\n            topLandmark {\n              landmarkName\n              distanceInM\n            }\n            beach {\n              landmarkName\n              distanceInM\n            }\n          }\n          hasAirportTransfer\n        }\n        highlight {\n          cityCenter {\n            distanceFromCityCenter\n          }\n          favoriteFeatures {\n            features {\n              id\n              title\n              category\n            }\n          }\n          hasNearbyPublicTransportation\n        }\n        rateCategories {\n          escapeRateCategories {\n            rateCategoryId\n            localizedRateCategoryName\n          }\n        }\n      }\n      soldOut {\n        soldOutPrice {\n          averagePrice\n        }\n      }\n      pricing {\n        pulseCampaignMetadata {\n          promotionTypeId\n          webCampaignId\n          campaignTypeId\n          campaignBadgeText\n          campaignBadgeDescText\n          dealExpiryTime\n          showPulseMerchandise\n        }\n        isAvailable\n        isReady\n        benefits\n        cheapestRoomOffer {\n          agodaCash {\n            showBadge\n            giftcardGuid\n            dayToEarn\n            earnId\n            percentage\n            expiryDay\n          }\n          cashback {\n            cashbackGuid\n            showPostCashbackPrice\n            cashbackVersion\n            percentage\n            earnId\n            dayToEarn\n            expiryDay\n            cashbackType\n            appliedCampaignName\n          }\n        }\n        isEasyCancel\n        isInsiderDeal\n        suggestPriceType {\n          suggestPrice\n        }\n        roomBundle {\n          bundleId\n          bundleType\n          saveAmount {\n            perNight {\n              ...Fragg11j34798ca4i47gig7e\n            }\n          }\n        }\n        pointmax {\n          channelId\n          point\n        }\n        priceChange {\n          changePercentage\n          searchDate\n        }\n        payment {\n          cancellation {\n            cancellationType\n            freeCancellationDate\n          }\n          payLater {\n            isEligible\n          }\n          payAtHotel {\n            isEligible\n          }\n          noCreditCard {\n            isEligible\n          }\n          taxReceipt {\n            isEligible\n          }\n        }\n        cheapestStayPackageRatePlans {\n          stayPackageType\n          ratePlanId\n        }\n        pricingMessages {\n          location\n          ids\n        }\n        suppliersSummaries {\n          id\n          supplierHotelId\n        }\n        supplierInfo {\n          id\n          name\n          isAgodaBand\n        }\n        childPolicy {\n          freeChildren\n        }\n        growthProgramInfo {\n          badges\n        }\n        offers {\n          bundleType\n          bundleDetail {\n            bundleSegmentRoomIdentifiers {\n              quantity\n            }\n          }\n          roomOffers {\n            room {\n              extraPriceInfo {\n                displayPriceWithSurchargesPRPN\n                corDisplayPriceWithSurchargesPRPN\n              }\n              availableRooms\n              isPromoEligible\n              promotions {\n                typeId\n                promotionDiscount {\n                  value\n                }\n                isRatePlanAsPromotion\n                cmsTypeId\n                description\n              }\n              consolidatedAppliedDiscount {\n                totalDiscountJacketMessage\n                breakdowns {\n                  title\n                }\n              }\n              bookingDuration {\n                unit\n                value\n              }\n              supplierId\n              corSummary {\n                hasCor\n                corType\n                isOriginal\n                hasOwnCOR\n                isBlacklistedCor\n              }\n              localVoucher {\n                currencyCode\n                amount\n              }\n              packaging {\n                token {\n                  clientToken\n                  interSystemToken\n                }\n                products {\n                  refId\n                  info {\n                    type\n                    offerType\n                    identifier {\n                      key\n                      value\n                    }\n                  }\n                  pricingItems {\n                    currency\n                    display {\n                      perPax {\n                        type\n                        allInclusive {\n                          chargeTotal\n                          specialPriceAndSaving {\n                            targetPrice\n                            saving {\n                              amount\n                            }\n                          }\n                          crossedOut\n                        }\n                        exclusive {\n                          chargeTotal\n                          specialPriceAndSaving {\n                            targetPrice\n                            saving {\n                              amount\n                            }\n                          }\n                          crossedOut\n                        }\n                      }\n                      perBook {\n                        type\n                        allInclusive {\n                          chargeTotal\n                          specialPriceAndSaving {\n                            targetPrice\n                            saving {\n                              amount\n                            }\n                          }\n                          crossedOut\n                        }\n                        exclusive {\n                          chargeTotal\n                          specialPriceAndSaving {\n                            targetPrice\n                            saving {\n                              amount\n                            }\n                          }\n                          crossedOut\n                        }\n                      }\n                      perRoomPerNight {\n                        allInclusive {\n                          chargeTotal\n                          specialPriceAndSaving {\n                            targetPrice\n                            saving {\n                              amount\n                            }\n                          }\n                          crossedOut\n                        }\n                        exclusive {\n                          chargeTotal\n                          specialPriceAndSaving {\n                            targetPrice\n                            saving {\n                              amount\n                            }\n                          }\n                          crossedOut\n                        }\n                      }\n                    }\n                  }\n                }\n                pricing {\n                  display {\n                    perBook {\n                      total {\n                        allInclusive {\n                          specialPriceAndSaving {\n                            targetPrice\n                            saving {\n                              amount\n                            }\n                          }\n                          crossedOut\n                          channelSaving {\n                            amount\n                          }\n                          totalSaving {\n                            amount\n                          }\n                          original\n                          chargeTotal\n                        }\n                        exclusive {\n                          specialPriceAndSaving {\n                            targetPrice\n                            saving {\n                              amount\n                            }\n                          }\n                          crossedOut\n                          channelSaving {\n                            amount\n                          }\n                          totalSaving {\n                            amount\n                          }\n                          original\n                          chargeTotal\n                        }\n                      }\n                      differential {\n                        allInclusive {\n                          chargeTotal\n                        }\n                        exclusive {\n                          chargeTotal\n                        }\n                      }\n                    }\n                    perPax {\n                      total {\n                        allInclusive {\n                          crossedOut\n                          channelSaving {\n                            amount\n                          }\n                          totalSaving {\n                            amount\n                          }\n                          original\n                          chargeTotal\n                        }\n                        exclusive {\n                          crossedOut\n                          channelSaving {\n                            amount\n                          }\n                          totalSaving {\n                            amount\n                          }\n                          original\n                          chargeTotal\n                        }\n                      }\n                      differential {\n                        allInclusive {\n                          chargeTotal\n                        }\n                        exclusive {\n                          chargeTotal\n                        }\n                      }\n                    }\n                  }\n                }\n              }\n              pricing {\n                currency\n                price {\n                  perNight {\n                    exclusive {\n                      display\n                      cashbackPrice\n                      displayAfterCashback\n                      originalPrice\n                    }\n                    inclusive {\n                      display\n                      cashbackPrice\n                      displayAfterCashback\n                      originalPrice\n                    }\n                  }\n                  perBook {\n                    exclusive {\n                      display\n                      cashbackPrice\n                      displayAfterCashback\n                      rebatePrice\n                      originalPrice\n                      autoAppliedPromoDiscount\n                    }\n                    inclusive {\n                      display\n                      cashbackPrice\n                      displayAfterCashback\n                      rebatePrice\n                      originalPrice\n                      autoAppliedPromoDiscount\n                    }\n                  }\n                  perRoomPerNight {\n                    exclusive {\n                      display\n                      crossedOutPrice\n                      cashbackPrice\n                      displayAfterCashback\n                      rebatePrice\n                      pseudoCouponPrice\n                      originalPrice\n                      loyaltyOfferSummary {\n                        basePrice {\n                          exclusive\n                          allInclusive\n                        }\n                        status\n                        offers {\n                          identifier\n                          status\n                          burn {\n                            points\n                            payableAmount\n                          }\n                          earn {\n                            points\n                          }\n                          offerType\n                          isSelected\n                        }\n                      }\n                    }\n                    inclusive {\n                      display\n                      crossedOutPrice\n                      cashbackPrice\n                      displayAfterCashback\n                      rebatePrice\n                      pseudoCouponPrice\n                      originalPrice\n                      loyaltyOfferSummary {\n                        basePrice {\n                          exclusive\n                          allInclusive\n                        }\n                        status\n                        offers {\n                          identifier\n                          status\n                          burn {\n                            points\n                            payableAmount\n                          }\n                          earn {\n                            points\n                          }\n                          offerType\n                          isSelected\n                        }\n                      }\n                    }\n                  }\n                  totalDiscount\n                  priceAfterAppliedAgodaCash {\n                    perBook {\n                      ...Frag69fgae70icaf859b690c\n                    }\n                    perRoomPerNight {\n                      ...Frag69fgae70icaf859b690c\n                    }\n                  }\n                }\n                apsPeek {\n                  perRoomPerNight {\n                    ...Fragg11j34798ca4i47gig7e\n                  }\n                }\n                promotionPricePeek {\n                  display {\n                    perBook {\n                      ...Fragg11j34798ca4i47gig7e\n                    }\n                    perRoomPerNight {\n                      ...Fragg11j34798ca4i47gig7e\n                    }\n                    perNight {\n                      ...Fragg11j34798ca4i47gig7e\n                    }\n                  }\n                  peekDiscountDisplay {\n                    perBook {\n                      ...Fragg11j34798ca4i47gig7e\n                    }\n                    perRoomPerNight {\n                      ...Fragg11j34798ca4i47gig7e\n                    }\n                    perNight {\n                      ...Fragg11j34798ca4i47gig7e\n                    }\n                  }\n                  discountType\n                  promotionCodeType\n                  promotionCode\n                  promoAppliedOnFinalPrice\n                  childPromotions {\n                    campaignId\n                  }\n                  campaignName\n                }\n                channelDiscountSummary {\n                  channelDiscountBreakdown {\n                    display\n                    discountPercent\n                    channelId\n                  }\n                }\n                promotionsCumulative {\n                  promotionCumulativeType\n                  amountPercentage\n                  minNightsStay\n                }\n              }\n              uid\n              payment {\n                paymentModel\n                cancellation {\n                  cancellationType\n                }\n              }\n              discount {\n                deals\n                channelDiscount\n              }\n              saveUpTo {\n                perRoomPerNight\n              }\n              benefits {\n                id\n                targetType\n              }\n              channel {\n                id\n              }\n              mseRoomSummaries {\n                supplierId\n                subSupplierId\n                pricingSummaries {\n                  currency\n                  channelDiscountSummary {\n                    channelDiscountBreakdown {\n                      channelId\n                      discountPercent\n                      display\n                    }\n                  }\n                  price {\n                    perRoomPerNight {\n                      exclusive {\n                        display\n                      }\n                      inclusive {\n                        display\n                      }\n                    }\n                  }\n                }\n              }\n              cashback {\n                cashbackGuid\n                showPostCashbackPrice\n                cashbackVersion\n                percentage\n                earnId\n                dayToEarn\n                expiryDay\n                cashbackType\n                appliedCampaignName\n              }\n              agodaCash {\n                showBadge\n                giftcardGuid\n                dayToEarn\n                expiryDay\n                percentage\n              }\n              corInfo {\n                corBreakdown {\n                  taxExPN {\n                    ...Frag2ab4f6ba201258797479\n                  }\n                  taxInPN {\n                    ...Frag2ab4f6ba201258797479\n                  }\n                  taxExPRPN {\n                    ...Frag2ab4f6ba201258797479\n                  }\n                  taxInPRPN {\n                    ...Frag2ab4f6ba201258797479\n                  }\n                }\n                corInfo {\n                  corType\n                }\n              }\n              loyaltyDisplay {\n                items\n              }\n              capacity {\n                extraBedsAvailable\n              }\n              pricingMessages {\n                formatted {\n                  location\n                  texts {\n                    index\n                    text\n                  }\n                }\n              }\n              campaign {\n                selected {\n                  campaignId\n                  promotionId\n                  messages {\n                    campaignName\n                    title\n                    titleWithDiscount\n                    description\n                    linkOutText\n                    url\n                  }\n                }\n              }\n              stayPackageType\n            }\n          }\n        }\n      }\n      metaLab {\n        attributes {\n          attributeId\n          dataType\n          value\n          version\n        }\n      }\n      enrichment {\n        topSellingPoint {\n          tspType\n          value\n        }\n        pricingBadges {\n          badges\n        }\n        uniqueSellingPoint {\n          rank\n          segment\n          uspType\n          uspPropertyType\n        }\n        bookingHistory {\n          bookingCount {\n            count\n            timeFrame\n          }\n        }\n        showReviewSnippet\n        isPopular\n        roomInformation {\n          cheapestRoomSizeSqm\n          facilities {\n            id\n            propertyFacilityName\n            symbol\n          }\n        }\n      }\n    }\n    searchEnrichment {\n      pageToken\n    }\n    aggregation {\n      matrixGroupResults {\n        matrixGroup\n        matrixItemResults {\n          id\n          name\n          count\n          filterKey\n          filterRequestType\n          syncId\n          extraDataResults {\n            text\n            matrixExtraDataType\n          }\n        }\n      }\n    }\n  }\n}\n\nfragment Frag69fgae70icaf859b690c on DisplayPrice {\n  exclusive\n  allInclusive\n}\n\nfragment Fragg11j34798ca4i47gig7e on DFDisplayPrice {\n  exclusive\n  allInclusive\n}\n\nfragment Frag2ab4f6ba201258797479 on DFCorBreakdownItem {\n  price\n  id\n}\n',
}

def agoda_data():
    for page_num in range (1,11):
        print(f'scraping page {page_num}')

        json_data['variables']['CitySearchRequest']['searchRequest']['page']['pageNumber'] = page_num


        response = requests.post('https://www.agoda.com/graphql/search', cookies=cookies, headers=headers, json=json_data,)
        json_response = response.json()

        timestamp = datetime.datetime.now().strftime('%Y-%m-%d')
        file_name = f"{save_page}/agoda_hotel_{timestamp}_{page_num}.json"
        with open(file_name, 'w', encoding="utf-8") as f:
            json.dump(json_response, f, indent=2, ensure_ascii=False)

        hotel_data = pydash.get(json_response, 'data.citySearch.properties')
        for hotel in hotel_data :
            name = pydash.get(hotel, '.content.informationSummary.localeName')
            print(name)
            city= pydash.get(hotel, '.content.informationSummary.address.city.name')
            print(city)
            area= pydash.get(hotel, '.content.informationSummary.address.area.name')
            address = f"{city}, {area}"
            print(address)
            rating = pydash.get(hotel, '.content.informationSummary.rating')
            print(rating)
            latitude = pydash.get(hotel, '.content.informationSummary.geoInfo.latitude')
            longitude = pydash.get(hotel, '.content.informationSummary.geoInfo.longitude')
            latitude_long = (f"latitude:{latitude},"
                             f":longitude:{longitude}")
            hotel_image = pydash.get(hotel, '.content.images.hotelImages.0.urls.0.value')
            hotel_image_1 = pydash.get(hotel,'.content.images.hotelImages.1.urls.0.value')
            hotel_image_2 = pydash.get(hotel,'.content.images.hotelImages.2.urls.0.value')
            hotel_image_3 = pydash.get(hotel, '.content.images.hotelImages.3.urls.0.value')
            # hotel_image_4 = pydash.get(hotel, '.content.images.hotelImages.4.urls.0.value')
            # hotel_image_5 = pydash.get(hotel, '.content.images.hotelImages.5.urls.0.value')
            # hotel_image_6 = pydash.get(hotel, '.content.images.hotelImages.6.urls.0.value')
            # hotel_image_7 = pydash.get(hotel, '.content.images.hotelImages.7.urls.0.value')
            # hotel_image_8 = pydash.get(hotel, '.content.images.hotelImages.8.urls.0.value')
            hotel_images =(
                print(f'Hotel Images:'
                  f'{hotel_image}'
                  f'\n{hotel_image_1}'
                  f'\n{hotel_image_2}'
                  f'\n{hotel_image_3}'
                  # f'\n{hotel_image_4}'
                  # f'\n{hotel_image_5}'
                  # f'\n{hotel_image_6}'
                  # f'\n{hotel_image_7}'
                  # f'\n{hotel_image_8}'
                  ))
            total_people_reviewed = pydash.get(hotel, '.content.reviews.contentReview[0].cumulative.reviewCount')
            print(f'Total People Reviewed:{total_people_reviewed}')
            review_score =pydash.get(hotel, '.content.reviews.contentReview[0].cumulative.score')
            print(f'Review score:{review_score}')
            landmarks_1 =pydash.get(hotel, '.content.localInformation.landmarks.transportation.0.landmarkName')
            landmarks_2 = pydash.get(hotel, '.content.localInformation.landmarks.transportation.1.landmarkName')
            landmark_3 = pydash.get(hotel,'.content.localInformation.landmarks.topLandmark.0.landmarkName')
            # landamark_4 = pydash.get(hotel, '.content.localInformation.landmarks.topLandmark.1.landmarkName')
            # landamark_5 = pydash.get(hotel, '.content.localInformation.landmarks.topLandmark.2.landmarkName')
            # landamark_6 = pydash.get(hotel, '.content.localInformation.landmarks.topLandmark.3.landmarkName')
            landmarks= (
                print(f'Landmarks:'
                  f'{landmarks_1}'
                  f'\n{landmarks_2}'
                  f'\n{landmark_3}'))
            exclusive_price =pydash.get(hotel, '.pricing.offers[0].roomOffers[0].room.pricing[0].price.perNight.exclusive.display')
            print(f'Exclusive Price:{exclusive_price}')
            inclusive_price = pydash.get(hotel,'.pricing.offers[0].roomOffers[0].room.pricing[0].price.perNight.inclusive.display')
            print(f'inclusive Price:{inclusive_price}')

            data_dict={
                'name':name,
                'address':address,
                'latitude_longitude':latitude_long,
                'rating':rating,
                'hotel_images':f"{hotel_image},"
                               f"{hotel_image_1},"
                               f"{hotel_image_2},"
                               f"{hotel_image_3},",
                'total_people_reviewed':total_people_reviewed,
                'review_score':review_score,
                'landmarks':f"{landmarks_1},"
                            f"{landmarks_2},"
                            f"{landmark_3}",
                'exclusive_price':exclusive_price,
                'inclusive_price':inclusive_price
            }
            collection.insert_one(data_dict)
            print(f"Data Inserted:{data_dict}")
if __name__ == '__main__':
    agoda_data()


