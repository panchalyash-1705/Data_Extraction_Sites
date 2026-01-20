from curl_cffi import requests
import json
import pydash,datetime,os
from pymongo import MongoClient

date_str = datetime.datetime.now().strftime("%Y-%m-%d")
mydir = fr'D:\PageSave'
save_page = fr'{mydir}\hotwire\{date_str}'
os.makedirs(save_page, exist_ok=True)


client = MongoClient("mongodb://localhost:27017/")
db = client["hotwire"]
collection = db["hotwire_sample"]

cookies = {
    'SaneID': '26486cab-8632-47ae-b972-a03c8d29403a',
    'hwcl': '2853366404014670102',
    'SaneID-Legacy': '26486cab-8632-47ae-b972-a03c8d29403a',
    'hwcl-legacy': '2853366404014670102',
    'gcshp': 'GUID=26486cab863247aeb972a03c8d29403a',
    'gcsvt': '0',
    'rlt_marketing_code_cookie': '',
    'tpid': 'v.1,30031',
    'currency': 'USD',
    'CRQS': 't|30031`s|30031`l|en_US`c|USD',
    'CRQSS': 'e|0',
    'linfo': 'v.4,|0|0|255|1|0||||||||1033|0|0||0|0|0|-1|-1',
    'DUAID': '26486cab-8632-47ae-b972-a03c8d29403a',
    'CRAS': '50572-30031.5707879897',
    'MC1': 'GUID=26486cab863247aeb972a03c8d29403a',
    'eg_ppid': '69fb14bc-4ccc-437a-8128-333869ff4c23',
    'eg_adblock': 'e=0',
    'xdid': '03463703-0bce-44ec-b927-d4c25c8f5236|1768562299|vacation.hotwire.com',
    'qualtrics_sample': 'false',
    'AMCVS_C00802BE5330A8350A490D4C%40AdobeOrg': '1',
    's_ecid': 'MCMID%7C49173067362305176621036879798248304882',
    'AMCV_C00802BE5330A8350A490D4C%40AdobeOrg': '-1124106680%7CMCIDTS%7C20470%7CMCMID%7C49173067362305176621036879798248304882%7CMCAAMLH-1769167927%7C12%7CMCAAMB-1769167927%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1768570328s%7CNONE%7CMCAID%7CNONE%7CvVersion%7C5.2.0',
    's_vnum': '1769884200935%26vn%3D1',
    's_cc': 'true',
    'LPVID': 'JhZjA5MzA0YzRjMGEzZDcz',
    'LPSID-7093451': 'np3D5nE2SfyS2IPYC4xsZA',
    'PIM-SESSION-ID': 'IYkVsxkBXc4ZnFkU',
    's_sq': '%5B%5BB%5D%5D',
    's_getNewRepeat': '1768564631543-New',
    's_DaysSinceLastVisit': '1768564631546',
    'OptanonConsent': 'isGpcEnabled=0&datestamp=Fri+Jan+16+2026+17%3A27%3A17+GMT%2B0530+(India+Standard+Time)&version=202306.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=37611380-897d-487a-ab30-48efa435d0bc&interactionCount=1&landingPath=NotLandingPage&groups=C0001%3A1%2CC0003%3A1%2CC0002%3A1%2CSPD_BG%3A1%2CC0004%3A1&geolocation=IN%3BGJ&AwaitingReconsent=false',
    'OptanonAlertBoxClosed': '2026-01-16T11:57:17.632Z',
    'tmpid': '34685006301',
    'gcstp': '34685006301',
    'tmpid': '34685006301',
    'iEAPID': '0',
    'MC1': 'GUID=26486cab863247aeb972a03c8d29403a',
    'HMS': 'b5c6dfa3-90f9-31c0-8fb2-670386875fd4',
    '_dd_s': '',
    'bm_mi': '5BAB3E2867BAF075A6F1BD1CE83C743F~YAAQtoosMejwUq+bAQAACKRyyh7dVDMWfNJ4bPuqtnmNGwDDDzlLGTdiLFdYc3Rkjncf35WzLYgmoCFCxATUxxItVsZsOTbBaL79PAwQ7z0eWiyrguP/Tb6LLY5mjgKYj0Ixl4fgM/vqn4Pc9tdiWunUAQUw6zGJNA66I26l5t9BSIKm11MUCZ0AnHSMXla9vcXuDyzj3ActI4oMMYe/gunDcjUR2VSXFCg5IiOhknYTv/rXUnc48IlIfIgPnVZkam0OGeaAJAWXOwUYHYCBQ1q8eei3rgM2lQbsNI5nkCqahpw6jHxbaZ9bHwSO6CfsOOdjX2mVFM4oM2+I4A==~1',
    'bm_sz': 'EA5BFE7DA43A77AB04606762088E491B~YAAQtoosMerwUq+bAQAACKRyyh5EJqscqrTtTphMdDAcdSUK0iy0W1VKVUixivrnBSULivls6Tx40QXfvpKhJjkUXTyXVrKWVMTW3MwulFGq9yVRql57t9DtXSLEpnslViMb+KHtMo42uA2eudiZ5l3jNQOXWP+/ZWablvfPSWoPwlBHkPfs9KzJoMqRhW7zyYBm57juRPbDquez/To4i987TkYpOsE0tTT+cY/iB/UpE7BjZ1fTncfL1l9+Ef2b6ghC3ms9W8KMSlDsk0LkufPRQgGQs3bh1cJ7jGzIP2Gsj53FZx0Uh3j8pdY7/PYM7pYjEy1+8EXZhR8tEf+yT46jp61Re99Ve74UXQFLb5ZAluQ4k2/hoqnaLfgp2XX7ZoOt9Z2pmUEE7gzMCcU=~4273712~3488055',
    '_abck': '49225F524C5988B502E7DC38813A7CB5~0~YAAQtoosMQ7xUq+bAQAAEKxyyg+a4epL1WvE3lEQSsryI6CAQ5sDG7SFp5pfQJ6gPktr0h9LI3UK+X97l27G6RmnYVYsW1We7rHrHn5V75QM2lRbGCcq07MCwFv5b4Q7Vi72KUU0ZoAjj15SqB5GWyIrC+tDf6wQQhxCVEhDIQsPO3D7TrhyLp5u4bsbXoUCgDO7aXJM7vzKfgvQRqEoAfuXHPTTxaYe6QmiKZ3Wi6ypy5qd7eVXJwvxhOQHuBgGoBPeMtB9EpKBqw3LE8bQkMQiUG1JMqfFiHFsbFJgswkMmOqlmbAsfCD2Ph9Ggf606fQ1KJDzwau98x+JPNwI9GcMbhmDpH2xMCHInAlbRQInRcjlGm7ZuMuI9UNr8dlxVj6QOa/voWQEM1Uc9O7kTLtxSUJ1DPe3YiQKwQyu22BHc/0nsFBxMVsXIP7aaf9kBtTa/cuhunUD6vZI1yioIEwHi7mI040o89tBrobbLO1V1+N5nScsco4/8eGmhIDo7tHB+w6G6o47C1cY2tGwr+s9PEgeL85YSX97R3Xb8CWUfxyWAfh45wjZYwXlhh/VCHmu4MeLNQ4sBnx8tsqqajDsB0J1So0hv6wS9HFN0KnTXBEvkATrhSE5AJo=~-1~-1~-1~AAQAAAAF%2f%2f%2f%2f%2f0ul6Jb9dV%2fGcDfCrk5Luko7LFOuVyDAymysJ5jYu%2fXfZ097eydGpMq%2fMiodyk8tKZKdvEeN28TqkBfCnG4oU7theplDKOrY860N~-1',
    'ak_bmsc': '33A7C3D347A393862B6384930308303C~000000000000000000000000000000~YAAQtoosMS7xUq+bAQAAK7Nyyh6gO0bnJqOMDI1v8plF5UmvVwXXElhnxBt+OI0QCpoUBCRHgAYnEQm98wHfMCw2BwSJMtaEWRJsB7t1p24GO3CJamUJZyFaZJIsrhefX7JWumuIg1rwzd/CdoshjrYd4ubLfxJ9sBGNkXLwIs1+a1pINqAcdjZnLK6kRl0Y8qK2ZOMJwsFnZD5x9pPJF2x8NnxYif96mAR5UJivc06lCjWoqcIgvUZv4WcSSGmceEOJTtylCm6AjFvi490bAaeSSTWqnsWZXsZycFAqBmnTt4+4fkoaflRxMf96pagBwrsEBG8hq5/E5rEMoTfd6sq9KfIbkG8YJW7+DwEnBGBwJQ+bAifAT4oI2eQ2kNydUP9Pp3OO25ggvJtaAXoCXfMSu6zv4ekBj7eJ8H4gW8vwI/IYZs73VH47JZD22hQbxZ7TfeMgFzfny+VMEWdOVTrWoh8SENvpU44Yc40LIyJJsLk4971z3VOcgjAjXMU=',
    'CONSENTMGR': 'ts:1768628086879%7Cconsent:true',
    'utag_main': 'v_id:019bc686014900160f00aeae47ca0506f002106700978$_sn:3$_se:1$_ss:1$_st:1768629886884$ses_id:1768628086884%3Bexp-session$_pn:1%3Bexp-session',
    '__gads': 'ID=53d5753c86fcf1cc:T=1768562294:RT=1768628091:S=ALNI_MaTtMfg-qgp_1nsKP9SF89tVpD-PA',
    '__gpi': 'UID=000011e53cc43818:T=1768562294:RT=1768628091:S=ALNI_MYTwY3oWkV5JJzQbfGNZ7wwPgG9tA',
    '__eoi': 'ID=895ec5b7caf38e97:T=1768562294:RT=1768628091:S=AA-AfjbX9e0KbMkryO4WH5DmWQFv',
    'cesc': '%7B%22lpe%22%3A%5B%227a7cde7d-50ec-4250-b5c7-5a43dc5e10c3%22%2C1768628098846%5D%2C%22marketingClick%22%3A%5B%22false%22%2C1768628098846%5D%2C%22lmc%22%3A%5B%22DIRECT.WEB_REFERRAL%22%2C1768628098846%5D%2C%22hitNumber%22%3A%5B%224%22%2C1768628098846%5D%2C%22amc%22%3A%5B%22DIRECT.WEB_REFERRAL%22%2C1768628098846%5D%2C%22visitNumber%22%3A%5B%223%22%2C1768628068990%5D%2C%22ape%22%3A%5B%22a9622db1-fb60-4fff-b37b-6eed8e3c1b86%22%2C1768628098846%5D%2C%22entryPage%22%3A%5B%22page.Flight-Search-Roundtrip.Out%22%2C1768628098846%5D%2C%22cid%22%3A%5B%22SEO.U.google.com%22%2C1768563083090%5D%7D',
    'bm_sv': '6A67A39F432D8130C8132B9CC181FF5A~YAAQtoosMY/3Uq+bAQAAYpxzyh5jmkCOll/ehNR+P3z4G/W+y/0TV5h7DaCXmUePLfj5iAEy0VPe1FsUyFybfwccOA+6cYhq4rtpfOUt9SK+XSgFry0t/nG3q7fhDoxqpcyxbTkfrOxb3QQbKBcKvhLSbT1KiJyR/b/fdfVnaj8azS1dKT9TeW1zSzP/jBlT7JnG4xkE6guzaJ+2RaJukrOD4EeNPlMuT5oV/Rp/KYGzKg1nIMsf9lfToTsJKFnpXPQ=~1',
}

headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9,hi;q=0.8',
    'client-info': 'flights-shopping-pwa,8c979f4a9efc9a90b1417660ed44b289c8a8d36c,us-west-2',
    'content-type': 'application/json',
    'ctx-view-id': 'f61d809b-483e-459a-a631-e713ac4cd447',
    'origin': 'https://vacation.hotwire.com',
    'priority': 'u=1, i',
    'referer': 'https://vacation.hotwire.com/Flights-Search?tmid=34685006301&trip=RoundTrip&leg1=from:DXB,to:NYC,departure:02/17/2026TANYT&leg2=from:NYC,to:DXB,departure:02/18/2026TANYT&passengers=children:0,adults:1,seniors:0,infantinlap:Y&options=sortby:price&mode=search&paandi=true',
    'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    'x-hcom-origin-id': 'page.Flight-Search-Roundtrip.Out,F,20',
    'x-page-id': 'page.Flight-Search-Roundtrip.Out,F,20',
    # 'cookie': 'SaneID=26486cab-8632-47ae-b972-a03c8d29403a; hwcl=2853366404014670102; SaneID-Legacy=26486cab-8632-47ae-b972-a03c8d29403a; hwcl-legacy=2853366404014670102; gcshp=GUID=26486cab863247aeb972a03c8d29403a; gcsvt=0; rlt_marketing_code_cookie=; tpid=v.1,30031; currency=USD; CRQS=t|30031`s|30031`l|en_US`c|USD; CRQSS=e|0; linfo=v.4,|0|0|255|1|0||||||||1033|0|0||0|0|0|-1|-1; DUAID=26486cab-8632-47ae-b972-a03c8d29403a; CRAS=50572-30031.5707879897; MC1=GUID=26486cab863247aeb972a03c8d29403a; eg_ppid=69fb14bc-4ccc-437a-8128-333869ff4c23; eg_adblock=e=0; xdid=03463703-0bce-44ec-b927-d4c25c8f5236|1768562299|vacation.hotwire.com; qualtrics_sample=false; AMCVS_C00802BE5330A8350A490D4C%40AdobeOrg=1; s_ecid=MCMID%7C49173067362305176621036879798248304882; AMCV_C00802BE5330A8350A490D4C%40AdobeOrg=-1124106680%7CMCIDTS%7C20470%7CMCMID%7C49173067362305176621036879798248304882%7CMCAAMLH-1769167927%7C12%7CMCAAMB-1769167927%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1768570328s%7CNONE%7CMCAID%7CNONE%7CvVersion%7C5.2.0; s_vnum=1769884200935%26vn%3D1; s_cc=true; LPVID=JhZjA5MzA0YzRjMGEzZDcz; LPSID-7093451=np3D5nE2SfyS2IPYC4xsZA; PIM-SESSION-ID=IYkVsxkBXc4ZnFkU; s_sq=%5B%5BB%5D%5D; s_getNewRepeat=1768564631543-New; s_DaysSinceLastVisit=1768564631546; OptanonConsent=isGpcEnabled=0&datestamp=Fri+Jan+16+2026+17%3A27%3A17+GMT%2B0530+(India+Standard+Time)&version=202306.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=37611380-897d-487a-ab30-48efa435d0bc&interactionCount=1&landingPath=NotLandingPage&groups=C0001%3A1%2CC0003%3A1%2CC0002%3A1%2CSPD_BG%3A1%2CC0004%3A1&geolocation=IN%3BGJ&AwaitingReconsent=false; OptanonAlertBoxClosed=2026-01-16T11:57:17.632Z; tmpid=34685006301; gcstp=34685006301; tmpid=34685006301; iEAPID=0; MC1=GUID=26486cab863247aeb972a03c8d29403a; HMS=b5c6dfa3-90f9-31c0-8fb2-670386875fd4; _dd_s=; bm_mi=5BAB3E2867BAF075A6F1BD1CE83C743F~YAAQtoosMejwUq+bAQAACKRyyh7dVDMWfNJ4bPuqtnmNGwDDDzlLGTdiLFdYc3Rkjncf35WzLYgmoCFCxATUxxItVsZsOTbBaL79PAwQ7z0eWiyrguP/Tb6LLY5mjgKYj0Ixl4fgM/vqn4Pc9tdiWunUAQUw6zGJNA66I26l5t9BSIKm11MUCZ0AnHSMXla9vcXuDyzj3ActI4oMMYe/gunDcjUR2VSXFCg5IiOhknYTv/rXUnc48IlIfIgPnVZkam0OGeaAJAWXOwUYHYCBQ1q8eei3rgM2lQbsNI5nkCqahpw6jHxbaZ9bHwSO6CfsOOdjX2mVFM4oM2+I4A==~1; bm_sz=EA5BFE7DA43A77AB04606762088E491B~YAAQtoosMerwUq+bAQAACKRyyh5EJqscqrTtTphMdDAcdSUK0iy0W1VKVUixivrnBSULivls6Tx40QXfvpKhJjkUXTyXVrKWVMTW3MwulFGq9yVRql57t9DtXSLEpnslViMb+KHtMo42uA2eudiZ5l3jNQOXWP+/ZWablvfPSWoPwlBHkPfs9KzJoMqRhW7zyYBm57juRPbDquez/To4i987TkYpOsE0tTT+cY/iB/UpE7BjZ1fTncfL1l9+Ef2b6ghC3ms9W8KMSlDsk0LkufPRQgGQs3bh1cJ7jGzIP2Gsj53FZx0Uh3j8pdY7/PYM7pYjEy1+8EXZhR8tEf+yT46jp61Re99Ve74UXQFLb5ZAluQ4k2/hoqnaLfgp2XX7ZoOt9Z2pmUEE7gzMCcU=~4273712~3488055; _abck=49225F524C5988B502E7DC38813A7CB5~0~YAAQtoosMQ7xUq+bAQAAEKxyyg+a4epL1WvE3lEQSsryI6CAQ5sDG7SFp5pfQJ6gPktr0h9LI3UK+X97l27G6RmnYVYsW1We7rHrHn5V75QM2lRbGCcq07MCwFv5b4Q7Vi72KUU0ZoAjj15SqB5GWyIrC+tDf6wQQhxCVEhDIQsPO3D7TrhyLp5u4bsbXoUCgDO7aXJM7vzKfgvQRqEoAfuXHPTTxaYe6QmiKZ3Wi6ypy5qd7eVXJwvxhOQHuBgGoBPeMtB9EpKBqw3LE8bQkMQiUG1JMqfFiHFsbFJgswkMmOqlmbAsfCD2Ph9Ggf606fQ1KJDzwau98x+JPNwI9GcMbhmDpH2xMCHInAlbRQInRcjlGm7ZuMuI9UNr8dlxVj6QOa/voWQEM1Uc9O7kTLtxSUJ1DPe3YiQKwQyu22BHc/0nsFBxMVsXIP7aaf9kBtTa/cuhunUD6vZI1yioIEwHi7mI040o89tBrobbLO1V1+N5nScsco4/8eGmhIDo7tHB+w6G6o47C1cY2tGwr+s9PEgeL85YSX97R3Xb8CWUfxyWAfh45wjZYwXlhh/VCHmu4MeLNQ4sBnx8tsqqajDsB0J1So0hv6wS9HFN0KnTXBEvkATrhSE5AJo=~-1~-1~-1~AAQAAAAF%2f%2f%2f%2f%2f0ul6Jb9dV%2fGcDfCrk5Luko7LFOuVyDAymysJ5jYu%2fXfZ097eydGpMq%2fMiodyk8tKZKdvEeN28TqkBfCnG4oU7theplDKOrY860N~-1; ak_bmsc=33A7C3D347A393862B6384930308303C~000000000000000000000000000000~YAAQtoosMS7xUq+bAQAAK7Nyyh6gO0bnJqOMDI1v8plF5UmvVwXXElhnxBt+OI0QCpoUBCRHgAYnEQm98wHfMCw2BwSJMtaEWRJsB7t1p24GO3CJamUJZyFaZJIsrhefX7JWumuIg1rwzd/CdoshjrYd4ubLfxJ9sBGNkXLwIs1+a1pINqAcdjZnLK6kRl0Y8qK2ZOMJwsFnZD5x9pPJF2x8NnxYif96mAR5UJivc06lCjWoqcIgvUZv4WcSSGmceEOJTtylCm6AjFvi490bAaeSSTWqnsWZXsZycFAqBmnTt4+4fkoaflRxMf96pagBwrsEBG8hq5/E5rEMoTfd6sq9KfIbkG8YJW7+DwEnBGBwJQ+bAifAT4oI2eQ2kNydUP9Pp3OO25ggvJtaAXoCXfMSu6zv4ekBj7eJ8H4gW8vwI/IYZs73VH47JZD22hQbxZ7TfeMgFzfny+VMEWdOVTrWoh8SENvpU44Yc40LIyJJsLk4971z3VOcgjAjXMU=; CONSENTMGR=ts:1768628086879%7Cconsent:true; utag_main=v_id:019bc686014900160f00aeae47ca0506f002106700978$_sn:3$_se:1$_ss:1$_st:1768629886884$ses_id:1768628086884%3Bexp-session$_pn:1%3Bexp-session; __gads=ID=53d5753c86fcf1cc:T=1768562294:RT=1768628091:S=ALNI_MaTtMfg-qgp_1nsKP9SF89tVpD-PA; __gpi=UID=000011e53cc43818:T=1768562294:RT=1768628091:S=ALNI_MYTwY3oWkV5JJzQbfGNZ7wwPgG9tA; __eoi=ID=895ec5b7caf38e97:T=1768562294:RT=1768628091:S=AA-AfjbX9e0KbMkryO4WH5DmWQFv; cesc=%7B%22lpe%22%3A%5B%227a7cde7d-50ec-4250-b5c7-5a43dc5e10c3%22%2C1768628098846%5D%2C%22marketingClick%22%3A%5B%22false%22%2C1768628098846%5D%2C%22lmc%22%3A%5B%22DIRECT.WEB_REFERRAL%22%2C1768628098846%5D%2C%22hitNumber%22%3A%5B%224%22%2C1768628098846%5D%2C%22amc%22%3A%5B%22DIRECT.WEB_REFERRAL%22%2C1768628098846%5D%2C%22visitNumber%22%3A%5B%223%22%2C1768628068990%5D%2C%22ape%22%3A%5B%22a9622db1-fb60-4fff-b37b-6eed8e3c1b86%22%2C1768628098846%5D%2C%22entryPage%22%3A%5B%22page.Flight-Search-Roundtrip.Out%22%2C1768628098846%5D%2C%22cid%22%3A%5B%22SEO.U.google.com%22%2C1768563083090%5D%7D; bm_sv=6A67A39F432D8130C8132B9CC181FF5A~YAAQtoosMY/3Uq+bAQAAYpxzyh5jmkCOll/ehNR+P3z4G/W+y/0TV5h7DaCXmUePLfj5iAEy0VPe1FsUyFybfwccOA+6cYhq4rtpfOUt9SK+XSgFry0t/nG3q7fhDoxqpcyxbTkfrOxb3QQbKBcKvhLSbT1KiJyR/b/fdfVnaj8azS1dKT9TeW1zSzP/jBlT7JnG4xkE6guzaJ+2RaJukrOD4EeNPlMuT5oV/Rp/KYGzKg1nIMsf9lfToTsJKFnpXPQ=~1',
}

json_data = [
    {
        'operationName': 'FlightsSearchResultsLoadedQuery',
        'variables': {
            'skipPricingInformation': True,
            'faresSeparationType': 'BASE_AND_UPSELL',
            'searchFilterValuesList': [],
            'flightsSearchContext': {
                'tripType': 'ROUND_TRIP',
                'previousOriginalBookingId': None,
                'journeysContinuationId': None,
                'hasCreditRedemptionIntent': None,
                'originalBookingId': None,
                'searchId': 'a03be004-40a3-4686-a173-b3f121ca4498',
            },
            'journeyCriteria': [
                {
                    'departureDate': {
                        'month': 2,
                        'day': 17,
                        'year': 2026,
                    },
                    'destination': 'NYC',
                    'origin': 'DXB',
                    'originAirportLocationType': 'UNSPECIFIED',
                    'destinationAirportLocationType': 'UNSPECIFIED',
                },
                {
                    'departureDate': {
                        'month': 2,
                        'day': 18,
                        'year': 2026,
                    },
                    'destination': 'DXB',
                    'origin': 'NYC',
                    'originAirportLocationType': 'UNSPECIFIED',
                    'destinationAirportLocationType': 'UNSPECIFIED',
                },
            ],
            'searchPreferences': {
                'cabinClass': 'COACH',
            },
            'sortOption': None,
            'travelerDetails': [
                {
                    'travelerType': 'ADULT',
                    'count': 1,
                },
            ],
            'searchPagination': {
                'size': 99999,
                'startingIndex': 25,
            },
            'flightsSearchComponentCriteria': {
                'queryParams': [
                    {
                        'key': 'paandi',
                        'value': 'true',
                    },
                    {
                        'key': 'tmid',
                        'value': '34685006301',
                    },
                ],
            },
            'shoppingContext': None,
            'virtualAgentContext': None,
            'context': {
                'siteId': 30031,
                'locale': 'en_US',
                'eapid': 0,
                'tpid': 30031,
                'currency': 'USD',
                'device': {
                    'type': 'DESKTOP',
                },
                'identity': {
                    'duaid': '26486cab-8632-47ae-b972-a03c8d29403a',
                    'authState': 'ANONYMOUS',
                },
                'privacyTrackingState': 'CAN_TRACK',
                'debugContext': {
                    'abacusOverrides': [],
                },
            },
            'queryState': 'LOADED',
        },
        'extensions': {
            'persistedQuery': {
                'version': 1,
                'sha256Hash': 'bf6af09445cd151fa0b9657e26b6a5bbcb71d95370cc9be444f48aabeac26981',
            },
        },
    },
]


def extract_flight_data():
    try:
        for page in range(10):
            print(f"Page {page + 1}...", end=" ")

            json_data[0]['variables']['searchPagination']['startingIndex'] = page * 25

            response = requests.post(
                'https://vacation.hotwire.com/graphql',
                cookies=cookies,
                headers=headers,
                json=json_data,
                impersonate="chrome110"
            )
            json_response = response.json()
            timestamp = datetime.datetime.now().strftime("%H%M%S")
            file_name = f"{save_page}/hotwire_flights_page_{timestamp}{page + 1}.json"

            with open(file_name, 'w', encoding="utf-8") as f:
                json.dump(json_response, f, indent=2, ensure_ascii=False)

            listings = pydash.get(json_response, '0.data.flightsSearch.listingResult.listings', [])

            if not listings:
                print("No more data")
                break

            print(f"Found {len(listings)} flights")

            for listing_item in listings:
                travel_location = pydash.get(listing_item,
                                             'flightsShoppingOfferContent.secondarySection.1.contents.0.text')
                takeoff_time = pydash.get(listing_item, 'flightsShoppingOfferContent.secondarySection.0.start.primary')
                landing_time = pydash.get(listing_item, 'flightsShoppingOfferContent.secondarySection.0.end.primary')
                stops = pydash.get(listing_item, 'flightsShoppingOfferContent.secondarySection.0.stops')
                Airline = pydash.get(listing_item, 'flightsShoppingOfferContent.secondarySection.1.contents.1.text')
                total_time_duration = pydash.get(listing_item,
                                                 'flightsShoppingOfferContent.tertiarySection.0.contents.0.text')
                price = pydash.get(listing_item, 'priceDisplay.rows.0.elements.0.price.text')  # Simpler price path
                class_name = pydash.get(listing_item,
                                        'journeys.0.detailsAndFares.content.sections.2.fares.0.fareCardIdentifier')
                availabilities = pydash.get(listing_item,
                                            'journeys.0.detailsAndFares.content.sections.0.content.1.content.2.iconA11yMessage')

                data_dict = {
                    'page': page + 1,
                    'travel_location': travel_location,
                    'takeoff_time': takeoff_time,
                    'landing_time': landing_time,
                    'stops': stops,
                    'Airline': Airline,
                    'total_time_duration': total_time_duration,
                    'price': price,
                    'class_name': class_name,
                    'availabilities': availabilities,
                }

                collection.insert_one(data_dict)

    except Exception as e:
        print(f"Error: {e}")


if __name__ == '__main__':
    extract_flight_data()
