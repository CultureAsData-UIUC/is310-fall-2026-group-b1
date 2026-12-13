import time
import json
import requests
from bs4 import BeautifulSoup
from rich.console import Console

HEADERS = {
    "User-Agent": "is310-course/1.0 (https://khsieh314.github.io; katieh9@illinois.edu)"
}

url = "https://openlibrary.org"

params = {
    "q": "Iliad, Odyssey",
    "fields": "key, title, author_name, editions,",
    "format": "json"
}

response = requests.get(url + "/search.json", params=params, headers=HEADERS)
if response.status_code != 200:
    raise RuntimeError(f"API request failed: {response.status_code}")
print(response.text)

open_library_data = response.json()

with open("open_library_data.json", "w", encoding="utf-8") as file:
    json.dump(open_library_data, file, indent = 4)

print(open_library_data.get("numFound"))


#for book in response.get("docs", []):
    #editon_cover = book.get("docs",  {}).get("edition", {}).get("docs", {}).get("cover")
#    print(edition_key)