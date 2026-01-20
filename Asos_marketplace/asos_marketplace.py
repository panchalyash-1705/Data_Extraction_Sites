from curl_cffi import requests
import json
import pydash
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["Asos_marketplace"]
collection = db["jakcet_Sample"]


cookies = {
    'geocountry': 'IN',
    'bm_ss': 'ab8e18ef4e',
    'asos_drmlp': '2e351983b6b26e6565bd014de0b1a967',
    'siteChromeVersion': 'au=13&com=13&de=13&dk=13&es=13&fr=13&it=13&nl=13&pl=13&roe=13&row=13&ru=13&se=13&us=13',
    'keyStoreDataversion': 'qx71qrg-45',
    'asosAffiliate': 'affiliateId=17295',
    'browseCountry': 'IN',
    'AMCVS_C0137F6A52DEAFCC0A490D4C%40AdobeOrg': '1',
    's_ecid': 'MCMID%7C49168316528396296991036510250751924463',
    'browseCurrency': 'USD',
    'browseLanguage': 'en-GB',
    'browseSizeSchema': 'UK',
    'storeCode': 'ROW',
    'asos': 'currencyid=2&currencylabel=USD',
    'currency': '2',
    'featuresId': '12a404a7-f7fc-4037-934d-d492b4bb235f',
    'asos-b-sdv629': 'qx71qrg-45',
    'ak_bmsc': 'CC01CFEB7B34EBBCD5534F3F8B723EC5~000000000000000000000000000000~YAAQtIwsMYjEpi+bAQAAdULcnB47QyAC/YMLc/+UIaA2JjLryCbGLNGTN4+91OqoJaI06vdrmDoCigSAtE6lLK+XsZge0At3ocrpRISmT88wMHViWMynV+dOCXQ0qblGIBeOnfcucaNqrTi/kFW9zp4+v3ImNM6x0j5OGhzvFapHuZNREfFevN9LOrOg9HgKYYpkWkWZwo/bENackilstj22hNLc9EE974gIgujczZUvz5Ohld/0afg4v+vJIsCeqOV2L3A9PiftHrlXND9rDcneSlJcS2HRGFGxnSP6dq/QMUuwDo17qhXDMU6oPFEUvJGvNe2I3w1mpH81Q+66+1htgj+NxMzfk/Mg1PYJYOMNz4TqbHcBuooYCRYTOyJdapVK0h+Bssw=',
    'asos-anon12': '2377adb4b9554188af02be30af2d1102',
    'asos-ts121': '4a3c9c68f43843fcadb8327a4db1af6e',
    '_s_fpv': 'true',
    's_cc': 'true',
    '_gcl_au': '1.1.352526857.1767863242',
    'bt_stdstatus': 'NOTSTUDENT',
    'bt_utmSource': 'direct',
    '_cs_mk_aa': '0.2794731360345377_1767863242526',
    '_cs_c': '0',
    'ab.storage.deviceId.fddbe151-aa25-46b0-8eb7-f6062d580c00': 'g%3A087e5dd6-1395-2b12-81f0-5134184e1d14%7Ce%3Aundefined%7Cc%3A1767863252055%7Cl%3A1767863252055',
    '_gtm_session': 'sess%3A1%7Cauth%3Afalse',
    '_ga': 'GA1.1.1556063761.1767863257',
    'FPID': 'FPID2.2.QkQeN%2FVGAQp019JmxHTrj%2BzstaePmrXWGub%2FVXyQo%2F4%3D.1767863257',
    'FPAU': '1.1.352526857.1767863242',
    'FPLC': 'IahW4OMUj1FfwH5waFGMtYxYw9mKfBVmtmZAOvgaTiskrXyF7HS0JD8eEobV1XL40hnNOZzoeku2OeMAHToNE%2BHApLayq8%2B%2Fm4R%2FN5nokKr7FJ2s78kFfNvawvuV5g%3D%3D',
    '_abck': '0BA073FD5D587371747BB42BF62F29D6~0~YAAQtIwsMX7Rpi+bAQAA4bTcnA/lsIVwlFU7WxEeAfsSqqJd9MS9E/C8Qqx1Y66MSRlxgDD81BX1d43Erhm46zcng4J+KgqvQtTuhajhZkeuXNHZBr0dXCNANkx7MnWke3Wiq56s4an8igHNXBQbkWHSRKP5VGrToT4HJ8Re07Li2lI225SVZ1xvN5j8bk5QLgCxImyBbLtAFg4ptvdoOEEoa2T/Fqdmg+uyxe86tjNaLasLEIj3HPMTmT5TUPeO4m+/rxtbm57EwtK8IWyCb0/8HlosRz0fNuwvdbH+6oarEv85Ii/qH0uR4jgyroWWpquYYYV9S1ExURFoDIib5gC2Y9zmuiu/tDRoglvSAC+sl0SW8l3Xczs/5+9dYnVFe5/svcaOTEJO3xzvTUaXIsEl5lHKNBEx4spkXQJXVbhi/vzsbjr0BpMJK9ElNYjKc4xV6lSZ5ANKoBFcTMHQJW8ZgCgix1SdTORAfrI850QWoiZglBofIVmXK4uPuR4lYVFyj43T4OuUEAhBhUx8hr93OfocUfzQgzEFRt8MBQLPe37HJZhjw1JMj8TZ25vzRBg4CFwOj0vnZJsyYLLYPwbcTSLNMnlCjM6fqrjJloAMOSajOE72G1xGMpo2L/DI~-1~-1~1767866864~AAQAAAAE%2f%2f%2f%2f%2f4wBF7nz0oBY%2fG2NhWeIBSdvSM8btpIGipUmwE7svyZ4KjOYmYIZ9XJl93FC52eGd9BAKe7U1lrNYs%2fpJNK0Ix5hYhFblk%2fOz1VC~-1',
    'optimizelyEndUserId': 'oeu1767863276183r0.9062000254887279',
    'stc-welcome-message': 'cappedPageCount=2',
    'plp_columsCount': 'fourColumns',
    'bm_s': 'YAAQtIwsMZnqpi+bAQAAv5vdnAQFxBYKr1PIaEinXl2S5Gbyeuu2csQ44ICdkSKw3HxYZ0eVILOGazyN9wikg6vTAH3V3nfOuy470UzFEYJ0fLJ9hDiNyzsB+UVWA7iskrBmIZugjAQ6NQjIjAf7RgY0uCM1NcX9wAIzEFCNwXE3h4AFAwAqN1f28W7o2dAqi57QXi1sdc8k7P9dzg7Y++QRK53AUAmYxZBD//zzbIOPsHZjc7LHNDiGAF5gFzZzxVaWrxUjg92huFXj0faSRPrPA0mGGR0BqvWqgYR35titOqC/aqxPeie7fRu/ctaUCFILDe1fiPDuq7Uld4b+2aqeX7CY8FX0FL3Hb6ArHQJVE9r77lXR3QbtYswoQkUYviwP3MQZNY9EKCxIroJUA+u7l3A/f5HLpY/WQ/jD+c2nKhj8dcPucr4QUNwBwXQvw0E8CVCopU3kauPKCuLkzWtm9LcvmNwTiQ6EJiEgU0mmdRlkS0wXouxaR6ZyfXTZkfghiAUdNOyfHP1dRApBikRZApJzwXVMJBuQcXcUMFHTBACEXX4SJ7WhH9m6+Zz37Bw=',
    'bm_so': '0B018F03DC7405DC4A66EA3C0BAA3D39A76DEF0E539B1A5705CB7371E4182377~YAAQtIwsMZrqpi+bAQAAv5vdnAaQbd0fhymLxbr0hqfbtO0LfT6msCs9T3AZ//CppIvfqDcMTttdrLoMSC5D1f4/Ip+R0+BSnKzgK4wwmcr9KdoQCnHtgJ7NioaAPVMfIsReiOk+3eyUsxrDY6SLbjo39B+luxG+bXWd3QCTP2SZ6l0HXQ74T9uuQZA2GolYMcMcnaE8LYa2HbMVcT0BV0iZqu2+ZU4InlJHnO+v5nUzt5vZ316M2QKkPZO5AOEC01DJOeUQEN7YT+VfN7ezlfYZmv9jbQXhcm5STtCTzGbQrqZ8oikVqhbABl5HnXwc4KjDsOyYdy1NLz2Fk+J+QwPkLLhiM1/uiaW7TaLrL091gkh/iEIATRYatRp9vyqRKflztKWCOVkTSYIBsCHuw4DPDqwjnk5y4ZU9K23kXMG9KmbSYqyErEdeCuJV9cWU7UuOFt0POs4eBSc=',
    'bm_sz': '461FE62C7942D0A1C2ECE5A0E8872964~YAAQtIwsMZvqpi+bAQAAv5vdnB4DCC6dl+RAZ3g75DAPpJVmjFMvxv3bHdSf9SSZ3QR8izpd9/b8Hc+zamq0z0fv+jBouXYQPfVQ7BOLbu9MIucOtDe72IneQBEHti/jQ/qGcdbAjxI6BGCG+Pg2oqSsvdiyHWjvtVOuP4futeiTxKOOcY5iEfkAxeHCdw1k+/t1Jd3J5FKv+GEo8qe3+tE9M0tONVb90MNI7+gczEMUGg0dIg+j3+ygTwx2e0Kapnw1yZrUrwL8AaDZJ/03/8zj01Yf9252l9NDD/A7dhsrW9LVZm912c7WoZ+v4u1ZdRRu9uZUEFwH0vMfoR/MPKhTP8sCW+AiFpT1Vjk83wbyM7WM6OvPMtViedvaslSf6ldSg+2C3obUqPNPP4OAUq2w2LroNzhXyF/RjIMWEETR+w==~4277572~4276793',
    's_pers': '%20s_vnum%3D1769884200153%2526vn%253D1%7C1769884200153%3B%20gpv_p6%3D%2520%7C1767865041677%3B%20eVar225%3D4%7C1767865128060%3B%20visitCount%3D1%7C1767865128065%3B%20gpv_e231%3Da711ca8684e5bf303288025d994d77e8%7C1767865129802%3B%20s_invisit%3Dtrue%7C1767865129805%3B%20s_nr%3D1767863329807-New%7C1799399329807%3B%20gpv_e47%3Dno%2520value%7C1767865129808%3B%20gpv_e198%3Dno%2520value%7C1767865129809%3B%20gpv_p10%3Ddesktop%2520row%257Csearch%2520page%257Csuccessful%2520search%7C1767865129810%3B',
    'AMCV_C0137F6A52DEAFCC0A490D4C%40AdobeOrg': '-1303530583%7CMCMID%7C49168316528396296991036510250751924463%7CMCAAMLH-1768468130%7C12%7CMCAAMB-1768468130%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCCIDH%7C-1715218995%7CMCOPTOUT-1767870434s%7CNONE%7CvVersion%7C3.3.0%7CMCAID%7CNONE',
    'ab.storage.sessionId.fddbe151-aa25-46b0-8eb7-f6062d580c00': 'g%3A37437592-bc83-80f7-71e0-55f492bcf8bf%7Ce%3A1767866930121%7Cc%3A1767863252052%7Cl%3A1767863330121',
    '_cs_id': '3966e7d1-42fe-af14-8fff-bd7a67f0d64c.1767863250.1.1767863330.1767863250.1628755191.1802027250772',
    '_cs_s': '3.0.0.1767865130174',
    'OptanonConsent': 'isGpcEnabled=0&datestamp=Thu+Jan+08+2026+14%3A38%3A50+GMT%2B0530+(India+Standard+Time)&version=202512.1.0&browserGpcFlag=0&isIABGlobal=false&hosts=&landingPath=https%3A%2F%2Fwww.asos.com%2Fsearch%2F&groups=C0001%3A1%2CC0002%3A1%2CC0003%3A1%2CC0004%3A1',
    'bm_lso': '0B018F03DC7405DC4A66EA3C0BAA3D39A76DEF0E539B1A5705CB7371E4182377~YAAQtIwsMZrqpi+bAQAAv5vdnAaQbd0fhymLxbr0hqfbtO0LfT6msCs9T3AZ//CppIvfqDcMTttdrLoMSC5D1f4/Ip+R0+BSnKzgK4wwmcr9KdoQCnHtgJ7NioaAPVMfIsReiOk+3eyUsxrDY6SLbjo39B+luxG+bXWd3QCTP2SZ6l0HXQ74T9uuQZA2GolYMcMcnaE8LYa2HbMVcT0BV0iZqu2+ZU4InlJHnO+v5nUzt5vZ316M2QKkPZO5AOEC01DJOeUQEN7YT+VfN7ezlfYZmv9jbQXhcm5STtCTzGbQrqZ8oikVqhbABl5HnXwc4KjDsOyYdy1NLz2Fk+J+QwPkLLhiM1/uiaW7TaLrL091gkh/iEIATRYatRp9vyqRKflztKWCOVkTSYIBsCHuw4DPDqwjnk5y4ZU9K23kXMG9KmbSYqyErEdeCuJV9cWU7UuOFt0POs4eBSc=~1767863330488',
    'FPGSID': '1.1767863261.1767863332.G-H5HS29D9X2.uRBqv-m8ZA2zi3uFM1iaMA',
    '_ga_H5HS29D9X2': 'GS2.1.s1767863256$o1$g1$t1767863336$j55$l0$h554927014',
    'RT': '"z=1&dm=asos.com&si=d5d42d1e-074a-43ed-beda-01e1c8d6ee40&ss=mk584757&sl=9&tt=1ahp&bcn=%2F%2F684d0d41.akstat.io%2F&ld=2eqx&nu=vzce1uz&cl=2psk"',
    's_sq': 'asoscomprod%3D%2526c.%2526a.%2526activitymap.%2526page%253Ddesktop%252520row%25257Csearch%252520page%25257Csuccessful%252520search%2526link%253DLOAD%252520MORE%2526region%253Dplp%2526pageIDType%253D1%2526.activitymap%2526.a%2526.c',
}

headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'en-US,en;q=0.9,hi;q=0.8',
    'asos-c-name': '@asosteam/asos-web-product-listing-page',
    'asos-c-plat': 'web',
    'asos-c-ver': '1.2.0-433-f7eeb4f1',
    'asos-cid': '7d1c8fe9-8162-40e0-95da-af6b25ada5da',
    'priority': 'u=1, i',
    'referer': 'https://www.asos.com/search/?q=jackets&page=2',
    'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    # 'cookie': 'geocountry=IN; bm_ss=ab8e18ef4e; asos_drmlp=2e351983b6b26e6565bd014de0b1a967; siteChromeVersion=au=13&com=13&de=13&dk=13&es=13&fr=13&it=13&nl=13&pl=13&roe=13&row=13&ru=13&se=13&us=13; keyStoreDataversion=qx71qrg-45; asosAffiliate=affiliateId=17295; browseCountry=IN; AMCVS_C0137F6A52DEAFCC0A490D4C%40AdobeOrg=1; s_ecid=MCMID%7C49168316528396296991036510250751924463; browseCurrency=USD; browseLanguage=en-GB; browseSizeSchema=UK; storeCode=ROW; asos=currencyid=2&currencylabel=USD; currency=2; featuresId=12a404a7-f7fc-4037-934d-d492b4bb235f; asos-b-sdv629=qx71qrg-45; ak_bmsc=CC01CFEB7B34EBBCD5534F3F8B723EC5~000000000000000000000000000000~YAAQtIwsMYjEpi+bAQAAdULcnB47QyAC/YMLc/+UIaA2JjLryCbGLNGTN4+91OqoJaI06vdrmDoCigSAtE6lLK+XsZge0At3ocrpRISmT88wMHViWMynV+dOCXQ0qblGIBeOnfcucaNqrTi/kFW9zp4+v3ImNM6x0j5OGhzvFapHuZNREfFevN9LOrOg9HgKYYpkWkWZwo/bENackilstj22hNLc9EE974gIgujczZUvz5Ohld/0afg4v+vJIsCeqOV2L3A9PiftHrlXND9rDcneSlJcS2HRGFGxnSP6dq/QMUuwDo17qhXDMU6oPFEUvJGvNe2I3w1mpH81Q+66+1htgj+NxMzfk/Mg1PYJYOMNz4TqbHcBuooYCRYTOyJdapVK0h+Bssw=; asos-anon12=2377adb4b9554188af02be30af2d1102; asos-ts121=4a3c9c68f43843fcadb8327a4db1af6e; _s_fpv=true; s_cc=true; _gcl_au=1.1.352526857.1767863242; bt_stdstatus=NOTSTUDENT; bt_utmSource=direct; _cs_mk_aa=0.2794731360345377_1767863242526; _cs_c=0; ab.storage.deviceId.fddbe151-aa25-46b0-8eb7-f6062d580c00=g%3A087e5dd6-1395-2b12-81f0-5134184e1d14%7Ce%3Aundefined%7Cc%3A1767863252055%7Cl%3A1767863252055; _gtm_session=sess%3A1%7Cauth%3Afalse; _ga=GA1.1.1556063761.1767863257; FPID=FPID2.2.QkQeN%2FVGAQp019JmxHTrj%2BzstaePmrXWGub%2FVXyQo%2F4%3D.1767863257; FPAU=1.1.352526857.1767863242; FPLC=IahW4OMUj1FfwH5waFGMtYxYw9mKfBVmtmZAOvgaTiskrXyF7HS0JD8eEobV1XL40hnNOZzoeku2OeMAHToNE%2BHApLayq8%2B%2Fm4R%2FN5nokKr7FJ2s78kFfNvawvuV5g%3D%3D; _abck=0BA073FD5D587371747BB42BF62F29D6~0~YAAQtIwsMX7Rpi+bAQAA4bTcnA/lsIVwlFU7WxEeAfsSqqJd9MS9E/C8Qqx1Y66MSRlxgDD81BX1d43Erhm46zcng4J+KgqvQtTuhajhZkeuXNHZBr0dXCNANkx7MnWke3Wiq56s4an8igHNXBQbkWHSRKP5VGrToT4HJ8Re07Li2lI225SVZ1xvN5j8bk5QLgCxImyBbLtAFg4ptvdoOEEoa2T/Fqdmg+uyxe86tjNaLasLEIj3HPMTmT5TUPeO4m+/rxtbm57EwtK8IWyCb0/8HlosRz0fNuwvdbH+6oarEv85Ii/qH0uR4jgyroWWpquYYYV9S1ExURFoDIib5gC2Y9zmuiu/tDRoglvSAC+sl0SW8l3Xczs/5+9dYnVFe5/svcaOTEJO3xzvTUaXIsEl5lHKNBEx4spkXQJXVbhi/vzsbjr0BpMJK9ElNYjKc4xV6lSZ5ANKoBFcTMHQJW8ZgCgix1SdTORAfrI850QWoiZglBofIVmXK4uPuR4lYVFyj43T4OuUEAhBhUx8hr93OfocUfzQgzEFRt8MBQLPe37HJZhjw1JMj8TZ25vzRBg4CFwOj0vnZJsyYLLYPwbcTSLNMnlCjM6fqrjJloAMOSajOE72G1xGMpo2L/DI~-1~-1~1767866864~AAQAAAAE%2f%2f%2f%2f%2f4wBF7nz0oBY%2fG2NhWeIBSdvSM8btpIGipUmwE7svyZ4KjOYmYIZ9XJl93FC52eGd9BAKe7U1lrNYs%2fpJNK0Ix5hYhFblk%2fOz1VC~-1; optimizelyEndUserId=oeu1767863276183r0.9062000254887279; stc-welcome-message=cappedPageCount=2; plp_columsCount=fourColumns; bm_s=YAAQtIwsMZnqpi+bAQAAv5vdnAQFxBYKr1PIaEinXl2S5Gbyeuu2csQ44ICdkSKw3HxYZ0eVILOGazyN9wikg6vTAH3V3nfOuy470UzFEYJ0fLJ9hDiNyzsB+UVWA7iskrBmIZugjAQ6NQjIjAf7RgY0uCM1NcX9wAIzEFCNwXE3h4AFAwAqN1f28W7o2dAqi57QXi1sdc8k7P9dzg7Y++QRK53AUAmYxZBD//zzbIOPsHZjc7LHNDiGAF5gFzZzxVaWrxUjg92huFXj0faSRPrPA0mGGR0BqvWqgYR35titOqC/aqxPeie7fRu/ctaUCFILDe1fiPDuq7Uld4b+2aqeX7CY8FX0FL3Hb6ArHQJVE9r77lXR3QbtYswoQkUYviwP3MQZNY9EKCxIroJUA+u7l3A/f5HLpY/WQ/jD+c2nKhj8dcPucr4QUNwBwXQvw0E8CVCopU3kauPKCuLkzWtm9LcvmNwTiQ6EJiEgU0mmdRlkS0wXouxaR6ZyfXTZkfghiAUdNOyfHP1dRApBikRZApJzwXVMJBuQcXcUMFHTBACEXX4SJ7WhH9m6+Zz37Bw=; bm_so=0B018F03DC7405DC4A66EA3C0BAA3D39A76DEF0E539B1A5705CB7371E4182377~YAAQtIwsMZrqpi+bAQAAv5vdnAaQbd0fhymLxbr0hqfbtO0LfT6msCs9T3AZ//CppIvfqDcMTttdrLoMSC5D1f4/Ip+R0+BSnKzgK4wwmcr9KdoQCnHtgJ7NioaAPVMfIsReiOk+3eyUsxrDY6SLbjo39B+luxG+bXWd3QCTP2SZ6l0HXQ74T9uuQZA2GolYMcMcnaE8LYa2HbMVcT0BV0iZqu2+ZU4InlJHnO+v5nUzt5vZ316M2QKkPZO5AOEC01DJOeUQEN7YT+VfN7ezlfYZmv9jbQXhcm5STtCTzGbQrqZ8oikVqhbABl5HnXwc4KjDsOyYdy1NLz2Fk+J+QwPkLLhiM1/uiaW7TaLrL091gkh/iEIATRYatRp9vyqRKflztKWCOVkTSYIBsCHuw4DPDqwjnk5y4ZU9K23kXMG9KmbSYqyErEdeCuJV9cWU7UuOFt0POs4eBSc=; bm_sz=461FE62C7942D0A1C2ECE5A0E8872964~YAAQtIwsMZvqpi+bAQAAv5vdnB4DCC6dl+RAZ3g75DAPpJVmjFMvxv3bHdSf9SSZ3QR8izpd9/b8Hc+zamq0z0fv+jBouXYQPfVQ7BOLbu9MIucOtDe72IneQBEHti/jQ/qGcdbAjxI6BGCG+Pg2oqSsvdiyHWjvtVOuP4futeiTxKOOcY5iEfkAxeHCdw1k+/t1Jd3J5FKv+GEo8qe3+tE9M0tONVb90MNI7+gczEMUGg0dIg+j3+ygTwx2e0Kapnw1yZrUrwL8AaDZJ/03/8zj01Yf9252l9NDD/A7dhsrW9LVZm912c7WoZ+v4u1ZdRRu9uZUEFwH0vMfoR/MPKhTP8sCW+AiFpT1Vjk83wbyM7WM6OvPMtViedvaslSf6ldSg+2C3obUqPNPP4OAUq2w2LroNzhXyF/RjIMWEETR+w==~4277572~4276793; s_pers=%20s_vnum%3D1769884200153%2526vn%253D1%7C1769884200153%3B%20gpv_p6%3D%2520%7C1767865041677%3B%20eVar225%3D4%7C1767865128060%3B%20visitCount%3D1%7C1767865128065%3B%20gpv_e231%3Da711ca8684e5bf303288025d994d77e8%7C1767865129802%3B%20s_invisit%3Dtrue%7C1767865129805%3B%20s_nr%3D1767863329807-New%7C1799399329807%3B%20gpv_e47%3Dno%2520value%7C1767865129808%3B%20gpv_e198%3Dno%2520value%7C1767865129809%3B%20gpv_p10%3Ddesktop%2520row%257Csearch%2520page%257Csuccessful%2520search%7C1767865129810%3B; AMCV_C0137F6A52DEAFCC0A490D4C%40AdobeOrg=-1303530583%7CMCMID%7C49168316528396296991036510250751924463%7CMCAAMLH-1768468130%7C12%7CMCAAMB-1768468130%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCCIDH%7C-1715218995%7CMCOPTOUT-1767870434s%7CNONE%7CvVersion%7C3.3.0%7CMCAID%7CNONE; ab.storage.sessionId.fddbe151-aa25-46b0-8eb7-f6062d580c00=g%3A37437592-bc83-80f7-71e0-55f492bcf8bf%7Ce%3A1767866930121%7Cc%3A1767863252052%7Cl%3A1767863330121; _cs_id=3966e7d1-42fe-af14-8fff-bd7a67f0d64c.1767863250.1.1767863330.1767863250.1628755191.1802027250772; _cs_s=3.0.0.1767865130174; OptanonConsent=isGpcEnabled=0&datestamp=Thu+Jan+08+2026+14%3A38%3A50+GMT%2B0530+(India+Standard+Time)&version=202512.1.0&browserGpcFlag=0&isIABGlobal=false&hosts=&landingPath=https%3A%2F%2Fwww.asos.com%2Fsearch%2F&groups=C0001%3A1%2CC0002%3A1%2CC0003%3A1%2CC0004%3A1; bm_lso=0B018F03DC7405DC4A66EA3C0BAA3D39A76DEF0E539B1A5705CB7371E4182377~YAAQtIwsMZrqpi+bAQAAv5vdnAaQbd0fhymLxbr0hqfbtO0LfT6msCs9T3AZ//CppIvfqDcMTttdrLoMSC5D1f4/Ip+R0+BSnKzgK4wwmcr9KdoQCnHtgJ7NioaAPVMfIsReiOk+3eyUsxrDY6SLbjo39B+luxG+bXWd3QCTP2SZ6l0HXQ74T9uuQZA2GolYMcMcnaE8LYa2HbMVcT0BV0iZqu2+ZU4InlJHnO+v5nUzt5vZ316M2QKkPZO5AOEC01DJOeUQEN7YT+VfN7ezlfYZmv9jbQXhcm5STtCTzGbQrqZ8oikVqhbABl5HnXwc4KjDsOyYdy1NLz2Fk+J+QwPkLLhiM1/uiaW7TaLrL091gkh/iEIATRYatRp9vyqRKflztKWCOVkTSYIBsCHuw4DPDqwjnk5y4ZU9K23kXMG9KmbSYqyErEdeCuJV9cWU7UuOFt0POs4eBSc=~1767863330488; FPGSID=1.1767863261.1767863332.G-H5HS29D9X2.uRBqv-m8ZA2zi3uFM1iaMA; _ga_H5HS29D9X2=GS2.1.s1767863256$o1$g1$t1767863336$j55$l0$h554927014; RT="z=1&dm=asos.com&si=d5d42d1e-074a-43ed-beda-01e1c8d6ee40&ss=mk584757&sl=9&tt=1ahp&bcn=%2F%2F684d0d41.akstat.io%2F&ld=2eqx&nu=vzce1uz&cl=2psk"; s_sq=asoscomprod%3D%2526c.%2526a.%2526activitymap.%2526page%253Ddesktop%252520row%25257Csearch%252520page%25257Csuccessful%252520search%2526link%253DLOAD%252520MORE%2526region%253Dplp%2526pageIDType%253D1%2526.activitymap%2526.a%2526.c',
}

def asos():
    limit = 72
    page_num = 0
    continue_fetching = True

    while continue_fetching:
        offset_num = page_num * limit

        params = {
            'offset': str(offset_num),
            'includeNonPurchasableTypes': 'restocking',
            'q': 'jackets',
            'store': 'ROW',
            'lang': 'en-GB',
            'currency': 'USD',
            'rowlength': '4',
            'channel': 'desktop-web',
            'country': 'IN',
            'customerLoyaltyTier': 'null',
            'keyStoreDataversion': 'qx71qrg-45',
            'limit': str(limit),
        }

        print(f"Fetching Page {page_num + 1}, Offset: {offset_num}")

        try:
            response = requests.get('https://www.asos.com/api/product/search/v2/', params=params, cookies=cookies,headers=headers)
            json_response = response.json()

            filename = f"asos_jacket_page{page_num + 1}.json"
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(json_response, f, indent=2, ensure_ascii=False)

            print(f"Saved: {filename}")

            product_list = pydash.get(json_response, 'products', [])

            if not product_list:
                print("No more products found. Stopping.")
                continue_fetching = False
                break

            for product in product_list:
                product_id = pydash.get(product, 'id')
                name = pydash.get(product, 'name')
                price = pydash.get(product, 'price.current.text')
                colour = pydash.get(product, 'colour')
                brand = pydash.get(product, 'brandName')
                url = pydash.get(product, 'url')
                product_url = "https://www.asos.com/" + url if url else ""
                image_url = pydash.get(product, 'imageUrl')
                video_url = pydash.get(product, 'videoUrl')

                print(f"Product ID: {product_id}")
                print(f"Name: {name}")
                print(f"Price: {price}")
                print(f"Colour: {colour}")
                print(f"Brand: {brand}")
                print(f"URL: {product_url}")
                print(f"Image URL: {image_url}")
                print(f"Video URL: {video_url}")
                print("-" * 50)

                product_data = {
                    'product_id': product_id,
                    'name': name,
                    'price': price,
                    'colour': colour,
                    'brand': brand,
                    'url': product_url,
                    'image_url': image_url,
                    'video_url': video_url,
                }
                collection.insert_one(product_data)
                print(f"Inserted product: {product_id} - {name}")

            page_num += 1
        except Exception as e:
            print(f"Error fetching page {page_num + 1}: {str(e)}")
            continue_fetching = False
            break


if __name__ == '__main__':
    asos()