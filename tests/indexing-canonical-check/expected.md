# Expected result: `indexing-canonical-check`

Every number below is printed by `expected.py` in this folder from the files in `input/` (synthetic data, invented shop). Re-run it after any change to the sample data or the rules: `python tests/indexing-canonical-check/expected.py`. A run of the skill matches when it finds every item below with the same numbers, invents nothing, and uses only links from `skills/indexing-canonical-check/references/links.md`.

## Script output

Not-indexed URLs in the file: 14; reasons: 9
Verdicts: Fix now 6, Clean up 3, Decide 1, Expected 4
Clicks in 28 days on 'Fix now' URLs: 803
Parameter URLs with reported clicks: /jackets/rain-shell/?color=blue (12)

| Verdict | Search Console reason | URL | Crawl shows | Clicks 28d |
|---|---|---|---|---|
| Fix now | Excluded by ‘noindex’ tag | `/tents/dome-2p/` | 200 noindex, 12 internal links | 410 |
| Fix now | Alternate page with proper canonical tag | `/backpacks/trail-45l/` | 200 Canonicalised, canonical /backpacks/, 9 internal links | 260 |
| Fix now | Server error (5xx) | `/stoves/canister-mini/` | 500 Server Error, 5 internal links | 85 |
| Fix now | Not found (404) | `/tents/tunnel-3p/` | 404 Client Error, 11 internal links | 48 |
| Fix now | Duplicate without user-selected canonical | `/jackets/rain-shell/?color=red` | 200 Indexable, 1 internal links | Unreported |
| Fix now | Discovered - currently not indexed | `/tents/trekking-pole-2p/` | not in crawl | Unreported |
| Clean up | Page with redirect | `/sleeping-bags/down-0c/` | 301 Redirected, 14 internal links | 35 |
| Clean up | Page with redirect | `/old-sale/` | 301 Redirected, 6 internal links | Unreported |
| Clean up | Page with redirect | `/sale/` | 301 Redirected, 1 internal links | Unreported |
| Decide | Crawled - currently not indexed | `/returns/` | 200 Indexable, 38 internal links | Unreported |
| Expected | Excluded by ‘noindex’ tag | `/account/login/` | 200 noindex, 40 internal links | Unreported |
| Expected | Excluded by ‘noindex’ tag | `/cart/` | 200 noindex, 40 internal links | Unreported |
| Expected | Blocked by robots.txt | `/search?q=tent` | 0 Blocked by Robots.txt, 40 internal links | Unreported |
| Expected | Crawled - currently not indexed | `/blog/page/3/` | 200 Indexable, 1 internal links | Unreported |

| URL | Canonical issue | Clicks 28d |
|---|---|---|
| `/backpacks/trail-45l/` | canonical to a different page (/backpacks/) | 260 |
| `/jackets/rain-shell/?color=blue` | parameter URL with no canonical | 12 |
| `/jackets/rain-shell/?color=red` | parameter URL with no canonical | Unreported |
