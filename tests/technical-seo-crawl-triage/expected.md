# Expected result: `technical-seo-crawl-triage`

Every number below is printed by `expected.py` in this folder from the files in `input/` (synthetic data, invented shop). Re-run it after any change to the sample data or the rules: `python tests/technical-seo-crawl-triage/expected.py`. A run of the skill matches when it finds every item below with the same numbers, invents nothing, and uses only links from `skills/technical-seo-crawl-triage/references/links.md`.

## Script output

Crawled URLs: 37; HTML 200: 31
Search Console clicks, 28 days, exported page rows: 7942
Critical pages: 4 with 803 clicks (10.1% of reported clicks)
Issues by tier: Critical 4, High 6, Medium 8, Low 1
Intended, keep: /account/login/, /cart/, /search?q=tent

| # | Tier | URL | Issue | Clicks 28d | Fix |
|---|---|---|---|---|---|
| 1 | Critical | `/tents/dome-2p/` | noindex on a page with 410 clicks | 410 | Remove noindex from the template or page settings |
| 2 | Critical | `/backpacks/trail-45l/` | Canonical points to another page (/backpacks/) | 260 | Make the canonical self-referencing |
| 3 | Critical | `/stoves/canister-mini/` | Returns 500, still has 5 internal links | 85 | Fix the server error, then re-crawl this URL |
| 4 | Critical | `/tents/tunnel-3p/` | Returns 404, still has 11 internal links | 48 | Restore the page or 301 it to the closest replacement |
| 5 | High | `/tents/ultralight-1p/` | Gets 120 clicks but the crawl never reached it (orphan) | 120 | Link it from its category or a related page |
| 6 | High | `/sleeping-bags/down-0c/` | 14 internal links point to a 301 (to /sleeping-bags/down-minus-5c/) | 35 | Update the links to /sleeping-bags/down-minus-5c/ |
| 7 | High | `/blog/gear-repair-guide/` | Gets 30 clicks but the crawl never reached it (orphan) | 30 | Link it from its category or a related page |
| 8 | High | `/jackets/rain-shell/?color=blue` | Indexable parameter copy of /jackets/rain-shell/ with no canonical | 12 | Add a canonical to /jackets/rain-shell/ |
| 9 | High | `/jackets/rain-shell/?color=red` | Indexable parameter copy of /jackets/rain-shell/ with no canonical | Unreported | Add a canonical to /jackets/rain-shell/ |
| 10 | High | `/old-sale/` | Redirect chain of 2 hops (/old-sale/ > /sale/ > /deals/), 6 internal links | Unreported | 301 /old-sale/ straight to /deals/ and update the links |
| 11 | Medium | `/blog/winter-camping-checklist/` | Title is 80 characters | 340 | Shorten to about 60 characters, keep the main words first |
| 12 | Medium | `/blog/winter-camping-checklist/` | Crawl depth 5, 340 clicks | 340 | Link it from a page at depth 1 or 2 |
| 13 | Medium | `/jackets/down-hoodie/` | No meta description | 170 | Write one (about 120 to 155 characters) |
| 14 | Medium | `/blog/layering-guide/` | Response time 2.40 s | 160 | Check the server or page weight; re-test |
| 15 | Medium | `/blog/stove-fuel-guide/` | Crawl depth 4, 75 clicks | 75 | Link it from a page at depth 1 or 2 |
| 16 | Medium | `/stoves/titanium-pot-set/` | No meta description | 60 | Write one (about 120 to 155 characters) |
| 17 | Medium | `/blog/` | Same title on 3 pages: /blog/, /blog/page/2/, /blog/page/3/ | 22 | Give each page its own title (page 2, page 3 ...) |
| 18 | Medium | `/returns/` | No meta description | Unreported | Write one (about 120 to 155 characters) |
| 19 | Low | `/returns/` | Only 45 words | Unreported | Add content or decide to noindex |
