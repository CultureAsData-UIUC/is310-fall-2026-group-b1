import time
import json
import requests
from bs4 import BeautifulSoup
from rich.console import Console

HEADERS = {
    "User-Agent": "is310-course/1.0 (https://khsieh314.github.io; katieh9@illinois.edu)"
}

url = "https://openlibrary.org"

search_params = {
    "q": "Iliad, Odyssey",
    "fields": "key,title,author_name,editions",
    "format": "json",
    "page": 1,
    "limit": 50
}

search_response = requests.get(url + "/search.json", params=search_params, headers=HEADERS, timeout=60)
print(search_response.url)
if search_response.status_code != 200:
    raise RuntimeError(f"Search API request failed: {search_response.status_code}")
print(search_response.text)

open_library_data = search_response.json()

with open("open_library_data.json", "w", encoding="utf-8") as file:
    json.dump(open_library_data, file, indent = 4)

#print(open_library_data.get("numFound")) This worked!!

work_key_list = []
edition_key_list = []

for book in open_library_data.get("docs", []):
    work_key = book.get("key")
    work_key_list.append(work_key)
    edition_key = book.get("editions", {}).get("docs", [])
    if len(edition_key) == 1:
        edition_key_list.append(edition_key[0].get("key"))
    
#print(work_key_list, edition_key_list)

image_url = "https://covers.openlibrary.org/b/olid/"

olids = [i.split("/")[2] for i in edition_key_list]
print(olids)

for ol_string in olids:
    image_response = requests.get(image_url + ol_string + "-S.jpg", headers=HEADERS)
    if image_response.status_code != 200:
        raise RuntimeError(f"Image API request failed: {image_response.status_code}")
print(image_response.text)

open_library_covers = image_response.json()

with open("open_library_covers.json", "w", encoding="utf-8") as file:
    json.dump(open_library_covers, file, indent = 4)

#for key in work_key_list, edition_key_list:
#    split_keys = key.split(key)
#    olids.append(split_keys)

'''
works_params = {
    "field": "title, cover_image",
    "format": "json"
}

for work_string in work_key_list:
    works_response = requests.get(url + work_string + ".json", params=works_params, headers=HEADERS)
    if works_response.status_code != 200:
        raise RuntimeError(f"Works API request failed: {works_response.status_code}")
#    print(works_response.text)


edition_params = {
    "field": "title, publisher, publish_date, ISBN",
    "format": "json"
}

for edition_string in edition_key_list:
    edition_response = requests.get(url + edition_string + "/editions.json", params=edition_params, headers=HEADERS)
    if edition_response.status_code != 200:
        raise RuntimeError(f"Edition API request failed: {edition_response.status_code}")
#    print(edition_response.text)
'''