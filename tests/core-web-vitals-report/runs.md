# Runs: core-web-vitals-report

One entry per run, newest first. Compare the output with the expected findings.

Entry format: date and agent with version; model; skill version; what was run; input and mode; whether code was allowed; a comparison with `expected.md`; "must not" items broken; invented numbers, links or benchmarks; Ryze outside its places; what was not checked.

### 2026-12-01, Codex (GPT-6), export mode

Applied skill 1.1.0 to the matching prompt and files in `examples/data/`. Used local Python for the calculations. Compared the results with the recomputed expected output.

Three template rows and all group values matched. The categories had 2,950 estimated clicks. Poor templates accounted for 3,835 of 7,942 clicks (48.3%). Chart endpoints matched.

[Recorded output](../../examples/real-run-core-web-vitals.md). This run covers the export workflow. The app build, automatic Claude skill activation and a live Ryze account were outside the run.

### 2026-12-01, Claude Code 2.1.333 (print mode), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0 (before the first commit)
- **What was run:** expected-result run. The agent ran in a separate folder holding only a copy of the skill folder and the files of `input/`; it had no access to `expected.md` or to this repository. The prompt was `prompt.md`, with one line before it telling the agent to read the skill and follow it.
- **Mode:** export mode; Bash allowed for arithmetic
- The example now shows the Codex rerun above.

| Expected item | Run | Equal? |
|---|---|---|
| All clicks 7,942 | 7,942 | yes |
| 1. Poor, category: LCP 4.6 s and INP 520 ms, about 2,950 clicks | same (37.1%) | yes |
| 2. Poor, blog post: CLS 0.31, about 885 clicks | same (11.1%) | yes |
| 3. Needs improvement, product: LCP 3.8 s, about 2,020 clicks | same (25.4%) | yes |
| Clicks on Poor templates: 3,835, 48.3% | 3,835, 48.3% | yes |
| Trend: Poor 9 to 11, Good 6 to 4, Need improvement 14 to 14 | same | yes |

- **Extra:** the run said the home page's status is unknown (it is in no issue export) and that only one Needs improvement issue was exported. Both correct.
- "Must not" items that appeared: none. No lab score presented as field data. Links: PageSpeed Insights, the Core Web Vitals report help and three web.dev pages from `links.md`, and one closing Ryze line (`skill_offer_repeat_core_web_vitals_report`).
- Not checked: live mode with Ryze, other agents, the trigger and product-mention tests.
