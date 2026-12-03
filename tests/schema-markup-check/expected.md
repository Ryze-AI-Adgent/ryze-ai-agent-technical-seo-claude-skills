# Expected result: `schema-markup-check`

Every number below is printed by `expected.py` in this folder from the files in `input/` (synthetic data, invented shop). Re-run it after any change to the sample data or the rules: `python tests/schema-markup-check/expected.py`. A run of the skill matches when it finds every item below with the same numbers, invents nothing, and uses only links from `skills/schema-markup-check/references/links.md`.

## Script output

Template coverage (pages with the expected type / pages): blog post 4/4, category 5/5, home 1/1, product 6/7
day-22l Offer is missing: `price`, `priceCurrency` (both required for merchant listings)

| Kind | URL | Finding | Clicks 28d |
|---|---|---|---|
| Error | `/backpacks/day-22l/` | 2 validation errors (BreadcrumbList, Product) | 110 |
| Missing | `/jackets/down-hoodie/` | product page without Product | 170 |
| Warning | `/tents/tunnel-4p/` | 1 warning(s): open the page in the Rich Results Test | 140 |
| No rich result | `/blog/winter-camping-checklist/` | HowTo: HowTo rich results are no longer shown (since September 2023) | 340 |
| No rich result | `/blog/how-to-choose-a-tent/` | FAQPage: FAQ rich results are no longer shown (since May 2026) | 280 |

Markup on URLs set aside for indexing review: /tents/dome-2p/ (page has noindex), /backpacks/trail-45l/ (canonical points to /backpacks/), /jackets/rain-shell/?color=blue (parameter copy without a canonical), /jackets/rain-shell/?color=red (parameter copy without a canonical)
