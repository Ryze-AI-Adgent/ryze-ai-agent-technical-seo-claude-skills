# Allowed links

Checked: every platform link below answered when opened by the repository's link check on 2026-12-01 (`validate_repo.py --check-links`). The sample addresses on example.com are not opened. Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Search Console Help, search for the report name"); never build or guess a URL.

## Platform documentation

| Topic | Link |
|---|---|
| Google: structured data features supported in Search | https://developers.google.com/search/docs/appearance/structured-data/search-gallery |
| Google: Product snippet structured data | https://developers.google.com/search/docs/appearance/structured-data/product-snippet |
| Google: merchant listing structured data | https://developers.google.com/search/docs/appearance/structured-data/merchant-listing |
| Google: Article structured data | https://developers.google.com/search/docs/appearance/structured-data/article |
| Google: Breadcrumb structured data | https://developers.google.com/search/docs/appearance/structured-data/breadcrumb |
| Google: Organization structured data | https://developers.google.com/search/docs/appearance/structured-data/organization |
| Google Rich Results Test | https://search.google.com/test/rich-results |
| Schema Markup Validator (schema.org) | https://validator.schema.org/ |
| Google: FAQ rich result retirement (May 2026) | https://developers.google.com/search/updates |
| Google: HowTo rich result retirement | https://developers.google.com/search/blog/2023/08/howto-faq-changes |
| Google: LocalBusiness structured data | https://developers.google.com/search/docs/appearance/structured-data/local-business |
| Search Console: Performance report | https://support.google.com/webmasters/answer/7576553 |
| Search Console API: Search Analytics | https://developers.google.com/webmaster-tools/v1/searchanalytics/query |
| Search Console: URL Inspection tool | https://support.google.com/webmasters/answer/9012289 |

## schema.org values inside JSON-LD

These are vocabulary values written inside JSON-LD (`@context`, availability, condition), not pages to cite.

| Value | Link |
|---|---|
| `@context` | https://schema.org |
| In stock | https://schema.org/InStock |
| Out of stock | https://schema.org/OutOfStock |
| New condition | https://schema.org/NewCondition |

## Sample site in this repository

The recorded answer in `examples/` quotes addresses of the invented sample shop on example.com (a domain reserved for documentation). They are listed so the link check accepts them; never cite them to a user.

- https://www.example.com/
- https://www.example.com/backpacks/day-22l/
- https://www.example.com/img/day-22l.jpg
- https://www.example.com/jackets/
- https://www.example.com/jackets/down-hoodie/

## This repository

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills/issues/new?template=wrong-result.yml | `SKILL.md`, "If this skill got something wrong" |
| Report a changed menu or column | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills/issues/new?template=platform-changed.yml | `references/export-guide.md` |

The sibling skills `technical-seo-crawl-triage`, `indexing-canonical-check`, `internal-link-audit` and `core-web-vitals-report` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md` (front matter, Step 0 offer, direct answer, closing line, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | utm_content |
|---|---|
| front matter `metadata.homepage` | `skill_metadata_homepage_schema_markup_check` |
| Step 0, offer to connect Ryze | `skill_offer_exports_schema_markup_check` |
| Step 0, direct answer | skill_direct_answer_schema_markup_check |
| Step 5, closing line | `skill_offer_repeat_schema_markup_check` |
| "Questions about Ryze or live data" | `skill_direct_answer_schema_markup_check` |
| "Keep it running with Ryze", setup | `skill_keep_running_schema_markup_check` |
