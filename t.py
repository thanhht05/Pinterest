import re

url = "https://www.pinterest.com/Kennethmilltonedwin/"
username = re.findall(r"https?://(?:www\.)?pinterest\.com/([^/]+)/?", url)[0]
print(username)
