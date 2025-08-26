import json
from curl_cffi import requests
import re


def get_csrftoken(cookie):
    csrf = re.findall(r"csrftoken=([^;]+)", cookie)[0]
    return csrf


def get_headers(cookie, username):
    csrf = get_csrftoken(cookie)
    headers = {
        "accept": "application/json, text/javascript, */*, q=0.01",
        "accept-language": "en-US,en;q=0.9",
        "priority": "u=1, i",
        "referer": "https://www.pinterest.com/",
        "screen-dpr": "1.25",
        "sec-ch-ua": '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
        "sec-ch-ua-full-version-list": '"Not;A=Brand";v="99.0.0.0", "Google Chrome";v="139.0.7258.139", "Chromium";v="139.0.7258.139"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-model": '""',
        "sec-ch-ua-platform": '"Windows"',
        "sec-ch-ua-platform-version": '"19.0.0"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
        "x-app-version": "aadaff7",
        "x-b3-flags": "0",
        "x-csrftoken": csrf,
        "x-b3-parentspanid": "611ed1ab9c34aac0",
        "x-b3-spanid": "24cf06a805ef5869",
        "x-b3-traceid": "611ed1ab9c34aac0",
        "x-pinterest-appstate": "active",
        "x-pinterest-pws-handler": "www/[username].js",
        "x-pinterest-source-url": f"/{username}/",
        "x-requested-with": "XMLHttpRequest",
        "cookie": cookie,
    }
    return headers


def get_user_id(cookie, username):
    headers = get_headers(cookie, username)
    params = {
        "source_url": f"/{username}/",
        "data": f'{{"options":{{"username":"{username}"}},"context":{{}}}}',
    }

    response = requests.get(
        "https://www.pinterest.com/resource/UserResource/get/",
        params=params,
        headers=headers,
        impersonate="safari_ios",
    )
    data = response.json()

    status = data["resource_response"]["status"]
    user_id = data["resource_response"]["data"]["id"]

    return user_id


def follow(user_id, cookie, username):
    headers = get_headers(cookie, username)
    data = {
        "source_url": f"/{username}/",
        "data": f'{{"options":{{"user_id":"{user_id}"}},"context":{{}}}}',
    }
    response = requests.post(
        "https://www.pinterest.com/resource/UserFollowResource/create/",
        headers=headers,
        data=data,
        impersonate="safari_ios",
    )
    if response.status_code == 200:
        return True
    else:
        return False
