> Codex ran `internal-link-audit` 1.1.0 on the files in `examples/data/` on December 1, 2026. See the [run record](../tests/internal-link-audit/runs.md).

# Internal link audit

The export contains 36 hyperlinks from 22 pages to 4 redirect or error URLs. Update the 14 content links to the old sleeping bag URL and fix the server error on the canister stove. Two URLs missed by the crawl received 150 clicks. The winter camping checklist is the highest-clicked deep page.

| Destination | HTTP | Links | Source pages | Clicks | Fix |
|---|---|---|---|---|---|
| /sleeping-bags/down-0c/ | 301 | 14 | 14 | 35 | Point links at /sleeping-bags/down-minus-5c/ |
| /tents/tunnel-3p/ | 404 | 11 | 9 | 48 | Check whether /tents/tunnel-4p/ is a suitable replacement. Remove links with no relevant replacement |
| /old-sale/ | 301 | 6 | 6 | Unreported | Change the shared footer link to /deals/, the final URL after /sale/ |
| /stoves/canister-mini/ | 500 | 5 | 5 | 85 | Retest and fix the server error. Keep links if the page returns |

### Source pages to edit first

| Source | Bad links | Links in the export |
|---|---|---|
| /blog/how-to-choose-a-tent/ | 3 | One to down-0c, two to tunnel-3p |
| /blog/winter-camping-checklist/ | 3 | One each to down-0c, tunnel-3p and canister-mini |
| /stoves/titanium-pot-set/ | 3 | One each to down-0c, tunnel-3p and canister-mini |
| /tents/tunnel-4p/ | 3 | One each to down-0c, tunnel-3p and canister-mini |
| / | 2 | One to down-0c and the shared footer link to old-sale |

The other pages with two links are /backpacks/trail-45l/, /jackets/rain-shell/, /sleeping-bags/synthetic-5c/, /tents/ and /tents/dome-2p/. Twelve more source pages each have one.

### Pages that need links

| Page | Finding | Depth | Unique inlinks | Clicks | Suggested link and anchor |
|---|---|---|---|---|---|
| /tents/ultralight-1p/ | Likely orphan | Unknown | Unknown | 120 | /tents/, “Ultralight one-person tent” |
| /blog/gear-repair-guide/ | Likely orphan | Unknown | Unknown | 30 | /blog/, “Gear repair guide” |
| /blog/winter-camping-checklist/ | Deep | 5 | 1 | 340 | /blog/, “Winter camping checklist” |
| /blog/stove-fuel-guide/ | Deep | 4 | 2 | 75 | /stoves/, “Stove fuel guide” |
| /sleeping-bags/synthetic-5c/ | Under-linked | 2 | 2 | 150 | /sleeping-bags/, “Synthetic sleeping bag, -5 °C” |

The busiest eligible sources at depth 0 or 1 are / (1,850 clicks), /tents/ (920), /sleeping-bags/ (610), /backpacks/ (580) and /jackets/ (540). Choose the most relevant source and check the anchor against the target's content.

The inlinks file covers redirects and errors. Verify the likely orphans with a broader crawl or full inlinks export before editing. The supplied files do not establish Google index status.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-technical-seo-claude-skills&utm_content=example_internal_link_audit), I could inspect /tents/ultralight-1p/ and /blog/gear-repair-guide/ in Search Console and refresh their clicks after you add links.
