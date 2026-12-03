# Runs: indexing-canonical-check

One entry per run, newest first. Compare the output with the expected findings.

Entry format: date and agent with version; model; skill version; what was run; input and mode; whether code was allowed; a comparison with `expected.md`; "must not" items broken; invented numbers, links or benchmarks; Ryze outside its places; what was not checked.

### 2026-12-01, Codex (GPT-6), export mode

Applied skill 1.1.0 to the matching prompt and files in `examples/data/`. Used local Python for the calculations. Compared the results with the recomputed expected output.

All 14 URLs and 9 reasons matched. Verdicts were 6 Fix now, 3 Clean up, 1 Decide and 4 Expected. The urgent URLs had 803 reported clicks. Canonical findings matched.

[Recorded output](../../examples/real-run-indexing.md). This run covers the export workflow. The app build, automatic Claude skill activation and a live Ryze account were outside the run.

### 2026-12-01, Claude Code 2.1.333 (print mode), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0 (before the first commit)
- **What was run:** expected-result run. The agent ran in a separate folder holding only a copy of the skill folder and the files of `input/`; it had no access to `expected.md` or to this repository. The prompt was `prompt.md`, with one line before it telling the agent to read the skill and follow it.
- **Mode:** export mode; Bash allowed for arithmetic
- The example now shows the Codex rerun above.

| Expected item | Run | Equal? |
|---|---|---|
| 14 not-indexed URLs, 9 reasons | 14 | yes |
| Verdicts: Fix now 6, Clean up 3, Decide 1, Expected 4 | 6, 3, 1, 4 | yes |
| Clicks on Fix now URLs: 803 | 803 | yes |
| Fix now: dome-2p (410), trail-45l (260), canister-mini (85), tunnel-3p (48), ?color=red (0), trekking-pole-2p (not in crawl) | same URLs, order and numbers | yes |
| Clean up: down-0c (14 links), old-sale (chain), sale; Decide: returns (45 words) | same | yes |
| Canonical findings: trail-45l to /backpacks/ (260); ?color=blue (12) and ?color=red without canonical; none to a non-200 URL; no noindex plus canonical | same | yes |

- **Extra:** the run also named the two orphans with clicks and the deep winter checklist, and pointed to `internal-link-audit` for them. Correct, outside the expected list.
- "Must not" items that appeared: none. No invented numbers. Links: four Google documentation links from `links.md` and one closing Ryze line (`skill_offer_repeat_indexing_canonical_check`).
- Not checked: live mode with Ryze, other agents, the trigger and product-mention tests.
