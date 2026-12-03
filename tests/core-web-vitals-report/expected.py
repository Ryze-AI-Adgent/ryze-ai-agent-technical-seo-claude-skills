#!/usr/bin/env python3
"""Recomputes every number in expected.md from input/ with the rules of skills/core-web-vitals-report/SKILL.md."""
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import gsc_clicks, path, read, table, template  # noqa: E402

SKILL = "core-web-vitals-report"
# Google's thresholds (75th percentile of field data): good <= first, poor > second
TH = {"LCP": (2.5, 4.0, "s"), "INP": (200, 500, "ms"), "CLS": (0.1, 0.25, "")}


def status(metric, v):
    good, poor, _ = TH[metric]
    return "Good" if v <= good else ("Needs improvement" if v <= poor else "Poor")


gsc = gsc_clicks(SKILL)
groups = defaultdict(dict)  # template -> metric -> (value, example url, file)
for f in sorted(os.listdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "input"))):
    if not f.startswith("cwv-mobile-") or "chart" in f:
        continue
    rows = read(SKILL, f)
    col = [c for c in rows[0] if c.startswith("Group ")][0]
    metric = col.split()[1]
    for r in rows:
        p = path(r["URL"])
        groups[template(p)][metric] = (float(r[col]), p, f)

clicks_by_t = defaultdict(int)
for p, (c, _i) in gsc.items():
    clicks_by_t[template(p)] += c
RANK = {"Poor": 0, "Needs improvement": 1, "Good": 2}
out = []
for t, ms in groups.items():
    st = {m: status(m, v[0]) for m, v in ms.items()}
    worst = min(st.values(), key=lambda s: RANK[s])
    cells = "; ".join(f"{m} {ms[m][0]:g}{TH[m][2] and ' ' + TH[m][2]} ({st[m]})" for m in sorted(ms))
    ex = ", ".join(sorted({v[1] for v in ms.values()}))
    out.append((worst, t, ex, cells, clicks_by_t[t]))
out.sort(key=lambda x: (RANK[x[0]], -x[4]))
total = sum(c for c, _ in gsc.values())
chart = read(SKILL, "cwv-mobile-chart.csv")
print(f"Search Console clicks in the Pages export, 28 days: {total}")
print("Clicks by template (estimate by URL pattern): " + ", ".join(f"{t} {c}" for t, c in sorted(clicks_by_t.items(), key=lambda x: -x[1])))
print(f"Chart, mobile URLs: Poor {chart[0]['Poor']} -> {chart[-1]['Poor']}, Need improvement {chart[0]['Need improvement']} -> "
      f"{chart[-1]['Need improvement']}, Good {chart[0]['Good']} -> {chart[-1]['Good']} ({chart[0]['Date']} to {chart[-1]['Date']})")
poor_clicks = sum(x[4] for x in out if x[0] == "Poor")
print(f"Clicks on templates with a Poor group: {poor_clicks} ({100 * poor_clicks / total:.1f}% of reported clicks)")
print()
print(table([(i + 1, s, t, f"`{e}`", c, k) for i, (s, t, e, c, k) in enumerate(out)],
            ["#", "Status", "Template", "Example URL", "Group values (mobile, p75)", "Clicks 28d"]))
