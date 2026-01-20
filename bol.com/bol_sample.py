from curl_cffi import requests
import pydash
import json
from parsel import Selector
from pymongo import MongoClient
import re

cookies = {
    '_abck': '9F9AE24B08A18687BF30B8742E08EB2D~-1~YAAQDYR7XMBDuHWbAQAATgS1oQ+eXXzmoM7fyz19ifjMxEZ9X9AT5rlVcEJpWkYe/VkscHr/QvOiiC8Kmet+VGkBEMq53KfNScSXgXmwdTsqq2+K6IOGbCp0zd7RFp/SZGQIxzYdeeuOHjSNQtBx5IliB+tOLFRGKbSLjlTPgCWKrp42IJLwmtrgTekJOOU6yCjW7Pz/zmFcUq2Y3hPgoiyk4JNl7ZMEAVZWlS1SKp/9I5LxM5hqRtugMfJ9+2qtgvssCzMUq6GehEIEPEvA3Lr9zlwE0z980gufUziZjdN/yQc4KoQ7MaPQdXTCmhE7g6P7YGuLjTLAZJPFB3PKQHzXwzvzQpYjN+xAhgTH8G7XQS/qqzaPBaXr+aVXrmy8PAWjkSrAYFTf2L6fsf0QeXxTwXEL2qd8sfxc29re185NPbIO4RaumunCOYWv6q+67YAJF9w=~-1~-1~-1~-1~-1',
    'BUI': '775e7769-6e90-46f0-942a-4c2f157c1853',
    'XSC': 'wpVd1wDY15mTyh0vMTJ3hQE9EoidYoAM',
    'ak_bmsc': 'A8E3A23AB87A79B0D4B61F9D14BEC090~000000000000000000000000000000~YAAQTAkgF5Dy/S+bAQAARju1oR4OXSDbW2m7ul217mypjv/OarBLpFwRYa8cCUQDpBIfLYshmT/JvOkgnLiPHLQ1FfvsJAdxRJvJZJY1h5heDbyI+w33rna2bnxJzlImoOWadJf1GYeONghCKtOW7b3FlHSCGL73EiP8EebbTHjGkpROgi3uZsU6hiwe4MIsK7h625F2hngPbAAtstqF0nifI1ZN5xuopYAYM3XnvB/04jlkhQrp/zoIzd+RfvkXX9OWTglm3HvBVJOH6yYiRZSlfb9iN+sYO4wpZ8EhK6aeTNl+qFvQWlk+J1jYFP82IC/PMFQ2XafDrsm7epdJx0o6zlwf1Tgc++e01TaHBSSxzwlNddGYdifBbYg2UotxeSVIwI12AsA=',
    'sbsd_c': '4~1~68736477~0~0~0~pls8wz3gqtfzVsrHb630Lt/z8lzw0n7C9OdA1YRF4ihVggPrApPs8tWUMm8TLz5zdNYqjfZ0tUFk14qm0BX9aFf2VpCix496qUI0XqiAQz6mDJwV64IgxIIoeTj6+QBMh85PRgf7K3fEAjfujvZT7NZ21rFjjMUcsxukooYCHdyNGPxp7e80f45lQGtBOUYPAS2dHs6+LkyGorWbmCokqegFXr99A3/GDbuQ0wznyIGn+hTGOBjuHgiVdZzSE1YDBR',
    'shopping_session_id': '59e19f1ec30b782e86630dff8465d71414f6d91891a7feb6af74cdded151194a',
    'bltgSessionId': '39e98314-1dd1-40e2-853a-8d88e634d4c2',
    'XSRF-TOKEN': 'cceeb6e7-7904-4188-8c3a-be88bf9997ec',
    'locale': 'NL',
    'language': 'nl-NL',
    '__eoi': 'ID=9b9c92ef461ca8e4:T=1767944581:RT=1767944581:S=AA-AfjaBV-1apPv7DwGwwXr1nW9D',
    'rl_anonymous_id': 'RS_ENC_v3_ImE2MjVhZDY2LTQ1NmQtNGMxZS1hMDc5LWY5ZTgyMzkzMzM3MyI%3D',
    'rl_page_init_referrer': 'RS_ENC_v3_Imh0dHBzOi8vd3d3LmJvbC5jb20vIg%3D%3D',
    'rl_page_init_referring_domain': 'RS_ENC_v3_Ind3dy5ib2wuY29tIg%3D%3D',
    'rl_trait': 'RS_ENC_v3_eyJjbGllbnRJZCI6Ijc3NWU3NzY5LTZlOTAtNDZmMC05NDJhLTRjMmYxNTdjMTg1MyIsInJlY29nbml0aW9uVHlwZSI6ImFub255bW91cyIsInNob3BDb3VudHJ5IjoibmwiLCJzaG9wTGFuZ3VhZ2UiOiJubCJ9',
    'bolConsentChoices': 'source#OFC|version#6|int-tran#true|ext-tran#true|int-beh#true|ext-beh#true',
    '_gcl_au': '1.1.401434397.1767944594',
    '_fbp': 'fb.1.1767944594903.546871288304211312',
    'sbsd_o': 'ACCCBE5660FCD1A37761DE84E20C1ED8F5883F3443C17BA83A34549256947FB0~1~szzR4SuMf5Eh7LsNOzsfIGenXQee01iRjF5DCzjsZLFupHVrTzG6fJRx17StHEN9a7Q6m9M9kvZEoWwVsB4kwX2UN2dIDM/9oKrYv/vDRQKvwqP5dHpYC/q8JyHNrLtsaeFBwpuBJMPrwfbSR+4nr8IWQkrGQkc+jtAsvSwionho2FuwO6ef6IxrrAbPRTX8ab55OubcYTI0Vj/8VNDgfKloLbZyXv6ydgvAtyf+1x0TAGdlrZ6w9M7SYNbmpw0d8',
    'sbsd': 'srs7rKeDt63S1wOTSNTysSt7eQ8nIk3ftfnBK35xC4FYS9LdyJ/dRe4xAB8Y66mPVxd1wH3+PY99KpYsDib+2wb3gDC1N/UhefErSujjVONIYx4Pg456+unpe4mmnaZj0lfFIZTnQbmUr6wdSU9T+oGE5/wNLy96qcN7KoKq/+Z8EfC3HMiW3nzsqDAX7Ix13btVR97kF5afch5HKSkZQTkq7LpWbpGm6gfbBac2+2c/mYHQppARe0gAi1nq3D5rvzGaAv3Gqkj02loJEW++CUN5CCmU7PfXY1HcaHeRzhjIACb0Lt58voXJSPnrRtb5E0ubP7+m6J3Z1KfsBzeN4oXTx4sMEu4L4ZpMFpD1hfdzWt0PYxegR6Ne0cG9eK7h6oHwJknEDkzmQpwjRhpmh4dGCkWVOjpYviAx4jZ9ul7vGjU+BOFvwM9/XyYThLv4MzKJ0gFSZFsb1nPJeekD7NUU4+WOAfYp/Lzdf1IzHL0zdNJcN4eUD4+cbbalSZ3HISzaa7O7lvDtAIV32Q74WsbrKealOoRZnYGCFLdTVX/fDQqfRWBzxJYs8vSqR7ZEhJUN9L7O65rwK5H2/cYE4yAdVsxs7PcSadXNrYGzy1H/vWoA4zNKa5DGZJkq2gM7TenjIuD2AGcohOBS1hbZOvpsqOiP0VuovwAOU6BT563M=',
    'bm_sz': 'F3A2B8EBBF447F032AC00439D9D5C342~YAAQTAkgF6AZ/i+bAQAAcAO3oR4CLqaM6djzVRxV8DzAgp4QLCV4st9BjUoIHoJlsmWSa+9nxppmw63nOl4f1n0i/Jq1xfWTYbvVqmkBWs+9wRHop8CtQGkfHZiFmKIpOMlzUfc9f3xIHVwQAsqnDeIrZSJK+vwLaUoO7wBEsQFKgSuqbMwv0LlsbhQXfG/MEs7YEUc7RMtVm8sGcoplgFaqhSmcEWLmZNV8gJDp3nbryUF/wxOHuq4Kq9DwWela5kB8W4e85o3iKQlXhtcDiEWMV71DAt9kHwayUi0kdiLwA1J1WrCnKRmwDvW4YmA3kTElsBOJAxlorotDauvFs4BZ3NQn2IUgX4DADK9eiqVzVxk0QIFrNMhhRKtlzDi3K9FPW9P6Ss63/kQ0tufIsaU8b7rIb/sLks3Q~3159096~3162692',
    '_ga': 'GA1.1.1770902071.1767944685',
    'P': '.wspc-deployment-76694f5c7-68mrr',
    'bm_lso': 'ACCCBE5660FCD1A37761DE84E20C1ED8F5883F3443C17BA83A34549256947FB0~1~szzR4SuMf5Eh7LsNOzsfIGenXQee01iRjF5DCzjsZLFupHVrTzG6fJRx17StHEN9a7Q6m9M9kvZEoWwVsB4kwX2UN2dIDM/9oKrYv/vDRQKvwqP5dHpYC/q8JyHNrLtsaeFBwpuBJMPrwfbSR+4nr8IWQkrGQkc+jtAsvSwionho2FuwO6ef6IxrrAbPRTX8ab55OubcYTI0Vj/8VNDgfKloLbZyXv6ydgvAtyf+1x0TAGdlrZ6w9M7SYNbmpw0d8~1767944704702',
    'ga_client_id': '1770902071.1767944685',
    'ga_session_id': '1767944684',
    '_uetsid': '1d32ff60ed2f11f0a24d2147ef23a7ce',
    '_uetvid': '1d3368c0ed2f11f08711ebdc74217d52',
    '_ga_MY1G523SMZ': 'GS2.1.s1767944684$o1$g1$t1767944733$j11$l0$h0',
    'rl_session': 'RS_ENC_v3_eyJhdXRvVHJhY2siOnRydWUsInRpbWVvdXQiOjE4MDAwMDAsImV4cGlyZXNBdCI6MTc2Nzk0NjU0MjI5OSwiaWQiOjE3Njc5NDQ1ODE1ODAsInNlc3Npb25TdGFydCI6ZmFsc2V9',
    'bm_sv': '3EF33269F9FA4729544747588C69F853~YAAQTAkgF1ot/i+bAQAAH/a3oR580isEUNgyEmivmGkw8CFxriwA/l1i1sk3JX2S9kAPQ4y33Iwc8TdB2tRTU9FckfhdI7P0MY23rYiohJx82RJyOtqLZW+m+QkeapU/SsfmNxbAfORD2lk9dSxCBL22inz7tLjLyf440xEy6zMUNHO+S93dAFLYLsStsKCzu5qqTtOgYEgtzNjsjlm2uK4rKEo2JDt0fHEm5E97T5Bm7yqFNSjqZEi/OM+P5A==~1',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9,hi;q=0.8',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'referer': 'https://www.bol.com/nl/nl/',
    'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    # 'cookie': '_abck=9F9AE24B08A18687BF30B8742E08EB2D~-1~YAAQDYR7XMBDuHWbAQAATgS1oQ+eXXzmoM7fyz19ifjMxEZ9X9AT5rlVcEJpWkYe/VkscHr/QvOiiC8Kmet+VGkBEMq53KfNScSXgXmwdTsqq2+K6IOGbCp0zd7RFp/SZGQIxzYdeeuOHjSNQtBx5IliB+tOLFRGKbSLjlTPgCWKrp42IJLwmtrgTekJOOU6yCjW7Pz/zmFcUq2Y3hPgoiyk4JNl7ZMEAVZWlS1SKp/9I5LxM5hqRtugMfJ9+2qtgvssCzMUq6GehEIEPEvA3Lr9zlwE0z980gufUziZjdN/yQc4KoQ7MaPQdXTCmhE7g6P7YGuLjTLAZJPFB3PKQHzXwzvzQpYjN+xAhgTH8G7XQS/qqzaPBaXr+aVXrmy8PAWjkSrAYFTf2L6fsf0QeXxTwXEL2qd8sfxc29re185NPbIO4RaumunCOYWv6q+67YAJF9w=~-1~-1~-1~-1~-1; BUI=775e7769-6e90-46f0-942a-4c2f157c1853; XSC=wpVd1wDY15mTyh0vMTJ3hQE9EoidYoAM; ak_bmsc=A8E3A23AB87A79B0D4B61F9D14BEC090~000000000000000000000000000000~YAAQTAkgF5Dy/S+bAQAARju1oR4OXSDbW2m7ul217mypjv/OarBLpFwRYa8cCUQDpBIfLYshmT/JvOkgnLiPHLQ1FfvsJAdxRJvJZJY1h5heDbyI+w33rna2bnxJzlImoOWadJf1GYeONghCKtOW7b3FlHSCGL73EiP8EebbTHjGkpROgi3uZsU6hiwe4MIsK7h625F2hngPbAAtstqF0nifI1ZN5xuopYAYM3XnvB/04jlkhQrp/zoIzd+RfvkXX9OWTglm3HvBVJOH6yYiRZSlfb9iN+sYO4wpZ8EhK6aeTNl+qFvQWlk+J1jYFP82IC/PMFQ2XafDrsm7epdJx0o6zlwf1Tgc++e01TaHBSSxzwlNddGYdifBbYg2UotxeSVIwI12AsA=; sbsd_c=4~1~68736477~0~0~0~pls8wz3gqtfzVsrHb630Lt/z8lzw0n7C9OdA1YRF4ihVggPrApPs8tWUMm8TLz5zdNYqjfZ0tUFk14qm0BX9aFf2VpCix496qUI0XqiAQz6mDJwV64IgxIIoeTj6+QBMh85PRgf7K3fEAjfujvZT7NZ21rFjjMUcsxukooYCHdyNGPxp7e80f45lQGtBOUYPAS2dHs6+LkyGorWbmCokqegFXr99A3/GDbuQ0wznyIGn+hTGOBjuHgiVdZzSE1YDBR; shopping_session_id=59e19f1ec30b782e86630dff8465d71414f6d91891a7feb6af74cdded151194a; bltgSessionId=39e98314-1dd1-40e2-853a-8d88e634d4c2; XSRF-TOKEN=cceeb6e7-7904-4188-8c3a-be88bf9997ec; locale=NL; language=nl-NL; __eoi=ID=9b9c92ef461ca8e4:T=1767944581:RT=1767944581:S=AA-AfjaBV-1apPv7DwGwwXr1nW9D; rl_anonymous_id=RS_ENC_v3_ImE2MjVhZDY2LTQ1NmQtNGMxZS1hMDc5LWY5ZTgyMzkzMzM3MyI%3D; rl_page_init_referrer=RS_ENC_v3_Imh0dHBzOi8vd3d3LmJvbC5jb20vIg%3D%3D; rl_page_init_referring_domain=RS_ENC_v3_Ind3dy5ib2wuY29tIg%3D%3D; rl_trait=RS_ENC_v3_eyJjbGllbnRJZCI6Ijc3NWU3NzY5LTZlOTAtNDZmMC05NDJhLTRjMmYxNTdjMTg1MyIsInJlY29nbml0aW9uVHlwZSI6ImFub255bW91cyIsInNob3BDb3VudHJ5IjoibmwiLCJzaG9wTGFuZ3VhZ2UiOiJubCJ9; bolConsentChoices=source#OFC|version#6|int-tran#true|ext-tran#true|int-beh#true|ext-beh#true; _gcl_au=1.1.401434397.1767944594; _fbp=fb.1.1767944594903.546871288304211312; sbsd_o=ACCCBE5660FCD1A37761DE84E20C1ED8F5883F3443C17BA83A34549256947FB0~1~szzR4SuMf5Eh7LsNOzsfIGenXQee01iRjF5DCzjsZLFupHVrTzG6fJRx17StHEN9a7Q6m9M9kvZEoWwVsB4kwX2UN2dIDM/9oKrYv/vDRQKvwqP5dHpYC/q8JyHNrLtsaeFBwpuBJMPrwfbSR+4nr8IWQkrGQkc+jtAsvSwionho2FuwO6ef6IxrrAbPRTX8ab55OubcYTI0Vj/8VNDgfKloLbZyXv6ydgvAtyf+1x0TAGdlrZ6w9M7SYNbmpw0d8; sbsd=srs7rKeDt63S1wOTSNTysSt7eQ8nIk3ftfnBK35xC4FYS9LdyJ/dRe4xAB8Y66mPVxd1wH3+PY99KpYsDib+2wb3gDC1N/UhefErSujjVONIYx4Pg456+unpe4mmnaZj0lfFIZTnQbmUr6wdSU9T+oGE5/wNLy96qcN7KoKq/+Z8EfC3HMiW3nzsqDAX7Ix13btVR97kF5afch5HKSkZQTkq7LpWbpGm6gfbBac2+2c/mYHQppARe0gAi1nq3D5rvzGaAv3Gqkj02loJEW++CUN5CCmU7PfXY1HcaHeRzhjIACb0Lt58voXJSPnrRtb5E0ubP7+m6J3Z1KfsBzeN4oXTx4sMEu4L4ZpMFpD1hfdzWt0PYxegR6Ne0cG9eK7h6oHwJknEDkzmQpwjRhpmh4dGCkWVOjpYviAx4jZ9ul7vGjU+BOFvwM9/XyYThLv4MzKJ0gFSZFsb1nPJeekD7NUU4+WOAfYp/Lzdf1IzHL0zdNJcN4eUD4+cbbalSZ3HISzaa7O7lvDtAIV32Q74WsbrKealOoRZnYGCFLdTVX/fDQqfRWBzxJYs8vSqR7ZEhJUN9L7O65rwK5H2/cYE4yAdVsxs7PcSadXNrYGzy1H/vWoA4zNKa5DGZJkq2gM7TenjIuD2AGcohOBS1hbZOvpsqOiP0VuovwAOU6BT563M=; bm_sz=F3A2B8EBBF447F032AC00439D9D5C342~YAAQTAkgF6AZ/i+bAQAAcAO3oR4CLqaM6djzVRxV8DzAgp4QLCV4st9BjUoIHoJlsmWSa+9nxppmw63nOl4f1n0i/Jq1xfWTYbvVqmkBWs+9wRHop8CtQGkfHZiFmKIpOMlzUfc9f3xIHVwQAsqnDeIrZSJK+vwLaUoO7wBEsQFKgSuqbMwv0LlsbhQXfG/MEs7YEUc7RMtVm8sGcoplgFaqhSmcEWLmZNV8gJDp3nbryUF/wxOHuq4Kq9DwWela5kB8W4e85o3iKQlXhtcDiEWMV71DAt9kHwayUi0kdiLwA1J1WrCnKRmwDvW4YmA3kTElsBOJAxlorotDauvFs4BZ3NQn2IUgX4DADK9eiqVzVxk0QIFrNMhhRKtlzDi3K9FPW9P6Ss63/kQ0tufIsaU8b7rIb/sLks3Q~3159096~3162692; _ga=GA1.1.1770902071.1767944685; P=.wspc-deployment-76694f5c7-68mrr; bm_lso=ACCCBE5660FCD1A37761DE84E20C1ED8F5883F3443C17BA83A34549256947FB0~1~szzR4SuMf5Eh7LsNOzsfIGenXQee01iRjF5DCzjsZLFupHVrTzG6fJRx17StHEN9a7Q6m9M9kvZEoWwVsB4kwX2UN2dIDM/9oKrYv/vDRQKvwqP5dHpYC/q8JyHNrLtsaeFBwpuBJMPrwfbSR+4nr8IWQkrGQkc+jtAsvSwionho2FuwO6ef6IxrrAbPRTX8ab55OubcYTI0Vj/8VNDgfKloLbZyXv6ydgvAtyf+1x0TAGdlrZ6w9M7SYNbmpw0d8~1767944704702; ga_client_id=1770902071.1767944685; ga_session_id=1767944684; _uetsid=1d32ff60ed2f11f0a24d2147ef23a7ce; _uetvid=1d3368c0ed2f11f08711ebdc74217d52; _ga_MY1G523SMZ=GS2.1.s1767944684$o1$g1$t1767944733$j11$l0$h0; rl_session=RS_ENC_v3_eyJhdXRvVHJhY2siOnRydWUsInRpbWVvdXQiOjE4MDAwMDAsImV4cGlyZXNBdCI6MTc2Nzk0NjU0MjI5OSwiaWQiOjE3Njc5NDQ1ODE1ODAsInNlc3Npb25TdGFydCI6ZmFsc2V9; bm_sv=3EF33269F9FA4729544747588C69F853~YAAQTAkgF1ot/i+bAQAAH/a3oR580isEUNgyEmivmGkw8CFxriwA/l1i1sk3JX2S9kAPQ4y33Iwc8TdB2tRTU9FckfhdI7P0MY23rYiohJx82RJyOtqLZW+m+QkeapU/SsfmNxbAfORD2lk9dSxCBL22inz7tLjLyf440xEy6zMUNHO+S93dAFLYLsStsKCzu5qqTtOgYEgtzNjsjlm2uK4rKEo2JDt0fHEm5E97T5Bm7yqFNSjqZEi/OM+P5A==~1',
}

params = {
    'suggestionType': 'category',
    'suggestFragment': 'auto motor',
    'page': '2',
    'bltgh': '5ccb7f6b-2de7-45d6-a645-d46a01cdcaff.g.i.QueryContextHook',
}

response = requests.get('https://www.bol.com/nl/nl/l/auto-motor/43646/', params=params, cookies=cookies,
                        headers=headers, impersonate="chrome99_android")
print(f"Status Code: {response.status_code}")

# Save response for debugging
with open('response.html', 'w', encoding='utf-8') as f:
    f.write(response.text)

selector = Selector(text=response.text)

# Get the script content
script_content = selector.xpath(
    '//script[contains(text(), "window.__reactRouterContext.streamController.enqueue")]/text()').get()

if script_content:
    # Find ALL complete JSON arrays in the enqueue data
    pattern = r'window\.__reactRouterContext\.streamController\.enqueue\("(.*?)"\);'
    matches = re.findall(pattern, script_content, re.DOTALL)

    if matches:
        full_stream = matches[0]
        full_stream = full_stream.replace('\\"', '"').replace('\\\\', '\\')

        print(f"Stream length: {len(full_stream)}")

        # Regex to find complete JSON arrays (handles nested arrays)
        # This is a simplified version - for complex cases, use a proper parser
        json_arrays = []
        pos = 0
        while pos < len(full_stream):
            if full_stream[pos] == '[':
                # Found start of array
                start = pos
                depth = 0
                in_string = False
                escape_next = False

                # Scan forward to find matching ]
                while pos < len(full_stream):
                    char = full_stream[pos]

                    if escape_next:
                        escape_next = False
                    elif char == '\\':
                        escape_next = True
                    elif char == '"' and not escape_next:
                        in_string = not in_string
                    elif not in_string:
                        if char == '[':
                            depth += 1
                        elif char == ']':
                            depth -= 1
                            if depth == 0:
                                # Found complete array
                                array_str = full_stream[start:pos + 1]
                                try:
                                    array_data = json.loads(array_str)
                                    json_arrays.append(array_data)
                                    print(f"Found array at positions {start}-{pos + 1}, length: {len(array_str)}")
                                except:
                                    pass
                                break
                    pos += 1
                else:
                    # Didn't find matching ]
                    break
            pos += 1

        print(f"\nFound {len(json_arrays)} complete JSON arrays")

        if json_arrays:
            # Save all arrays
            with open('extracted_arrays.json', 'w', encoding='utf-8') as f:
                json.dump(json_arrays, f, indent=2, ensure_ascii=False)

            # The first array is usually the main data
            main_data = json_arrays[0]
            print(f"\nMain data type: {type(main_data)}")

            if isinstance(main_data, list):
                print(f"Main data length: {len(main_data)}")


                # Try to find product data
                def extract_products(data, path=""):
                    products = []

                    if isinstance(data, dict):
                        # Check if this looks like product data
                        product_keys = ['id', 'title', 'name', 'price', 'image', 'url', 'ean', 'productId']
                        if any(key.lower() in str(k).lower() for k in data.keys() for key in product_keys):
                            products.append(data)

                        # Recursively check values
                        for k, v in data.items():
                            products.extend(extract_products(v, f"{path}.{k}"))

                    elif isinstance(data, list):
                        for i, item in enumerate(data):
                            products.extend(extract_products(item, f"{path}[{i}]"))

                    return products


                products = extract_products(main_data)
                print(f"\nFound {len(products)} potential product objects")

                if products:
                    # Save products
                    with open('extracted_products.json', 'w', encoding='utf-8') as f:
                        json.dump(products, f, indent=2, ensure_ascii=False)
                    print(f"Saved products to 'extracted_products.json'")

                    # Show sample
                    print("\nSample product:")
                    if products[0]:
                        for key, value in list(products[0].items())[:10]:
                            print(f"  {key}: {value}")
