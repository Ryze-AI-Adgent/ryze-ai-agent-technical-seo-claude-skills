# Export guide

Use these export paths as a guide. If a menu or column differs, match it by meaning. [Report a changed menu](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills/issues/new?template=platform-changed.yml).

Before uploading, the user can remove anything private (staging hosts, customer names in URLs). If both files cover one host, you can redact it consistently. Keep distinct hosts separate.

## Core Web Vitals (Search Console)

1. **Experience > Core Web Vitals**, then **Open report** next to **Mobile** (repeat for Desktop if needed).
2. Under "Why URLs aren't considered good", click an issue (for example "LCP issue: longer than 4s (mobile)").
3. Click **Export**. The file holds the chart (dates and URL counts per status) and the table: one row per URL group, with the example **URL** and the group value (**Group LCP**, **Group INP** or **Group CLS**). Keep the issue name in the file name, for example `cwv-mobile-lcp-poor.csv`.
4. Repeat for every issue, Poor and Need improvement.

The table is limited to 200 rows. Google exports "~" and "-" as zero. Check the original report when a zero could mean no data. Google's help: https://support.google.com/webmasters/answer/9205520

## Clicks per page (Search Console, Performance)

1. Open the property in Search Console, then **Performance > Search results**.
2. Date: **Last 28 days**. Search type: Web.
3. Open the **Pages** tab under the chart.
4. Click **Export** (top right) and choose CSV or Google Sheets. The Pages table is in the file named after it (columns: Top pages, Clicks, Impressions, CTR, Position).

The interface exports at most 1,000 rows. Label clicks for URLs outside the file as unreported. Google's help: https://support.google.com/webmasters/answer/7576553
