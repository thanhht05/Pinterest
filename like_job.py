import requests

from follow_api import get_csrftoken


def get_headers(cookie, id):
    csrf = get_csrftoken(cookie)

    headers = {
        "accept": "application/json, text/javascript, */*, q=0.01",
        "accept-language": "en-US,en;q=0.9",
        "content-type": "application/x-www-form-urlencoded",
        "origin": "https://www.pinterest.com",
        "priority": "u=1, i",
        "referer": "https://www.pinterest.com/",
        "screen-dpr": "1.25",
        "sec-ch-ua": '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
        "sec-ch-ua-full-version-list": '"Not;A=Brand";v="99.0.0.0", "Google Chrome";v="139.0.7258.155", "Chromium";v="139.0.7258.155"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-model": '""',
        "sec-ch-ua-platform": '"Windows"',
        "sec-ch-ua-platform-version": '"19.0.0"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
        "x-app-version": "9d30d92",
        "x-csrftoken": csrf,
        "x-pinterest-appstate": "active",
        "x-pinterest-pws-handler": "www/pin/[id].js",
        "x-pinterest-source-url": f"/pin/{id}/",
        "x-requested-with": "XMLHttpRequest",
        "cookie": cookie,
    }
    return headers


def like(cookie: str, job_data):
    pin_id = job_data["object_id"]
    headers = get_headers(cookie)
    data = {
        "source_url": f"/pin/{pin_id}/",
        "data": f'{{"options":{{"pin_id":"{pin_id}","reaction_type":1,"client_tracking_params":"CwABAAAAEDMyOTgxMzU5NTc1NDA0MDQKAAIAAAGZEtFzBQYAAwAACgAGAAAAAAAAANMLAAcAAAAKbmdhcGkvcHJvZAsACAAAACAyYjhmY2Y0YmYyMjNmM2E4YzU5NDY2MmQ5YjlmODlhNwA"}},"context":{{}}}}',
    }

    response = requests.post(
        "https://www.pinterest.com/resource/ReactionsResource/update/",
        headers=headers,
        data=data,
    )
    if response.status_code == 200:
        return True
    else:
        return False
