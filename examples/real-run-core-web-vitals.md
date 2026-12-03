> Codex ran `core-web-vitals-report` 1.1.0 on the files in `examples/data/` on December 1, 2026. See the [run record](../tests/core-web-vitals-report/runs.md).

# Mobile Core Web Vitals report

Start with shop categories. Their example groups have Poor LCP and INP, and the template accounts for about 2,950 clicks. Poor category and blog post templates account for an estimated 3,835 of 7,942 clicks (48.3%). That estimate includes all clicks matching each template. It does not measure visits affected by slow pages.

| Status | Template | Example URLs and group values (75th percentile) | Estimated clicks | What to test first |
|---|---|---|---|---|
| Poor | Category | /tents/, LCP 4.6 s. /backpacks/, INP 520 ms | 2,950 | Check the largest visible element, then trace slow filter or menu interactions |
| Poor | Blog post | /blog/how-to-choose-a-tent/, CLS 0.31 | 885 | Check whether images, embeds or banners move content after load |
| Needs improvement | Product | /tents/dome-2p/, LCP 3.8 s | 2,020 | Check how early the largest visible element loads |

The mobile chart runs from October 30 to November 27, 2026. Poor rose from 9 to 11 URLs. Needs improvement held at 14 and Good fell from 6 to 4. Ask what changed in that period before linking the shift to a release. The other templates account for 1,850 clicks on the home page, 215 on info pages and 22 on blog listings.

Use [PageSpeed Insights](https://pagespeed.web.dev/) or Chrome DevTools on the example URLs to test causes. After releasing a fix, use **Start Tracking** in the [Core Web Vitals report](https://support.google.com/webmasters/answer/9205520). Google monitors field data over 28 days.

The issue files cover mobile. The Pages export has no device split, so the click shares use all reported clicks. Desktop, unlisted group members and groups without enough field data were outside the check.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-technical-seo-claude-skills&utm_content=example_core_web_vitals_report), I could refresh Search Console clicks for the category and blog post templates when your next Core Web Vitals export is ready.
