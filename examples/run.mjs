// Run the Ralali Scraper on Apify from Node.js.
// npm install apify-client   then   APIFY_TOKEN=... node run.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN ?? '<YOUR_APIFY_TOKEN>' });

const input = {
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
};

const run = await client.actor('rel8ble/ralali-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} rows`);
writeFileSync('ralali-scraper.json', JSON.stringify(items, null, 2));
for (const row of items.slice(0, 5)) console.log(row.productId, row.name, row.productUrl);
