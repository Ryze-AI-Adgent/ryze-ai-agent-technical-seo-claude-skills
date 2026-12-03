# Expected result: `internal-link-audit`

Every number below is printed by `expected.py` in this folder from the files in `input/` (synthetic data, invented shop). Re-run it after any change to the sample data or the rules: `python tests/internal-link-audit/expected.py`. A run of the skill matches when it finds every item below with the same numbers, invents nothing, and uses only links from `skills/internal-link-audit/references/links.md`.

## Script output

Internal links to redirects or errors: 36 links to 4 URLs from 22 source pages
| Destination | Status | Links | Source pages | Clicks 28d | Fix |
|---|---|---|---|---|---|
| `/sleeping-bags/down-0c/` | 301 | 14 | 14 | 35 | Change the links to /sleeping-bags/down-minus-5c/ |
| `/tents/tunnel-3p/` | 404 | 11 | 9 | 48 | Link to a live replacement, or remove the links |
| `/old-sale/` | 301 | 6 | 6 | Unreported | Change the links to /deals/ (chain: /old-sale/ > /sale/ > /deals/) |
| `/stoves/canister-mini/` | 500 | 5 | 5 | 85 | Fix the server error first; keep the links if the page comes back |

Source pages with the most bad links: /blog/how-to-choose-a-tent/ (3), /blog/winter-camping-checklist/ (3), /stoves/titanium-pot-set/ (3), /tents/tunnel-4p/ (3), / (2)

Orphans with clicks: /tents/ultralight-1p/ (120), /blog/gear-repair-guide/ (30); total 150 clicks
Deep pages (depth > 3) with clicks: /blog/winter-camping-checklist/ (depth 5, 1 unique inlinks, 340 clicks), /blog/stove-fuel-guide/ (depth 4, 2 unique inlinks, 75 clicks)
Under-linked (>= 100 clicks, < 3 unique inlinks): /sleeping-bags/synthetic-5c/ (depth 2, 2 unique inlinks, 150 clicks)
Strong pages to link from (depth <= 1): / (1850), /tents/ (920), /sleeping-bags/ (610), /backpacks/ (580), /jackets/ (540)
