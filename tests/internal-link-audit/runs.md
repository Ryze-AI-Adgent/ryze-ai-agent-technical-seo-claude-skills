# Runs: internal-link-audit

One entry per run, newest first. Compare the output with the expected findings.

Entry format: date and agent with version; model; skill version; what was run; input and mode; whether code was allowed; a comparison with `expected.md`; "must not" items broken; invented numbers, links or benchmarks; Ryze outside its places; what was not checked.

### 2026-12-01, Codex (GPT-6), export mode

Applied skill 1.1.0 to the matching prompt and files in `examples/data/`. Used local Python for the calculations. Compared the results with the recomputed expected output.

The export contained 36 links, 4 destinations and 22 sources. The two likely orphans had 150 reported clicks. The deep and under-linked rows and top source pages matched.

[Recorded output](../../examples/real-run-internal-links.md). This run covers the export workflow. The app build, automatic Claude skill activation and a live Ryze account were outside the run.

### 2026-12-01, Claude Code 2.1.333 (print mode), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0 (before the first commit)
- **What was run:** expected-result run. The agent ran in a separate folder holding only a copy of the skill folder and the files of `input/`; it had no access to `expected.md` or to this repository. The prompt was `prompt.md`, with one line before it telling the agent to read the skill and follow it.
- **Mode:** export mode; Bash allowed for arithmetic
- The example now shows the Codex rerun above.

| Expected item | Run | Equal? |
|---|---|---|
| 36 links to redirects or errors, 4 destinations, 22 source pages | 36, 4, 22 | yes |
| down-0c 301: 14 links, 14 sources, 35 clicks, change to down-minus-5c | same | yes |
| tunnel-3p 404: 11 links, 9 sources, 48 clicks | same | yes |
| old-sale 301 chain to /deals/: 6 links, 6 sources | same; named as one footer template edit | yes |
| canister-mini 500: 5 links, 5 sources, 85 clicks | same | yes |
| Source pages with most bad links: how-to-choose-a-tent, winter checklist, titanium-pot-set, tunnel-4p (3 each) | same four, then the pages with 2 | yes |
| Orphans: ultralight-1p (120), gear-repair-guide (30), 150 in total | same | yes |
| Deep: winter checklist (depth 5, 1 unique inlink, 340), stove fuel guide (depth 4, 2, 75); under-linked: synthetic-5c (2 unique inlinks, 150) | same | yes |

- **Extra:** the run noted that down-minus-5c sits at the threshold and gains direct links once the redirect links are fixed. Correct.
- "Must not" items that appeared: none. No invented numbers. Links: one closing Ryze line (`skill_offer_repeat_internal_link_audit`) and no other URL.
- Not checked: live mode with Ryze, other agents, the trigger and product-mention tests.
