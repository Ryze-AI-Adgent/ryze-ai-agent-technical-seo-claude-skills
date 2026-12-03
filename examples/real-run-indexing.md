> Codex ran `indexing-canonical-check` 1.1.0 on the files in `examples/data/` on December 1, 2026. See the [run record](../tests/indexing-canonical-check/runs.md).

# Indexing and canonical check

The file contains 14 example URLs across 9 reasons. Fix 6 now, clean up 3, review 1 and leave 4 intentional exclusions or pagination pages. The six urgent examples received 803 reported clicks. Start with the noindex on /tents/dome-2p/.

| Verdict | URL | Search Console reason | Crawl evidence | Clicks | Fix or decision |
|---|---|---|---|---|---|
| Fix now | /tents/dome-2p/ | Excluded by noindex | HTTP 200, noindex, 12 inlinks | 410 | Remove noindex from the product |
| Fix now | /backpacks/trail-45l/ | Alternate page with proper canonical | HTTP 200, canonical to /backpacks/, 9 inlinks | 260 | Verify the product is distinct and point its canonical to itself |
| Fix now | /stoves/canister-mini/ | Server error | HTTP 500, 5 inlinks | 85 | Check logs and recrawl |
| Fix now | /tents/tunnel-3p/ | Not found | HTTP 404, 11 inlinks | 48 | Restore it or redirect to a close replacement and update links |
| Fix now | /jackets/rain-shell/?color=red | Duplicate without user-selected canonical | HTTP 200, no canonical, 1 inlink | Unreported | Compare the variants and pick a canonical strategy |
| Fix now | /tents/trekking-pole-2p/ | Discovered, currently not indexed | Missing from the crawl | Unreported | Check for a link and keep the wanted URL in the sitemap |
| Clean up | /sleeping-bags/down-0c/ | Page with redirect | HTTP 301, 14 inlinks | 35 | Update links and sitemap to /sleeping-bags/down-minus-5c/ |
| Clean up | /old-sale/ | Page with redirect | HTTP 301, 6 inlinks | Unreported | Point the redirect and internal links directly at /deals/ |
| Clean up | /sale/ | Page with redirect | HTTP 301, 1 inlink | Unreported | Check the source link and use /deals/ everywhere |
| Decide | /returns/ | Crawled, currently not indexed | HTTP 200, indexable, 38 inlinks | Unreported | Review content and decide whether it should appear in search |
| Expected | /account/login/ | Excluded by noindex | HTTP 200, noindex, 40 inlinks | Unreported | Keep the exclusion |
| Expected | /cart/ | Excluded by noindex | HTTP 200, noindex, 40 inlinks | Unreported | Keep the exclusion |
| Expected | /search?q=tent | Blocked by robots.txt | Robots block, 40 inlinks | Unreported | Keep the intended block. Check URL Inspection if it appears in search |
| Expected | /blog/page/3/ | Crawled, currently not indexed | HTTP 200, indexable, 1 inlink | Unreported | Leave the paginated URL and check that its posts are still reachable |

### Canonical findings

- /backpacks/trail-45l/ (260 clicks) declares /backpacks/ as its canonical.
- /jackets/rain-shell/?color=blue (12 clicks) and /jackets/rain-shell/?color=red (unreported) have no canonical. The blue variant received clicks during the period. Check URL Inspection for current status.
- The crawl shows no canonical target returning a non-200 status and no page combining noindex with a canonical to another URL.

Recrawl the changed pages. Use URL Inspection on the urgent examples and validate the applicable indexing issues. Keep only the final URLs in the sitemap. Google's current canonical choices and the full set of affected URLs were outside this check.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-technical-seo-claude-skills&utm_content=example_indexing_canonical_check), I could check Google's chosen canonical for /backpacks/trail-45l/ after the fix.
