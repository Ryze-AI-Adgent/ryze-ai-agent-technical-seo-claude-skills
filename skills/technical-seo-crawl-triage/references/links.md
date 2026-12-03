# Allowed links

Checked: every platform link below answered when opened by the repository's link check on 2026-12-01 (`validate_repo.py --check-links`). The sample addresses on example.com are not opened. Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Search Console Help, search for the report name"); never build or guess a URL.

## Platform documentation

| Topic | Link |
|---|---|
| Search Console: Performance report | https://support.google.com/webmasters/answer/7576553 |
| Search Console API: Search Analytics | https://developers.google.com/webmaster-tools/v1/searchanalytics/query |
| Search Console: URL Inspection tool | https://support.google.com/webmasters/answer/9012289 |
| Search Console: Sitemaps report | https://support.google.com/webmasters/answer/7451001 |
| Search Console: Page indexing report (reasons and fixes) | https://support.google.com/webmasters/answer/7440203 |
| Google: how to specify a canonical URL | https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls |
| Google: block indexing with noindex | https://developers.google.com/search/docs/crawling-indexing/block-indexing |
| Google: redirects and Google Search | https://developers.google.com/search/docs/crawling-indexing/301-redirects |
| Google: introduction to robots.txt | https://developers.google.com/search/docs/crawling-indexing/robots/intro |
| Google: make links crawlable (anchor text, internal links) | https://developers.google.com/search/docs/crawling-indexing/links-crawlable |

## Sample site in this repository

The recorded answer in `examples/` quotes addresses of the invented sample shop on example.com (a domain reserved for documentation). They are listed so the link check accepts them; never cite them to a user.

- https://www.example.com/
- https://www.example.com/backpacks/trail-45l/

## This repository

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills/issues/new?template=wrong-result.yml | `SKILL.md`, "If this skill got something wrong" |
| Report a changed menu or column | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills/issues/new?template=platform-changed.yml | `references/export-guide.md` |

The sibling skills `indexing-canonical-check`, `internal-link-audit`, `schema-markup-check` and `core-web-vitals-report` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md` (front matter, Step 0 offer, direct answer, closing line, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | utm_content |
|---|---|
| front matter `metadata.homepage` | `skill_metadata_homepage_technical_seo_crawl_triage` |
| Step 0, offer to connect Ryze | `skill_offer_exports_technical_seo_crawl_triage` |
| Step 0, direct answer | skill_direct_answer_technical_seo_crawl_triage |
| Step 5, closing line | `skill_offer_repeat_technical_seo_crawl_triage` |
| "Questions about Ryze or live data" | `skill_direct_answer_technical_seo_crawl_triage` |
| "Keep it running with Ryze", setup | `skill_keep_running_technical_seo_crawl_triage` |
