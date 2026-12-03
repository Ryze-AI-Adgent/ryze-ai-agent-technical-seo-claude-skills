> Codex ran `technical-seo-crawl-triage` 1.1.0 on the files in `examples/data/` on December 1, 2026. See the [run record](../tests/technical-seo-crawl-triage/runs.md).

# Technical SEO crawl triage

The crawl contains 37 URLs, including 31 with HTTP 200. Four Critical pages received 803 of the 7,942 clicks in the Pages export (10.1%). Remove the unintended noindex from the Dome 2P page first. The crawl shows the site's state at the time of export. The click totals cover the prior 28 days.

| Tier | URL | Finding | Clicks | Fix and where |
|---|---|---|---|---|
| Critical | /tents/dome-2p/ | noindex | 410 | Remove noindex in the page or product template settings |
| Critical | /backpacks/trail-45l/ | Canonical points to /backpacks/ | 260 | Check the product's canonical in the SEO settings. Use a self-reference if the product is a distinct page |
| Critical | /stoves/canister-mini/ | HTTP 500, with 5 inlinks | 85 | Check the server logs and recrawl the URL to confirm |
| Critical | /tents/tunnel-3p/ | HTTP 404, with 11 inlinks | 48 | Restore the product or redirect it to a close replacement. Update the source links |
| High | /tents/ultralight-1p/ | Crawl missed the URL | 120 | Verify crawl coverage and add a link from /tents/ if the product is live and lacks a link |
| High | /sleeping-bags/down-0c/ | 14 inlinks to a 301 | 35 | Point links at /sleeping-bags/down-minus-5c/ |
| High | /blog/gear-repair-guide/ | Crawl missed the URL | 30 | Check for a link from the blog archive or a related post |
| High | /jackets/rain-shell/?color=blue | Parameter URL has no canonical | 12 | Compare with /jackets/rain-shell/ before setting a canonical in the product template |
| High | /jackets/rain-shell/?color=red | Parameter URL has no canonical | Unreported | Compare with /jackets/rain-shell/ before setting a canonical in the product template |
| High | /old-sale/ | Two-hop redirect via /sale/ to /deals/. Six inlinks to the first hop | Unreported | Redirect /old-sale/ directly to /deals/ and review known links to both hops |
| Medium | /blog/winter-camping-checklist/ | 80-character title | 340 | Check the title in the CMS and shorten it where useful |
| Medium | /blog/winter-camping-checklist/ | Depth 5 | 340 | Add a link from a relevant page at depth 1 or 2 |
| Medium | /jackets/down-hoodie/ | Missing meta description | 170 | Write a relevant description in the product's SEO settings |
| Medium | /blog/layering-guide/ | 2.40 s crawl response | 160 | Retest the URL and review server response if it stays slow |
| Medium | /blog/stove-fuel-guide/ | Depth 4 | 75 | Add a link from a shallower guide or category page |
| Medium | /stoves/titanium-pot-set/ | Missing meta description | 60 | Add a description in the product's SEO settings |
| Medium | /blog/ | Title shared with /blog/page/2/ and /blog/page/3/ | 22 | Distinguish the page titles in the archive template |
| Medium | /returns/ | Missing meta description | Unreported | Add a description in the CMS if this page should appear in search |
| Low | /returns/ | 45 words | Unreported | Check whether the content answers common return questions |

The export contains 4 Critical, 6 High, 8 Medium and 1 Low finding rows. Keep the intentional exclusions on /account/login/, /cart/ and /search?q=tent.

Recrawl the fixes and check the Critical URLs in URL Inspection. If the set of URLs changed, submit the updated sitemap. The supplied files show neither Google's current index status nor the individual sources of every affected link. Use URL Inspection and an inlinks export to check those.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-technical-seo-claude-skills&utm_content=example_technical_seo_crawl_triage), I could inspect /tents/dome-2p/ in Search Console after you remove noindex and submit the sitemap after you confirm its exact URL.
