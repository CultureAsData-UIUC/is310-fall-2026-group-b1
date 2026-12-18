# Import libraries for pauses, JSON files, and API requests.
import time
import os
import json
import requests

HEADERS = {"User-Agent": "is310-course/1.0 (https://khsieh314.github.io; katieh9@illinois.edu)"}
url = "https://openlibrary.org"
limit = 20
query = "Iliad, Odyssey"
cover_size = "S"  # Keep URLs and relative paths; images are downloaded separately.
# Keep every language here. Filter the saved data in the notebook instead.
# For local images, run prepare_bulk_cover_manifest.py then download_bulk_covers.py.
# CoverID URLs avoid the documented ISBN/OCLC/LCCN-specific rate limit.
# The pause below is for metadata requests, not a bulk image-download workaround.
output_file = "open_library_covers_paginated.json"
raw_file = "open_library_editions_raw.jsonl"

# 1. Read the existing JSON, or start a new dataset if it does not exist.
try:
    with open(output_file, encoding="utf-8") as file:
        output = json.load(file)
except FileNotFoundError:
    output = {"collection": {"query": query, "run_id": str(time.time_ns()),
                             "collection_complete": False}, "records": []}
if output["collection"]["query"] != query:
    raise ValueError("Use a different output filename for a different query.")
records = output["records"]
seen_editions = {record["edition_id"]: record for record in records}
run_id = output["collection"]["run_id"]
output["collection"]["collection_complete"] = False
print(f"Loaded {len(records)} saved editions", flush=True)

# Read saved raw pages so we do not request or append those pages again.
saved_pages = {}
try:
    with open(raw_file, encoding="utf-8") as file:
        for line in file:
            page = json.loads(line)
            if page["run_id"] == run_id and page["query"] == query:
                saved_pages[(page["work_id"], page["offset"])] = page["response"]
except FileNotFoundError:
    pass
print(f"Loaded {len(saved_pages)} saved edition pages", flush=True)

# 2. Reuse the search results, or collect them page by page if not saved yet.
if "search_results" not in output:
    books = []
    search_params = {"q": query, "fields": "key,title,author_name,editions",
                     "limit": limit, "page": 1}
    while True:
        time.sleep(1.1)
        search_response = requests.get(url + "/search.json", params=search_params, headers=HEADERS, timeout=60)
        search_response.raise_for_status()
        search_data = search_response.json()
        total = search_data.get("numFound", search_data.get("num_found"))
        if search_params["page"] == 1 and total is not None:
            print(f"Search: {total} results across {(total + limit - 1) // limit} pages", flush=True)
        page = search_data.get("docs", [])
        books.extend(page)
        print(f"Search page {search_params['page']}: {len(page)} results; {len(books)} collected", flush=True)
        if not page or (total is not None and len(books) >= total):
            break
        search_params["page"] += 1
    output["search_results"] = books
    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4, ensure_ascii=False)
else:
    books = output["search_results"]
    print(f"Using {len(books)} saved search results", flush=True)

work_key_list = list(dict.fromkeys(book["key"] for book in books))
work_lookups = output.setdefault("work_lookups", {})
edition_lookups = output.setdefault("edition_lookups", {})
# Existing records already contain many work titles, so reuse those too.
for record in records:
    for work in record["source_works"]:
        work_lookups.setdefault(work["work_id"], {"title": work.get("work_title")})

# 3. Get editions for each work. An ID ending in M is an edition, not a work.
for work_key in work_key_list:
    olid = work_key.rsplit("/", 1)[-1]
    is_edition = olid.endswith("M")
    if is_edition:
        work_key = "/books/" + olid
        if work_key not in edition_lookups:
            time.sleep(1.1)
            edition_response = requests.get(url + work_key + ".json", headers=HEADERS, timeout=60)
            edition_response.raise_for_status()
            edition_lookups[work_key] = edition_response.json()
        edition = edition_lookups[work_key]
        # Keep this edition and add its actual linked works to our list.
        for linked_work in edition.get("works", []):
            linked_key = "/works/" + linked_work["key"].rsplit("/", 1)[-1]
            if linked_key.endswith("W") and linked_key not in work_key_list:
                work_key_list.append(linked_key)
        work = {}
    elif olid.endswith("W"):
        work_key = "/works/" + olid
        if work_key not in work_lookups:
            time.sleep(1.1)
            works_response = requests.get(url + work_key + ".json", headers=HEADERS, timeout=60)
            works_response.raise_for_status()
            work_lookups[work_key] = works_response.json()
            with open(output_file, "w", encoding="utf-8") as file:
                json.dump(output, file, indent=4, ensure_ascii=False)
        work = work_lookups[work_key]
    else:
        raise ValueError(f"Unrecognized ID: {work_key}")

    offset = 0
    while True:
        # Use a saved page if available; otherwise request the next page.
        cached = (work_key, offset) in saved_pages
        if cached:
            edition_data = saved_pages[(work_key, offset)]
        elif is_edition:
            edition_data = {"size": 1, "entries": [edition]}
        else:
            time.sleep(1.1)
            edition_response = requests.get(url + work_key + "/editions.json",
                                            params={"limit": limit, "offset": offset}, headers=HEADERS, timeout=60)
            edition_response.raise_for_status()
            edition_data = edition_response.json()

        # Append new raw responses as one JSON object per line (.jsonl).
        if not cached:
            with open(raw_file, "a", encoding="utf-8") as file:
                json.dump({"run_id": run_id, "query": query, "work_id": work_key,
                           "offset": offset, "response": edition_data}, file, ensure_ascii=False)
                file.write("\n")
            saved_pages[(work_key, offset)] = edition_data

        total = edition_data.get("size")
        if offset == 0 and total is not None:
            print(f"{work_key}: {total} editions across {(total + limit - 1) // limit} pages", flush=True)
        editions = edition_data.get("entries", [])

        # 4. Combine edition metadata and cover URLs, avoiding repeated editions.
        for edition in editions:
            key = edition["key"]
            source_work = {"work_id": work_key, "work_title": work.get("title")}
            # Refresh metadata from saved raw pages as well as new API responses.
            # Authors are ID references, not necessarily names or translators.
            # Contributions are free text; contributors can have explicit roles.
            # Keep those fields separate from publishers and from one another.
            # Empty ISBNs/languages stay empty: do not guess from the work or title.
            cover_ids = list(dict.fromkeys(cover_id for cover_id in (edition.get("covers") or [])
                                           if type(cover_id) is int and cover_id > 0))
            # Relative paths travel with the project when Katie clones/downloads it.
            # This checks file presence, not image validity or the catalog match.
            covers = []
            for cover_id in cover_ids:
                local_path = f"covers/{cover_id}-{cover_size}.jpg"
                covers.append({
                    "cover_id": cover_id,
                    "cover_image": f"https://covers.openlibrary.org/b/id/{cover_id}-{cover_size}.jpg?default=false",
                    "local_image_path": local_path,
                    "local_image_available": os.path.isfile(local_path),
                })
            metadata = {
                "title": edition.get("title"),
                "publish_date": edition.get("publish_date"),
                "publishers": edition.get("publishers") or [],
                "authors": edition.get("authors") or [],
                "by_statement": edition.get("by_statement"),
                "contributions": edition.get("contributions") or [],
                "contributors": edition.get("contributors") or [],
                "languages": [language["key"] for language in (edition.get("languages") or [])
                              if language.get("key")],
                "isbn_10": edition.get("isbn_10") or [],
                "isbn_13": edition.get("isbn_13") or [],
                "physical_format": edition.get("physical_format"),
                "linked_work_ids": [w["key"] for w in (edition.get("works") or [])],
                # Several distinct covers per edition are valid.
                "covers": covers,
            }
            if key in seen_editions:
                record = seen_editions[key]
                record.update(metadata)
                if not is_edition and work_key not in [w["work_id"] for w in record["source_works"]]:
                    record["source_works"].append(source_work)
                continue
            record = {
                "edition_id": key,
                "edition_url": url + key,
                "source_works": [] if is_edition else [source_work],
            }
            record.update(metadata)
            records.append(record)
            seen_editions[key] = record

        # Offset counts returned entries, including any duplicates we skipped.
        offset += len(editions)
        print(f"{work_key}: {len(editions)} entries {'from saved page' if cached else 'from API'}; {offset} processed", flush=True)
        finished = not editions or (total is not None and offset >= total)
        output["collection"].update(last_work_id=work_key, next_offset=offset)
        # Save after new pages and at the end of each work. Saved records remain
        # available if a later API request fails.
        if not cached or finished:
            with open(output_file, "w", encoding="utf-8") as file:
                json.dump(output, file, indent=4, ensure_ascii=False)
        if finished:
            break

# 5. Mark complete after every work has finished.
output["collection"]["collection_complete"] = not output.get("unresolved_keys")
with open(output_file, "w", encoding="utf-8") as file:
    json.dump(output, file, indent=4, ensure_ascii=False)
print(f"Saved {len(records)} unique editions to {output_file}", flush=True)

# Report missingness rather than treating incomplete catalog records as failures.
for field in ["authors", "contributions", "contributors", "languages"]:
    print(f"{field}: {sum(bool(record.get(field)) for record in records)} / {len(records)} editions")
print(f"ISBN (10 or 13): {sum(bool(r.get('isbn_10') or r.get('isbn_13')) for r in records)} / {len(records)} editions")
print(f"Editions with listed covers: {sum(bool(r['covers']) for r in records)} / {len(records)}")
print(f"Unique listed CoverIDs: {len({c['cover_id'] for r in records for c in r['covers']})}")
print(f"Unique covers found locally: {len({c['cover_id'] for r in records for c in r['covers'] if c.get('local_image_available')})}")
print("Local availability reflects this run. The notebook checks paths again when displaying images.")
print("Cover URLs are catalog references, not verified images. Use the bulk scripts for local files.")