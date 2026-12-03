#!/usr/bin/env python3
"""Recomputes every number in expected.md from input/ with the rules of skills/schema-markup-check/SKILL.md."""
import json
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import TESTS, gsc_clicks, path, read, table, template  # noqa: E402

SKILL = "schema-markup-check"
rows = read(SKILL, "crawl-structured-data.csv")
gsc = gsc_clicks(SKILL)
clk = lambda p: gsc.get(p, (0, 0))[0]
EXPECT = {"home": {"Organization"}, "product": {"Product"}, "blog post": {"Article", "BlogPosting", "NewsArticle"},
          "category": {"BreadcrumbList"}}
LIMITED = {"FAQPage": "FAQ rich results are no longer shown (since May 2026)",
           "HowTo": "HowTo rich results are no longer shown (since September 2023)"}
crawl = {path(r["Address"]): r for r in read(SKILL, "crawl-internal-html.csv")}
NON_CANONICAL = {}
for p, c in crawl.items():
    can = path(c["Canonical Link Element 1"]) if c["Canonical Link Element 1"] else ""
    if c["Status Code"] != "200":
        continue
    if "noindex" in (c["Meta Robots 1"] or "").lower():
        NON_CANONICAL[p] = "page has noindex"
    elif can and can != p:
        NON_CANONICAL[p] = f"canonical points to {can}"
    elif "?" in p:
        NON_CANONICAL[p] = "parameter copy without a canonical"

findings = []
coverage = defaultdict(lambda: [0, 0])
for r in rows:
    p = path(r["Address"])
    t = template(p)
    types = {r[k] for k in ("Type-1", "Type-2", "Type-3") if r.get(k)}
    if p in NON_CANONICAL:
        continue  # not the indexed version: listed apart, no findings counted
    if t in EXPECT:
        coverage[t][0] += 1
        if types & EXPECT[t]:
            coverage[t][1] += 1
        else:
            findings.append(("Missing", p, f"{t} page without {' or '.join(sorted(EXPECT[t]))}", clk(p)))
    if int(r["Errors"]) > 0:
        findings.append(("Error", p, f"{r['Errors']} validation errors ({', '.join(sorted(types))})", clk(p)))
    if int(r["Warnings"]) > 0:
        findings.append(("Warning", p, f"{r['Warnings']} warning(s): open the page in the Rich Results Test", clk(p)))
    for ty in sorted(types & set(LIMITED)):
        findings.append(("No rich result", p, f"{ty}: {LIMITED[ty]}", clk(p)))
ORDER = {"Error": 0, "Missing": 1, "Warning": 2, "No rich result": 3}
findings.sort(key=lambda x: (ORDER[x[0]], -x[3], x[1]))

# Required properties on the pasted JSON-LD (Product with an Offer, merchant listing)
html = open(os.path.join(TESTS, SKILL, "input", "schema-day-22l.html"), encoding="utf-8").read()
data = json.loads(re.search(r"<script[^>]*ld\+json[^>]*>(.*?)</script>", html, re.S).group(1))
offer = data.get("offers", {})
missing = [k for k in ("price", "priceCurrency") if k not in offer and "priceSpecification" not in offer]
print("Template coverage (pages with the expected type / pages): " +
      ", ".join(f"{t} {v[1]}/{v[0]}" for t, v in sorted(coverage.items())))
print("day-22l Offer is missing: " + ", ".join(f"`{m}`" for m in missing) + " (both required for merchant listings)")
print()
print(table([(k, f"`{p}`", m, c) for k, p, m, c in findings], ["Kind", "URL", "Finding", "Clicks 28d"]))
print()
with_types = {path(r["Address"]) for r in rows if int(r["Total Types"]) > 0}
print("Markup on URLs set aside for indexing review: " +
      ", ".join(f"{p} ({w})" for p, w in NON_CANONICAL.items() if p in with_types))
