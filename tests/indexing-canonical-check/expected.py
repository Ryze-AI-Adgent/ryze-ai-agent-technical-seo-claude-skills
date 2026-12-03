#!/usr/bin/env python3
"""Recomputes every number in expected.md from input/ with the rules of skills/indexing-canonical-check/SKILL.md."""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import gsc_clicks, is_utility, path, read, table  # noqa: E402

SKILL = "indexing-canonical-check"
ni = read(SKILL, "gsc-not-indexed.csv")
crawl = {path(r["Address"]): r for r in read(SKILL, "crawl-internal-html.csv")}
gsc = gsc_clicks(SKILL)
clk = lambda p: gsc.get(p, (0, 0))[0]
ORDER = {"Fix now": 0, "Clean up": 1, "Decide": 2, "Expected": 3}
rows = []
for r in ni:
    p, reason = path(r["URL"]), r["Reason"]
    c = crawl.get(p)
    seen = "not in crawl" if not c else (
        f"{c['Status Code']} {c['Indexability Status'] or c['Indexability']}".strip()
        + (f", canonical {path(c['Canonical Link Element 1'])}" if c["Canonical Link Element 1"] and path(c["Canonical Link Element 1"]) != p else "")
        + (f", {c['Inlinks']} internal links" if int(c["Inlinks"] or 0) else ""))
    rl = reason.lower()
    if "noindex" in rl:
        verdict = "Expected" if is_utility(p) else "Fix now"
    elif "robots" in rl:
        verdict = "Expected" if is_utility(p) or clk(p) == 0 else "Fix now"
    elif "alternate page" in rl:
        canon = path(c["Canonical Link Element 1"]) if c else ""
        verdict = "Expected" if canon == p.split("?")[0] else "Fix now"
    elif "duplicate" in rl:
        verdict = "Fix now"
    elif "redirect" in rl:
        verdict = "Clean up"
    elif "404" in rl or "5xx" in rl or "soft 404" in rl:
        verdict = "Fix now" if (clk(p) > 0 or (c and int(c["Inlinks"]) > 0)) else "Expected"
    elif "discovered" in rl:
        verdict = "Fix now" if not c else "Decide"
    elif "crawled" in rl:
        verdict = "Expected" if "/page/" in p else "Decide"
    else:
        verdict = "Decide"
    rows.append((verdict, reason, p, seen, clk(p)))
rows.sort(key=lambda x: (ORDER[x[0]], -x[4], -int(crawl.get(x[2], {}).get("Inlinks") or 0), x[2]))

# canonical checks on the crawl
canon_rows = []
for p, c in crawl.items():
    if c["Status Code"] != "200":
        continue
    can = path(c["Canonical Link Element 1"]) if c["Canonical Link Element 1"] else ""
    if can and can != p and can != p.split("?")[0]:
        canon_rows.append((p, f"canonical to a different page ({can})", clk(p)))
    if "?" in p and not can:
        canon_rows.append((p, "parameter URL with no canonical", clk(p)))
    if can and can in crawl and crawl[can]["Status Code"] != "200":
        canon_rows.append((p, f"canonical target returns {crawl[can]['Status Code']}", clk(p)))
    if "noindex" in (c["Meta Robots 1"] or "").lower() and can and can != p:
        canon_rows.append((p, "noindex and a canonical to another URL", clk(p)))
canon_rows.sort(key=lambda x: (-x[2], x[0]))

cnt = Counter(v for v, *_ in rows)
fix_clicks = sum(x[4] for x in rows if x[0] == "Fix now")
print(f"Not-indexed URLs in the file: {len(rows)}; reasons: {len({x[1] for x in rows})}")
print("Verdicts: " + ", ".join(f"{k} {cnt[k]}" for k in ORDER))
print(f"Clicks in 28 days on 'Fix now' URLs: {fix_clicks}")
indexed_params = [p for p in crawl if "?" in p and clk(p) > 0]
print("Parameter URLs with reported clicks: " + ", ".join(f"{p} ({clk(p)})" for p in indexed_params))
print()
print(table([(v, r, f"`{p}`", s, c if p in gsc else "Unreported") for v, r, p, s, c in rows], ["Verdict", "Search Console reason", "URL", "Crawl shows", "Clicks 28d"]))
print()
print(table([(f"`{p}`", i, c if p in gsc else "Unreported") for p, i, c in canon_rows], ["URL", "Canonical issue", "Clicks 28d"]))
