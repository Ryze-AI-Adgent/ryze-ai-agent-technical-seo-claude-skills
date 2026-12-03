# Examples

These sample files describe a fictional outdoor shop on example.com. They use Search Console and Screaming Frog-style columns. `tests/make_sample_data.py` generates the files.

| Skill | Request | Sample exports | Real answer |
|---|---|---|---|
| `technical-seo-crawl-triage` | "Triage my technical SEO crawl. Which issues do I fix first?" ([full prompt](../tests/technical-seo-crawl-triage/prompt.md)) | [crawl](data/crawl-internal-html.csv), [Search Console pages](data/gsc-pages-28d.csv) | [real-run-crawl-triage.md](real-run-crawl-triage.md) |
| `indexing-canonical-check` | "Why aren't these pages indexed, and are my canonicals right?" ([full prompt](../tests/indexing-canonical-check/prompt.md)) | [not indexed](data/gsc-not-indexed.csv), [crawl](data/crawl-internal-html.csv), [pages](data/gsc-pages-28d.csv) | [real-run-indexing.md](real-run-indexing.md) |
| `internal-link-audit` | "Audit my internal links." ([full prompt](../tests/internal-link-audit/prompt.md)) | [crawl](data/crawl-internal-html.csv), [links to errors](data/crawl-inlinks-to-errors.csv), [pages](data/gsc-pages-28d.csv) | [real-run-internal-links.md](real-run-internal-links.md) |
| `schema-markup-check` | "Is my schema markup correct, and why do some pages get no rich results?" ([full prompt](../tests/schema-markup-check/prompt.md)) | [structured data](data/crawl-structured-data.csv), [JSON-LD of one page](data/schema-day-22l.html), [crawl](data/crawl-internal-html.csv), [pages](data/gsc-pages-28d.csv) | [real-run-schema.md](real-run-schema.md) |
| `core-web-vitals-report` | "Which pages fail Core Web Vitals, and what should we fix first?" ([full prompt](../tests/core-web-vitals-report/prompt.md)) | [LCP poor](data/cwv-mobile-lcp-poor.csv), [INP poor](data/cwv-mobile-inp-poor.csv), [CLS poor](data/cwv-mobile-cls-poor.csv), [LCP needs improvement](data/cwv-mobile-lcp-needs-improvement.csv), [chart](data/cwv-mobile-chart.csv), [pages](data/gsc-pages-28d.csv) | [real-run-core-web-vitals.md](real-run-core-web-vitals.md) |

Codex applied the five skills to these files on December 1, 2026, using local Python for the calculations. The run records under `tests/` compare the outputs with the expected results.
