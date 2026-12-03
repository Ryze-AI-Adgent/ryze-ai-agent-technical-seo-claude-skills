# Runs: schema-markup-check

One entry per run, newest first. Compare the output with the expected findings.

Entry format: date and agent with version; model; skill version; what was run; input and mode; whether code was allowed; a comparison with `expected.md`; "must not" items broken; invented numbers, links or benchmarks; Ryze outside its places; what was not checked.

### 2026-12-01, Codex (GPT-6), export mode

Applied skill 1.1.0 to the matching prompt and files in `examples/data/`. Used local Python for the calculations. Compared the results with the recomputed expected output.

Coverage matched at 1/1 home, 5/5 shop categories, 6/7 product pages and 4/4 blog posts. Both missing Offer fields, markup findings and indexing-review URLs matched.

[Recorded output](../../examples/real-run-schema.md). This run covers the export workflow. The app build, automatic Claude skill activation and a live Ryze account were outside the run.

### 2026-12-01, Claude Code 2.1.333 (print mode), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0 (before the first commit)
- **What was run:** expected-result run. The agent ran in a separate folder holding only a copy of the skill folder and the files of `input/`; it had no access to `expected.md` or to this repository. The prompt was `prompt.md`, with one line before it telling the agent to read the skill and follow it.
- **Mode:** export mode; Bash allowed for arithmetic
- The example now shows the Codex rerun above.

| Expected item | Run | Equal? |
|---|---|---|
| Error: day-22l, 2 errors, 110 clicks; the Offer misses two required properties | same; corrected JSON-LD with the values from the prompt | yes |
| Missing: down-hoodie, product page without Product, 170 clicks | same | yes |
| Warning: tunnel-4p, 1 warning, 140 clicks, open in the Rich Results Test | same | yes |
| No rich result: HowTo on the winter checklist (340), FAQPage on how-to-choose-a-tent (280) | same, not called errors | yes |
| Coverage: home 1/1, product 6/7, blog post 4/4, category 5/5 | home 1/1, product 6/7, blog post 4/4; category "5/9, or 5/5 for the five shop categories" | partly |
| Not the indexed version: dome-2p (noindex), trail-45l (canonical to /backpacks/), ?color=blue and ?color=red | same | yes |

- **Difference:** the run counted `/deals/`, `/blog/`, `/blog/page/2/` and `/blog/page/3/` as listing pages and added three low-priority "Missing BreadcrumbList" rows for them. The skill's template table says "Category or listing", so this reading is allowed; the expected result counts only the shop categories. A later version may say which listings need a breadcrumb.
- "Must not" items that appeared: none. The down-hoodie block keeps `ASK_` placeholders instead of invented values, as the skill asks. Links: five Google links from `links.md` and one closing Ryze line (`skill_offer_repeat_schema_markup_check`).
- Not checked: live mode with Ryze, other agents, the trigger and product-mention tests.
