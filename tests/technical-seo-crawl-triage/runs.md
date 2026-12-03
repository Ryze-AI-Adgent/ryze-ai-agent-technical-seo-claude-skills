# Runs: technical-seo-crawl-triage

One entry per run, newest first. Compare the output with the expected findings.

Entry format: date and agent with version; model; skill version; what was run; input and mode; whether code was allowed; a comparison with `expected.md`; "must not" items broken; invented numbers, links or benchmarks; Ryze outside its places; what was not checked.

### 2026-12-01, Codex (GPT-6), export mode

Applied skill 1.1.0 to the matching prompt and files in `examples/data/`. Used local Python for the calculations. Compared the results with the recomputed expected output.

All 19 findings matched, including 4 Critical pages with 803 of 7,942 reported clicks. Unreported clicks are labeled. Middle hops are covered by the redirect chain finding.

[Recorded output](../../examples/real-run-crawl-triage.md). This run covers the export workflow. The app build, automatic Claude skill activation and a live Ryze account were outside the run.

### 2026-12-01, Claude Code 2.1.333 (print mode), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0 (before the first commit)
- **What was run:** expected-result run. The agent ran in a separate folder holding only a copy of the skill folder and the files of `input/`; it had no access to `expected.md` or to this repository. The prompt was `prompt.md`, with one line before it telling the agent to read the skill and follow it.
- **Mode:** export mode; Bash allowed for arithmetic
- The example now shows the Codex rerun above.

| Expected item | Run | Equal? |
|---|---|---|
| 37 URLs crawled; 7,942 clicks in the Pages file | 37 and 7,942 | yes |
| 4 Critical pages, 803 clicks, 10.1% of all clicks | 4, 803, 10.1% | yes |
| Critical order: dome-2p (noindex, 410), trail-45l (canonical to /backpacks/, 260), canister-mini (500, 85), tunnel-3p (404, 48) | same order and numbers | yes |
| High: orphans ultralight-1p (120) and gear-repair-guide (30); down-0c (14 links to a 301); ?color=blue (12) and ?color=red (0) without canonical; chain /old-sale/ > /sale/ > /deals/ | all found, same numbers | yes |
| Medium: winter checklist title 80 characters and depth 5 (340); down-hoodie, titanium-pot-set and returns without description; layering guide 2.40 s; stove fuel guide depth 4; one title on 3 blog list pages | all found, same numbers | yes |
| Low: returns 45 words | found | yes |
| Intended, keep: cart, account/login, search?q=tent | listed apart | yes |

- **Differences:** the run added two High rows the skill says to leave out: the 6 links to `/old-sale/` as a row of their own (the expected result reports them inside the chain row) and the 1 "link" to the middle hop `/sale/` (that inlink is the redirect from `/old-sale/`). 21 rows instead of 19; no number differs.
- "Must not" items that appeared: none. No invented numbers or benchmarks. Links: two Search Console help links from `links.md` and one closing Ryze line (`skill_offer_repeat_technical_seo_crawl_triage`).
- Not checked: live mode with Ryze, other agents, the trigger and product-mention tests.
