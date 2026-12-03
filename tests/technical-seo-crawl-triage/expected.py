#!/usr/bin/env python3
"""Recomputes every number in expected.md from input/ with the rules of skills/technical-seo-crawl-triage/SKILL.md."""
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import gsc_clicks, is_utility, path, read, table  # noqa: E402

SKILL = "technical-seo-crawl-triage"
crawl = read(SKILL, "crawl-internal-html.csv")
gsc = gsc_clicks(SKILL)
by = {path(r["Address"]): r for r in crawl}
clk = lambda p: gsc.get(p, (0, 0))[0]
imp = lambda p: gsc.get(p, (0, 0))[1]
TIER = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}
issues = []  # (tier, path, issue, fix)


def add(tier, p, issue, fix):
    issues.append((tier, p, issue, fix))


intended = []
for p, r in by.items():
    code = int(r["Status Code"] or 0)
    robots = (r["Meta Robots 1"] or "").lower()
    canon = path(r["Canonical Link Element 1"]) if r["Canonical Link Element 1"] else ""
    if 400 <= code < 600 and (clk(p) > 0 or int(r["Inlinks"]) > 0):
        add("Critical" if clk(p) > 0 else "High", p, f"Returns {code}, still has {r['Inlinks']} internal links",
            "Restore the page or 301 it to the closest replacement" if code < 500 else "Fix the server error, then re-crawl this URL")
    if code == 200 and "noindex" in robots:
        if is_utility(p):
            intended.append(p)
        else:
            add("Critical" if clk(p) > 0 else "High", p, f"noindex on a page with {clk(p)} clicks", "Remove noindex from the template or page settings")
    if code == 200 and canon and canon != p:
        if canon == p.split("?")[0]:
            pass  # parameter copy pointing to its clean URL: intended
        else:
            add("Critical" if clk(p) > 0 else "High", p, f"Canonical points to another page ({canon})",
                "Make the canonical self-referencing")
    if code == 0 and "robots" in r["Status"].lower():
        if clk(p) > 0:
            add("Critical", p, "Blocked by robots.txt but gets clicks", "Allow it in robots.txt")
        else:
            intended.append(p)

# High: redirect chains, links to redirects, parameter duplicates, orphans
targets = {path(r["Redirect URL"]) for r in crawl if r["Redirect URL"]}
for p, r in by.items():
    code = int(r["Status Code"] or 0)
    if 300 <= code < 400 and p not in targets:  # a middle hop is reported with its chain
        nxt = path(r["Redirect URL"])
        hops, cur = [p, nxt], nxt
        while cur in by and 300 <= int(by[cur]["Status Code"] or 0) < 400:
            cur = path(by[cur]["Redirect URL"])
            hops.append(cur)
        if int(r["Inlinks"]) > 0:
            if len(hops) > 2:
                add("High", p, f"Redirect chain of {len(hops) - 1} hops ({' > '.join(hops)}), {r['Inlinks']} internal links",
                    f"301 {p} straight to {hops[-1]} and update the links")
            else:
                add("High", p, f"{r['Inlinks']} internal links point to a 301 (to {hops[-1]})", f"Update the links to {hops[-1]}")
params = [p for p, r in by.items() if "?" in p and r["Status Code"] == "200" and r["Indexability"] == "Indexable"]
for p in params:
    add("High", p, f"Indexable parameter copy of {p.split('?')[0]} with no canonical",
        f"Add a canonical to {p.split('?')[0]}")
crawled = set(by)
for p, (c, _i) in gsc.items():
    if c > 0 and p not in crawled:
        add("High", p, f"Gets {c} clicks but the crawl never reached it (orphan)", "Link it from its category or a related page")

# Medium
titles = defaultdict(list)
for p, r in by.items():
    if r["Indexability"] == "Indexable" and "?" not in p:
        titles[r["Title 1"]].append(p)
for t, ps in titles.items():
    if len(ps) > 1:
        add("Medium", ps[0], f"Same title on {len(ps)} pages: {', '.join(ps)}", "Give each page its own title (page 2, page 3 ...)")
for p, r in by.items():
    if r["Indexability"] != "Indexable":
        continue
    if int(r["Title 1 Length"]) > 60:
        add("Medium", p, f"Title is {r['Title 1 Length']} characters", "Shorten to about 60 characters, keep the main words first")
    if int(r["Meta Description 1 Length"]) == 0:
        add("Medium", p, "No meta description", "Write one (about 120 to 155 characters)")
    if r["Response Time"] and float(r["Response Time"]) > 1.0:
        add("Medium", p, f"Response time {r['Response Time']} s", "Check the server or page weight; re-test")
    if int(r["Crawl Depth"]) > 3 and clk(p) > 0:
        add("Medium", p, f"Crawl depth {r['Crawl Depth']}, {clk(p)} clicks", "Link it from a page at depth 1 or 2")
    if int(r["Word Count"]) < 100:
        add("Low", p, f"Only {r['Word Count']} words", "Add content or decide to noindex")

issues.sort(key=lambda x: (TIER[x[0]], -clk(x[1]), -imp(x[1]), x[1]))
rows = [(i + 1, t, f"`{p}`", iss, gsc[p][0] if p in gsc else "Unreported", fix) for i, (t, p, iss, fix) in enumerate(issues)]
total = sum(c for c, _ in gsc.values())
crit = sorted({p for t, p, _, _ in issues if t == "Critical"})
crit_clicks = sum(clk(p) for p in crit)
counts = defaultdict(int)
for t, *_ in issues:
    counts[t] += 1
print(f"Crawled URLs: {len(by)}; HTML 200: {sum(1 for r in crawl if r['Status Code'] == '200')}")
print(f"Search Console clicks, 28 days, exported page rows: {total}")
print(f"Critical pages: {len(crit)} with {crit_clicks} clicks ({100 * crit_clicks / total:.1f}% of reported clicks)")
print("Issues by tier: " + ", ".join(f"{k} {counts[k]}" for k in TIER))
print("Intended, keep: " + ", ".join(sorted(intended)))
print()
print(table(rows, ["#", "Tier", "URL", "Issue", "Clicks 28d", "Fix"]))
