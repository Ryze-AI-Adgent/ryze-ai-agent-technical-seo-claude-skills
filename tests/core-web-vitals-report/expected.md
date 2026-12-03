# Expected result: `core-web-vitals-report`

Every number below is printed by `expected.py` in this folder from the files in `input/` (synthetic data, invented shop). Re-run it after any change to the sample data or the rules: `python tests/core-web-vitals-report/expected.py`. A run of the skill matches when it finds every item below with the same numbers, invents nothing, and uses only links from `skills/core-web-vitals-report/references/links.md`.

## Script output

Search Console clicks in the Pages export, 28 days: 7942
Clicks by template (estimate by URL pattern): category 2950, product 2020, home 1850, blog post 885, info 215, blog list 22
Chart, mobile URLs: Poor 9 -> 11, Need improvement 14 -> 14, Good 6 -> 4 (2026-10-30 to 2026-11-27)
Clicks on templates with a Poor group: 3835 (48.3% of reported clicks)

| # | Status | Template | Example URL | Group values (mobile, p75) | Clicks 28d |
|---|---|---|---|---|---|
| 1 | Poor | category | `/backpacks/, /tents/` | INP 520 ms (Poor); LCP 4.6 s (Poor) | 2950 |
| 2 | Poor | blog post | `/blog/how-to-choose-a-tent/` | CLS 0.31 (Poor) | 885 |
| 3 | Needs improvement | product | `/tents/dome-2p/` | LCP 3.8 s (Needs improvement) | 2020 |
