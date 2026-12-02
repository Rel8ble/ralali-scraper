"""Run the Ralali Scraper on Apify and save the rows to ralali-scraper.json / .csv.

pip install apify-client
Set APIFY_TOKEN in your environment (Apify console > Settings > Integrations).
"""
import csv
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ.get("APIFY_TOKEN", "<YOUR_APIFY_TOKEN>"))

run_input = {
    "searchTerms": [
        "minyak goreng",
        "https://www.ralali.com/c/kopi-hl1174",
        "https://www.ralali.com/v/kopibaraofficial"
    ],
    "maxResultsPerSearch": 200,
    "wholesaleOnly": True,
    "locations": [
        "Surabaya",
        "Jakarta Barat"
    ],
    "maxPrice": 1000000
}

run = client.actor("rel8ble/ralali-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"{len(items)} rows")

with open("ralali-scraper.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

if items:
    fields = sorted({k for row in items for k, v in row.items() if not isinstance(v, (dict, list))})
    with open("ralali-scraper.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(items)

for row in items[:5]:
    print(row.get("productId"), row.get("name"), row.get("productUrl"))
