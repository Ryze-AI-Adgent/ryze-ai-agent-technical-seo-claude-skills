#!/usr/bin/env python3
"""Recomputes every number in expected.md from input/ with the rules of skills/internal-link-audit/SKILL.md."""
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import gsc_clicks, path, read, table  # noqa: E402

SKILL = "internal-link-audit"
crawl = {path(r["Address"]): r for r in read(SKILL, "crawl-internal-html.csv")}
links = read(SKILL, "crawl-inlinks-to-errors.csv")
gsc = gsc_clicks(SKILL)
clk = lambda p: gsc.get(p, (0, 0))[0]
MIN_CLICKS, MAX_DEPTH, MIN_UNIQUE = 100, 3, 3


def final(p):
    hops = [p]
    while p in crawl and crawl[p]["Redirect URL"]:
        p = path(crawl[p]["Redirect URL"])
        hops.append(p)
    return hops


# A. links to redirects and errors, by destination
dest = defaultdict(lambda: {"links": 0, "sources": set(), "code": ""})
by_source = defaultdict(int)
for l in links:
    d = path(l["Destination"])
    dest[d]["links"] += 1
    dest[d]["sources"].add(path(l["Source"]))
    dest[d]["code"] = l["Status Code"]
    by_source[path(l["Source"])] += 1
rows_a = []
for d, v in sorted(dest.items(), key=lambda kv: (-kv[1]["links"], kv[0])):
    code = int(v["code"])
    hops = final(d)
    if 300 <= code < 400:
        fix = f"Change the links to {hops[-1]}" + (f" (chain: {' > '.join(hops)})" if len(hops) > 2 else "")
    elif code >= 500:
        fix = "Fix the server error first; keep the links if the page comes back"
    else:
        fix = "Link to a live replacement, or remove the links"
    rows_a.append((f"`{d}`", code, v["links"], len(v["sources"]), gsc[d][0] if d in gsc else "Unreported", fix))
total_links = sum(v["links"] for v in dest.values())
src_rows = sorted(by_source.items(), key=lambda kv: (-kv[1], kv[0]))

# B. orphans: clicks in Search Console, not reached by the crawl
orphans = sorted([(p, c) for p, (c, _i) in gsc.items() if c > 0 and p not in crawl], key=lambda x: -x[1])

# C/D. deep and under-linked pages with clicks
deep, weak = [], []
for p, r in crawl.items():
    if r["Status Code"] != "200" or r["Indexability"] != "Indexable":
        continue
    d, u = int(r["Crawl Depth"]), int(r["Unique Inlinks"])
    if d > MAX_DEPTH and clk(p) > 0:
        deep.append((p, d, u, clk(p)))
    elif clk(p) >= MIN_CLICKS and u < MIN_UNIQUE:
        weak.append((p, d, u, clk(p)))
deep.sort(key=lambda x: -x[3])
weak.sort(key=lambda x: -x[3])

# strong pages to link from: indexable 200 pages, most clicks, depth <= 1
strong = sorted([(p, clk(p)) for p, r in crawl.items() if r["Status Code"] == "200" and r["Indexability"] == "Indexable"
                 and int(r["Crawl Depth"]) <= 1 and clk(p) > 0], key=lambda x: -x[1])[:5]

print(f"Internal links to redirects or errors: {total_links} links to {len(dest)} URLs from {len(by_source)} source pages")
print(table(rows_a, ["Destination", "Status", "Links", "Source pages", "Clicks 28d", "Fix"]))
print()
print("Source pages with the most bad links: " + ", ".join(f"{p} ({n})" for p, n in src_rows[:5]))
print()
print("Orphans with clicks: " + ", ".join(f"{p} ({c})" for p, c in orphans) + f"; total {sum(c for _, c in orphans)} clicks")
print("Deep pages (depth > 3) with clicks: " + ", ".join(f"{p} (depth {d}, {u} unique inlinks, {c} clicks)" for p, d, u, c in deep))
print("Under-linked (>= 100 clicks, < 3 unique inlinks): " + ", ".join(f"{p} (depth {d}, {u} unique inlinks, {c} clicks)" for p, d, u, c in weak))
print("Strong pages to link from (depth <= 1): " + ", ".join(f"{p} ({c})" for p, c in strong))
