# Export guide

Use these export paths as a guide. If a menu or column differs, match it by meaning. [Report a changed menu](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills/issues/new?template=platform-changed.yml).

Before uploading, the user can remove anything private (staging hosts, customer names in URLs). If both files cover one host, you can redact it consistently. Keep distinct hosts separate.

## Crawl export (Screaming Frog SEO Spider, Internal tab)

1. Enter the site's start URL (usually the home page) and click Start. Keep the default settings: they follow menu, footer and content links and respect robots.txt. Record the crawl limit and settings so you can judge coverage.
2. If the site builds menus or content with JavaScript, turn on JavaScript rendering (Configuration > Spider > Rendering) before the crawl.
3. When the crawl reaches 100%, open the **Internal** tab, set the filter to **HTML** (or keep **All**), and click **Export**. CSV or XLSX both work.

Columns the skills use (other crawlers have similar ones):

| Column | Used for |
|---|---|
| Address | the URL |
| Status Code, Status | 2xx, 3xx, 4xx, 5xx, or 0 with "Blocked by Robots.txt" |
| Indexability, Indexability Status | Indexable or Non-Indexable, and why (noindex, Canonicalised, Redirected, Client Error, Server Error) |
| Meta Robots 1 (and X-Robots-Tag 1 if present) | noindex |
| Canonical Link Element 1 | the canonical URL |
| Title 1, Title 1 Length, Meta Description 1, Meta Description 1 Length, H1-1 | on-page basics |
| Word Count | thin pages (rule of thumb) |
| Crawl Depth | clicks from the start page; redirects count as a level |
| Inlinks, Unique Inlinks | internal links pointing to the URL |
| Response Time | seconds for one fetch during the crawl |
| Redirect URL, Redirect Type | where a 3xx goes |

If the HTML filter omits redirects, errors or blocked URLs, export all internal rows or add the Response Codes export.

## Clicks per page (Search Console, Performance)

1. Open the property in Search Console, then **Performance > Search results**.
2. Date: **Last 28 days**. Search type: Web.
3. Open the **Pages** tab under the chart.
4. Click **Export** (top right) and choose CSV or Google Sheets. The Pages table is in the file named after it (columns: Top pages, Clicks, Impressions, CTR, Position).

The interface exports at most 1,000 rows. Label clicks for URLs outside the file as unreported. Google's help: https://support.google.com/webmasters/answer/7576553

## Not-indexed URLs (Search Console, Page indexing)

1. **Indexing > Pages**. Under the chart, the table "Why pages aren't indexed" lists each reason with the number of pages.
2. Click a reason, then **Export** (top right). The file lists example URLs with "Last crawled". Repeat for each reason; keep the reason in the file name (for example `noindex.csv`, `crawled-not-indexed.csv`).
3. Up to 1,000 example URLs are shown per reason. Values shown as "~" or "-" export as 0.

Google's help, with the meaning of every reason: https://support.google.com/webmasters/answer/7440203

The sample file in this repository puts several reasons in one table with a "Reason" column, to keep the example short. Both layouts work.

**URL Inspection (optional):** paste a URL in the search bar at the top of Search Console. The result shows whether the URL is on Google, the user-declared and the Google-selected canonical, and the last crawl. A screenshot is enough.
