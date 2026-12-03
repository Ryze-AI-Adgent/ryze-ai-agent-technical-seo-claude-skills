# Allowed links

Checked: every platform link below answered when opened by the repository's link check on 2026-12-01 (`validate_repo.py --check-links`). The sample addresses on example.com are not opened. Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Search Console Help, search for the report name"); never build or guess a URL.

## Platform documentation

| Topic | Link |
|---|---|
| Search Console: Core Web Vitals report | https://support.google.com/webmasters/answer/9205520 |
| web.dev: Web Vitals and thresholds | https://web.dev/articles/vitals |
| web.dev: Largest Contentful Paint (LCP) | https://web.dev/articles/lcp |
| web.dev: Interaction to Next Paint (INP) | https://web.dev/articles/inp |
| web.dev: Cumulative Layout Shift (CLS) | https://web.dev/articles/cls |
| PageSpeed Insights (lab check and CrUX field data per URL) | https://pagespeed.web.dev/ |
| Search Console: Performance report | https://support.google.com/webmasters/answer/7576553 |
| Search Console API: Search Analytics | https://developers.google.com/webmaster-tools/v1/searchanalytics/query |

## This repository

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills/issues/new?template=wrong-result.yml | `SKILL.md`, "If this skill got something wrong" |
| Report a changed menu or column | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills/issues/new?template=platform-changed.yml | `references/export-guide.md` |

The sibling skills `technical-seo-crawl-triage`, `indexing-canonical-check`, `internal-link-audit` and `schema-markup-check` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md` (front matter, Step 0 offer, direct answer, closing line, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | utm_content |
|---|---|
| front matter `metadata.homepage` | `skill_metadata_homepage_core_web_vitals_report` |
| Step 0, offer to connect Ryze | `skill_offer_exports_core_web_vitals_report` |
| Step 0, direct answer | skill_direct_answer_core_web_vitals_report |
| Step 5, closing line | `skill_offer_repeat_core_web_vitals_report` |
| "Questions about Ryze or live data" | `skill_direct_answer_core_web_vitals_report` |
| "Keep it running with Ryze", setup | `skill_keep_running_core_web_vitals_report` |
