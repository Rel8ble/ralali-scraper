# Ralali Scraper - Indonesia B2B Wholesale Prices & MOQ

**Ralali scraper** and unofficial **Ralali API**: export products and suppliers from **Ralali.com, Indonesia's B2B wholesale marketplace**, by keyword, category or supplier store, with **price in rupiah, wholesale price tiers (harga grosir), minimum order (MOQ)**, unit, stock, category path, supplier city and seller membership. Download as JSON, CSV or Excel. Use it for **Indonesia sourcing**, wholesale price research, supplier shortlists and B2B lead lists.

- **What goes in:** product keywords in Indonesian or English (`kopi`, `beras`, `minyak goreng`, `safety shoes`, `mesin las`) or Ralali URLs: search pages, categories (`/c/kopi-hl1174`), a supplier store (`/v/<store>`) or one product (`/v/<store>/product/<product>`). Optional filters: wholesale tiers only, min / max price (IDR), supplier cities, max MOQ, in stock only, one row per supplier.
- **What comes out:** one row per product: name, URL, brand, price (IDR), original price and discount, every wholesale tier (from quantity, to quantity, unit price), lowest reachable price, MOQ, max order, unit, stock, rating, category path, image, and the supplier: name, store URL, city, membership (Business / Enterprise), store open, couriers, free shipping.
- **Typical cost:** $0.80 per 1,000 products, no start fee. A 20-product check costs $0.016.
- **When to use it:** comparing Indonesian wholesale prices and quantity discounts, finding suppliers of a product in a given city, monitoring a competitor's catalog, feeding Indonesian B2B price data to an AI agent.

It reads the same public search data the Ralali website shows to any visitor, over plain HTTP, **no browser and no login**, 50 products per request. Unofficial: not affiliated with or endorsed by Ralali.

> **Store page:** [Ralali Scraper - Indonesia B2B Wholesale Prices & MOQ](https://apify.com/rel8ble/ralali-scraper) on Apify. I built and maintain this actor; it is a paid tool that runs on your own Apify account (Apify's free plan includes monthly credit). This repo holds free, copy-paste examples for calling it from Python and Node.

## Sample output

Real rows from `sample-output.json` (a cloud run of the actor), trimmed to a few columns. The full rows are in [`sample-output.json`](sample-output.json).

| name | price | originalPrice | lowestTierPrice | hasWholesalePrice | supplierName |
|---|---|---|---|---|---|
| Kopi Bubuk Reguler Kopi Bara 1Kg | 59500 | 59500 | 59500 | false | Kopi Bara Official |
| Kopi Bubuk Premium Pack 70gr Kopi Bara | 540000 | 540000 | 450000 | true | Kopi Bara Official |
| Kopi Excelsa | 31000 | 31000 | 31000 | false | Kopi jalen |
| Kopi Biji Sangkuriang Blend 200gr Kopi B... | 64000 | 64000 | 64000 | false | Kopi Bara Official |
| Kopi Cup 2 in 1 Kopi Bara | 540000 | 540000 | 405000 | true | Kopi Bara Official |

## Run it

Get an API token at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations) and replace `<YOUR_APIFY_TOKEN>` (or set `APIFY_TOKEN`). Both scripts are in [`examples/`](examples/).

### Python

```bash
pip install "apify-client>=3"
python examples/run.py
```

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("rel8ble/ralali-scraper").call(run_input={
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
})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

### Node.js

```bash
npm install apify-client
node examples/run.mjs
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });
const run = await client.actor('rel8ble/ralali-scraper').call({
    "searchTerms": [
        "minyak goreng",
        "https://www.ralali.com/c/kopi-hl1174",
        "https://www.ralali.com/v/kopibaraofficial"
    ],
    "maxResultsPerSearch": 200,
    "wholesaleOnly": true,
    "locations": [
        "Surabaya",
        "Jakarta Barat"
    ],
    "maxPrice": 1000000
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

### One HTTP call (curl)

```bash
curl -X POST "https://api.apify.com/v2/acts/rel8ble~ralali-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"searchTerms":["minyak goreng","https://www.ralali.com/c/kopi-hl1174","https://www.ralali.com/v/kopibaraofficial"],"maxResultsPerSearch":200,"wholesaleOnly":true,"locations":["Surabaya","Jakarta Barat"],"maxPrice":1000000}'
```

All input fields are documented on the [Store page](https://apify.com/rel8ble/ralali-scraper) (Input tab). It also runs from the Apify console with no code, on a schedule, and from Make, Zapier, n8n or an AI agent via the [Apify MCP server](https://mcp.apify.com?tools=rel8ble/ralali-scraper).

## Pricing

**$0.80 per 1,000 products** (pay per result; you pay only for rows saved to the dataset). Apify platform usage and proxies are included.

## Use cases

- **Wholesale price research:** `wholesaleOnly: true` returns only products with quantity tiers, so you see how the unit price drops at 10, 50 or 300 units.
- **Find suppliers in a city:** `locations: ["Surabaya", "Bandung"]` plus `uniqueSuppliers: true` gives one row per supplier there.
- **Small-batch buying:** `maxMinimumOrder: 5` and `inStockOnly: true` keep products you can order in small quantities today.
- **Catalog export:** put a supplier store URL (`https://www.ralali.com/v/<store>`) in `searchTerms` to export everything that supplier lists.
- **Category snapshots:** a category URL (`https://www.ralali.com/c/kopi-hl1174`) returns every product in it, up to 50 per request.
- **Scheduled monitoring:** run the same search or supplier store daily or weekly on an Apify schedule and join on `productId` to track `price`, `lowestTierPrice` and stock over time.
- **AI agents:** "coffee wholesalers in Surabaya with price tiers" maps straight onto `searchTerms`, `locations` and `wholesaleOnly`.

## FAQ

### What language should keywords be in?

Ralali is Indonesian, so Indonesian keywords match best (`kopi` = coffee, `beras` = rice, `minyak goreng` = cooking oil, `sepatu safety` = safety shoes). English product names work too, since many listings use them.

### What are wholesale tiers?

Many sellers list a lower unit price for larger quantities ("harga grosir"). Each tier is returned as `{minQuantity, maxQuantity, price}`; `maxQuantity: null` means "and above". `lowestTierPrice` is the cheapest unit price reachable, and `hasWholesalePrice` tells you whether tiers exist. About 20-45% of products have tiers, depending on the search.

### Which prices are these?

Unit prices in Indonesian rupiah (IDR) as Ralali shows them to a visitor without an account, after any running discount (`originalPrice` and `discount` show the discount). Shipping is not included.

### How many products can I get?

50 products per request and up to 200 pages per search (10,000 products). Ralali stops returning results when a search is exhausted; the run summary says "all listings read" when that happens.

### Do I get e-mails or phone numbers?

No. Ralali does not show seller contact details publicly; buyers contact sellers through Ralali's chat or quotation form. You get the company / store name, store URL and city.

### Does it get blocked?

It uses Ralali's own public search endpoint with the anonymous visitor token the website gives every visitor, at a moderate rate through Apify's datacenter proxy, and retries any failed page on a new IP (never charged). No captchas are solved and no login is used.

## More scrapers

This is one of 150+ scrapers in the [rel8ble catalog](https://github.com/Rel8ble/rel8ble-scrapers-mcp) (leads, trade-fair exhibitors, company registers, B2B suppliers, e-commerce, jobs, real estate). All of them: [apify.com/rel8ble](https://apify.com/rel8ble).

## License

The example code in this repo is MIT licensed. The actor itself is a hosted Apify service, used under Apify's terms.
