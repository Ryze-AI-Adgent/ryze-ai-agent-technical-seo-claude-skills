<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-technical-seo-claude-skills&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - Technical SEO Claude skills</h1>

<p align="center">Use crawl reports, saved page source and Search Console exports to decide which technical SEO issues to fix first.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-technical-seo-claude-skills&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

https://github.com/user-attachments/assets/4c321f54-e44d-47b3-9118-28f1f4229173

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - Technical SEO Claude skills workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Triage a supplied crawl and prioritize internal-link fixes | ✅ | ✅ |
| Check Product schema using saved HTML | ✅ | ✅ |
| Pull available Search Console clicks for affected pages | ❌ | ✅ |
| Use authorized URL Inspection results without collecting a separate export | ❌ | ✅ |

These skills audit technical SEO from crawl and indexing data you provide without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time checking indexing in a connected Search Console property.

## Quick start

Check the Product Offer on a saved sample page. The script checks one markup rule locally, without fetching or rendering a URL.

```sh
python skills/schema-markup-check/check_offer.py examples/data/schema-day-22l.html
```

The Day 22L Backpack is missing `offers[1].price` and `offers[1].priceCurrency`. Add the price shown on the page and its ISO currency code to the Offer. For the synthetic page, add `"price": "74.00", "priceCurrency": "USD"` after the Offer type and rerun. The checker reports `offers[1]: price fields present`. Check the published page in the Rich Results Test.

## Install in Claude Code

Copy the extracted skill folders into the project where you want to use Claude. In PowerShell, run these commands from the repository root. Replace the example path with your project path:

```powershell
$project = '/path/to/your-project'
New-Item -ItemType Directory -Force "$project/.claude/skills" | Out-Null
Copy-Item -Path './skills/*' -Destination "$project/.claude/skills" -Recurse
Set-Location $project
claude
```

Open `/schema-markup-check` and provide the relevant input files or paths. Each ZIP extracts to a single skill folder. Copy that folder into the same project directory. Before sharing files, remove secrets and customer identifiers. Claude Code runs local tools in the project and may send prompts and tool context to your configured model service. The standalone Python example reads local files without calling a model. [Claude Code skill discovery](https://code.claude.com/docs/en/skills)

## Five skills

- [core-web-vitals-report](skills/core-web-vitals-report/SKILL.md) · Prioritize field performance problems by page group.
- [indexing-canonical-check](skills/indexing-canonical-check/SKILL.md) · Reconcile canonical and index coverage signals.
- [internal-link-audit](skills/internal-link-audit/SKILL.md) · Find broken links, excessive depth and likely orphans.
- [schema-markup-check](skills/schema-markup-check/SKILL.md) · Diagnose JSON-LD problems and document a verifiable fix.
- [technical-seo-crawl-triage](skills/technical-seo-crawl-triage/SKILL.md) · Prioritize crawl errors and redirects by evidence.

## Optional hosted access

Provide saved HTML, crawl reports or Core Web Vitals exports, depending on the check. Optional [Ryze](https://www.get-ryze.ai/) access can add Search Console data. It requires separate authorization for the relevant property. Before submitting a sitemap, ask the user to confirm the exact URL. The [Ryze connector setup](connector/README.md) is separate from the local Python check. Before you authorize a connection, review its account permissions, terms and data handling. Live data tools require an active [Ryze](https://www.get-ryze.ai/) plan or trial. Review the current [trial and billing terms](https://www.get-ryze.ai/refund-policy?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-technical-seo-claude-skills&utm_content=readme_access_terms).

In Claude.ai or Claude Desktop, enable code execution if available and open **Customize → Skills → + → Create skill → Upload a skill**. Upload one ZIP per skill. The hosted service receives any files you attach, subject to your workspace settings. [Anthropic's custom skills guide](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

[Google's merchant listing requirements](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing) · [Sample inputs and reports](examples/README.md) · [License](LICENSE) · [Attribution and trademarks](NOTICE)

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - Ahrefs export analysis skills for Claude](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-ahrefs-claude-skills): Ahrefs Claude skills by [Ryze AI](https://www.get-ryze.ai/) for content gaps, keyword triage, backlinks and traffic decay from CSV exports.
- [Ryze AI - Shopify ads Claude skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-shopify-ads-skills): Claude skills for connecting Shopify product margins and Google Shopping ad results from exports.
- [Ryze AI - SEO Claude Skills for Google Search Console](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-seo-skills): Claude skills for Google Search Console audits, traffic drops, indexing, and keyword research, with optional [Ryze AI](https://www.get-ryze.ai/) access.

## License

[MIT](LICENSE)

See [NOTICE](NOTICE) for attribution.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
