#!/usr/bin/env python3
"""Writes the synthetic sample exports in examples/data/ and copies them into tests/<skill>/input/.

Standard library only. The shop is invented; example.com is reserved for documentation.
Run from the repository root:  python tests/make_sample_data.py
"""
import csv
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "examples", "data")
SITE = "https://www.example.com"
HTML = "text/html; charset=UTF-8"

# ---------------------------------------------------------------- crawl (Screaming Frog, Internal tab, HTML)
# path, status code, title, meta description, h1, meta robots, canonical ("self", "" or a path),
# word count, crawl depth, inlinks, unique inlinks, response time (s), redirect target path
P = [
    ("/", 200, "NorthPine Outdoor Gear | Tents, Sleeping Bags and Backpacks", "Tents, sleeping bags, backpacks and jackets for hikers and campers. Returns within 60 days.", "Outdoor gear for every trail", "", "self", 640, 0, 52, 40, 0.42, ""),
    ("/tents/", 200, "Tents | NorthPine", "Dome, tunnel and ultralight tents for one to four people, tested in wind and rain.", "Tents", "", "self", 420, 1, 48, 38, 0.51, ""),
    ("/sleeping-bags/", 200, "Sleeping Bags | NorthPine", "Down and synthetic sleeping bags rated from +5 to -15 C.", "Sleeping bags", "", "self", 380, 1, 46, 37, 0.48, ""),
    ("/backpacks/", 200, "Backpacks | NorthPine", "Day packs and trekking backpacks from 22 to 65 litres.", "Backpacks", "", "self", 360, 1, 47, 38, 0.47, ""),
    ("/jackets/", 200, "Jackets | NorthPine", "Rain shells and down jackets for hiking and camping.", "Jackets", "", "self", 340, 1, 45, 37, 0.50, ""),
    ("/stoves/", 200, "Camp Stoves | NorthPine", "Canister stoves, pots and fuel for camp cooking.", "Camp stoves", "", "self", 310, 1, 44, 36, 0.46, ""),
    ("/deals/", 200, "Deals | NorthPine", "Current deals on tents, bags and packs.", "Deals", "", "self", 260, 1, 37, 36, 0.55, ""),
    ("/blog/", 200, "Blog | NorthPine", "Guides on choosing and using outdoor gear.", "Blog", "", "self", 300, 1, 40, 36, 0.44, ""),
    ("/about/", 200, "About NorthPine", "Who we are and how we test our gear.", "About us", "", "self", 520, 1, 39, 36, 0.39, ""),
    ("/contact/", 200, "Contact | NorthPine", "Contact our team by email or phone.", "Contact", "", "self", 140, 1, 39, 36, 0.37, ""),
    ("/shipping/", 200, "Shipping | NorthPine", "Delivery times and costs.", "Shipping", "", "self", 310, 1, 38, 35, 0.41, ""),
    ("/returns/", 200, "Returns | NorthPine", "", "Returns", "", "self", 45, 1, 38, 35, 0.40, ""),
    ("/cart/", 200, "Cart | NorthPine", "", "Your cart", "noindex, nofollow", "self", 30, 1, 40, 36, 0.62, ""),
    ("/account/login/", 200, "Log in | NorthPine", "", "Log in", "noindex, nofollow", "self", 25, 1, 40, 36, 0.58, ""),
    # products
    ("/tents/dome-2p/", 200, "Dome 2P Tent | NorthPine", "Two-person dome tent, 2.1 kg, 3000 mm waterproof flysheet.", "Dome 2P tent", "noindex, follow", "self", 610, 2, 12, 6, 0.52, ""),
    ("/tents/tunnel-4p/", 200, "Tunnel 4P Family Tent | NorthPine", "Four-person tunnel tent with two porches.", "Tunnel 4P tent", "", "self", 580, 2, 10, 5, 0.55, ""),
    ("/tents/tunnel-3p/", 404, "Page not found | NorthPine", "", "Page not found", "", "", 40, 2, 11, 9, 0.21, ""),
    ("/sleeping-bags/down-0c/", 301, "", "", "", "", "", 0, 2, 14, 14, 0.12, "/sleeping-bags/down-minus-5c/"),
    ("/sleeping-bags/down-minus-5c/", 200, "Down Sleeping Bag -5 C | NorthPine", "Down sleeping bag with a -5 C comfort rating, 900 g.", "Down sleeping bag -5 C", "", "self", 560, 3, 3, 3, 0.49, ""),
    ("/sleeping-bags/synthetic-5c/", 200, "Synthetic Sleeping Bag +5 C | NorthPine", "Synthetic sleeping bag for summer camping.", "Synthetic sleeping bag +5 C", "", "self", 540, 2, 2, 2, 0.47, ""),
    ("/backpacks/trail-45l/", 200, "Trail 45L Backpack | NorthPine", "45-litre trekking backpack with an adjustable back system.", "Trail 45L backpack", "", "/backpacks/", 600, 2, 9, 6, 0.50, ""),
    ("/backpacks/day-22l/", 200, "Day 22L Backpack | NorthPine", "22-litre day pack with a rain cover.", "Day 22L backpack", "", "self", 520, 2, 8, 5, 0.46, ""),
    ("/jackets/rain-shell/", 200, "Rain Shell Jacket | NorthPine", "Three-layer rain shell, 20,000 mm waterproof.", "Rain shell jacket", "", "self", 590, 2, 10, 6, 0.53, ""),
    ("/jackets/rain-shell/?color=blue", 200, "Rain Shell Jacket | NorthPine", "Three-layer rain shell, 20,000 mm waterproof.", "Rain shell jacket", "", "", 590, 3, 1, 1, 0.54, ""),
    ("/jackets/rain-shell/?color=red", 200, "Rain Shell Jacket | NorthPine", "Three-layer rain shell, 20,000 mm waterproof.", "Rain shell jacket", "", "", 590, 3, 1, 1, 0.52, ""),
    ("/jackets/down-hoodie/", 200, "Down Hoodie | NorthPine", "", "Down hoodie", "", "self", 500, 2, 8, 5, 0.48, ""),
    ("/stoves/canister-mini/", 500, "", "", "", "", "", 0, 2, 5, 5, 3.10, ""),
    ("/stoves/titanium-pot-set/", 200, "Titanium Pot Set | NorthPine", "", "Titanium pot set", "", "self", 430, 2, 6, 4, 0.45, ""),
    # blog
    ("/blog/how-to-choose-a-tent/", 200, "How to Choose a Tent: Size, Weight and Seasons | NorthPine", "A step-by-step guide to choosing a tent for your trips.", "How to choose a tent", "", "self", 2400, 2, 11, 8, 0.58, ""),
    ("/blog/layering-guide/", 200, "Layering Guide for Hiking | NorthPine", "How to layer clothes for hiking in any weather.", "Layering guide", "", "self", 1900, 2, 8, 6, 2.40, ""),
    ("/blog/page/2/", 200, "Blog | NorthPine", "Guides on choosing and using outdoor gear.", "Blog", "", "self", 280, 2, 2, 2, 0.43, ""),
    ("/blog/page/3/", 200, "Blog | NorthPine", "Guides on choosing and using outdoor gear.", "Blog", "", "self", 260, 3, 1, 1, 0.44, ""),
    ("/blog/stove-fuel-guide/", 200, "Stove Fuel Guide | NorthPine", "Which fuel to use for camp stoves at altitude and in cold weather.", "Stove fuel guide", "", "self", 1500, 4, 2, 2, 0.51, ""),
    ("/blog/winter-camping-checklist/", 200, "Winter Camping Checklist: 42 Things to Pack for Snow and Cold Nights | NorthPine", "Everything to pack for winter camping, in one printable list.", "Winter camping checklist", "", "self", 2100, 5, 1, 1, 0.56, ""),
    # redirect chain
    ("/old-sale/", 301, "", "", "", "", "", 0, 2, 6, 6, 0.10, "/sale/"),
    ("/sale/", 301, "", "", "", "", "", 0, 3, 1, 1, 0.11, "/deals/"),
]

INDEX_STATUS = {404: "Client Error", 500: "Server Error", 301: "Redirected"}


def crawl_rows():
    rows = []
    for (path, code, title, desc, h1, robots, canon, wc, depth, inl, uinl, rt, red) in P:
        url = SITE + path
        status = {200: "OK", 301: "Moved Permanently", 404: "Not Found", 500: "Internal Server Error"}[code]
        if code != 200:
            idx, idx_status = "Non-Indexable", INDEX_STATUS[code]
        elif "noindex" in robots:
            idx, idx_status = "Non-Indexable", "noindex"
        elif canon not in ("self", ""):
            idx, idx_status = "Non-Indexable", "Canonicalised"
        else:
            idx, idx_status = "Indexable", ""
        canon_url = url if canon == "self" else (SITE + canon if canon else "")
        rows.append({
            "Address": url, "Content Type": HTML if code != 301 else "", "Status Code": code, "Status": status,
            "Indexability": idx, "Indexability Status": idx_status,
            "Title 1": title, "Title 1 Length": len(title),
            "Meta Description 1": desc, "Meta Description 1 Length": len(desc),
            "H1-1": h1, "Meta Robots 1": robots, "Canonical Link Element 1": canon_url,
            "Word Count": wc, "Crawl Depth": depth, "Inlinks": inl, "Unique Inlinks": uinl,
            "Response Time": f"{rt:.2f}", "Redirect URL": SITE + red if red else "",
            "Redirect Type": "HTTP Redirect" if red else "",
        })
    rows.append({"Address": SITE + "/search?q=tent", "Content Type": "", "Status Code": 0,
                 "Status": "Blocked by Robots.txt", "Indexability": "Non-Indexable",
                 "Indexability Status": "Blocked by Robots.txt", "Title 1": "", "Title 1 Length": 0,
                 "Meta Description 1": "", "Meta Description 1 Length": 0, "H1-1": "", "Meta Robots 1": "",
                 "Canonical Link Element 1": "", "Word Count": 0, "Crawl Depth": 1, "Inlinks": 40,
                 "Unique Inlinks": 36, "Response Time": "", "Redirect URL": "", "Redirect Type": ""})
    return rows


# ---------------------------------------------------------------- inlinks to 3xx / 4xx / 5xx (bulk export)
def inlink_rows():
    def L(src, dst, anchor, code, status, pos="Content"):
        return {"Type": "Hyperlink", "Source": SITE + src, "Destination": SITE + dst, "Anchor": anchor,
                "Status Code": code, "Status": status, "Follow": "TRUE", "Link Position": pos}
    rows = []
    for src in ["/sleeping-bags/", "/", "/blog/winter-camping-checklist/", "/blog/layering-guide/",
                "/tents/dome-2p/", "/tents/tunnel-4p/", "/sleeping-bags/synthetic-5c/", "/backpacks/trail-45l/",
                "/backpacks/day-22l/", "/jackets/rain-shell/", "/jackets/down-hoodie/", "/stoves/titanium-pot-set/",
                "/blog/how-to-choose-a-tent/", "/deals/"]:
        rows.append(L(src, "/sleeping-bags/down-0c/", "Down sleeping bag 0 C", 301, "Moved Permanently"))
    for src, n in [("/tents/", 2), ("/blog/how-to-choose-a-tent/", 2), ("/tents/dome-2p/", 1), ("/tents/tunnel-4p/", 1),
                   ("/backpacks/trail-45l/", 1), ("/blog/winter-camping-checklist/", 1),
                   ("/sleeping-bags/synthetic-5c/", 1), ("/jackets/rain-shell/", 1), ("/stoves/titanium-pot-set/", 1)]:
        for _ in range(n):
            rows.append(L(src, "/tents/tunnel-3p/", "Tunnel 3P tent", 404, "Not Found"))
    for src in ["/", "/blog/", "/about/", "/shipping/", "/returns/", "/contact/"]:
        rows.append(L(src, "/old-sale/", "Sale", 301, "Moved Permanently", "Footer"))
    for src in ["/stoves/", "/stoves/titanium-pot-set/", "/blog/stove-fuel-guide/", "/blog/winter-camping-checklist/",
                "/tents/tunnel-4p/"]:
        rows.append(L(src, "/stoves/canister-mini/", "Canister Mini stove", 500, "Internal Server Error"))
    return rows


# ---------------------------------------------------------------- Search Console, Performance > Pages, 28 days
GSC = [
    ("/", 1850, 41200, 3.1), ("/tents/", 920, 30500, 5.4), ("/sleeping-bags/", 610, 21000, 6.0),
    ("/backpacks/", 580, 19800, 6.3), ("/jackets/", 540, 18800, 6.6), ("/tents/dome-2p/", 410, 15800, 6.2),
    ("/blog/winter-camping-checklist/", 340, 22100, 7.9), ("/stoves/", 300, 12100, 7.4),
    ("/blog/how-to-choose-a-tent/", 280, 25400, 8.8), ("/backpacks/trail-45l/", 260, 9900, 8.4),
    ("/jackets/rain-shell/", 230, 8100, 7.7), ("/sleeping-bags/down-minus-5c/", 190, 7400, 9.1),
    ("/jackets/down-hoodie/", 170, 6400, 8.9), ("/blog/layering-guide/", 160, 14800, 9.3),
    ("/sleeping-bags/synthetic-5c/", 150, 6900, 9.6), ("/tents/tunnel-4p/", 140, 5600, 9.8),
    ("/tents/ultralight-1p/", 120, 5100, 11.2), ("/backpacks/day-22l/", 110, 4800, 10.4),
    ("/deals/", 95, 2600, 6.8), ("/stoves/canister-mini/", 85, 3900, 10.9), ("/blog/stove-fuel-guide/", 75, 6100, 12.3),
    ("/stoves/titanium-pot-set/", 60, 2700, 11.6), ("/contact/", 55, 1400, 3.6), ("/tents/tunnel-3p/", 48, 2900, 12.8),
    ("/about/", 40, 1200, 4.2), ("/sleeping-bags/down-0c/", 35, 1900, 13.5), ("/blog/gear-repair-guide/", 30, 3300, 14.1),
    ("/shipping/", 25, 800, 5.1), ("/blog/", 22, 1900, 13.0), ("/jackets/rain-shell/?color=blue", 12, 900, 15.2),
]


def gsc_rows():
    return [{"Top pages": SITE + p, "Clicks": c, "Impressions": i, "CTR": f"{100 * c / i:.2f}%", "Position": pos}
            for p, c, i, pos in GSC]


# ---------------------------------------------------------------- Search Console, Page indexing, not indexed
NOT_INDEXED = [
    ("Excluded by ‘noindex’ tag", "/tents/dome-2p/", "2026-11-18"),
    ("Excluded by ‘noindex’ tag", "/cart/", "2026-11-02"),
    ("Excluded by ‘noindex’ tag", "/account/login/", "2026-10-29"),
    ("Alternate page with proper canonical tag", "/backpacks/trail-45l/", "2026-11-16"),
    ("Duplicate without user-selected canonical", "/jackets/rain-shell/?color=red", "2026-11-11"),
    ("Page with redirect", "/sleeping-bags/down-0c/", "2026-11-14"),
    ("Page with redirect", "/old-sale/", "2026-11-09"),
    ("Page with redirect", "/sale/", "2026-11-09"),
    ("Not found (404)", "/tents/tunnel-3p/", "2026-11-17"),
    ("Server error (5xx)", "/stoves/canister-mini/", "2026-11-19"),
    ("Crawled - currently not indexed", "/blog/page/3/", "2026-11-05"),
    ("Crawled - currently not indexed", "/returns/", "2026-11-07"),
    ("Discovered - currently not indexed", "/tents/trekking-pole-2p/", ""),
    ("Blocked by robots.txt", "/search?q=tent", ""),
]


def notindexed_rows():
    return [{"Reason": r, "URL": SITE + p, "Last crawled": d} for r, p, d in NOT_INDEXED]


# ---------------------------------------------------------------- Screaming Frog, Structured Data tab
SCHEMA = {
    "/": (0, 0, ["Organization", "WebSite"]),
    "/tents/": (0, 0, ["BreadcrumbList"]), "/sleeping-bags/": (0, 0, ["BreadcrumbList"]),
    "/backpacks/": (0, 0, ["BreadcrumbList"]), "/jackets/": (0, 0, ["BreadcrumbList"]),
    "/stoves/": (0, 0, ["BreadcrumbList"]), "/about/": (0, 0, ["Organization"]),
    "/tents/dome-2p/": (0, 0, ["Product", "BreadcrumbList"]),
    "/tents/tunnel-4p/": (0, 1, ["Product", "BreadcrumbList"]),
    "/sleeping-bags/down-minus-5c/": (0, 0, ["Product", "BreadcrumbList"]),
    "/sleeping-bags/synthetic-5c/": (0, 0, ["Product", "BreadcrumbList"]),
    "/backpacks/trail-45l/": (0, 0, ["Product", "BreadcrumbList"]),
    "/backpacks/day-22l/": (2, 0, ["Product", "BreadcrumbList"]),
    "/jackets/rain-shell/": (0, 0, ["Product", "BreadcrumbList"]),
    "/jackets/rain-shell/?color=blue": (0, 0, ["Product", "BreadcrumbList"]),
    "/jackets/rain-shell/?color=red": (0, 0, ["Product", "BreadcrumbList"]),
    "/stoves/titanium-pot-set/": (0, 0, ["Product", "BreadcrumbList"]),
    "/blog/how-to-choose-a-tent/": (0, 0, ["Article", "FAQPage", "BreadcrumbList"]),
    "/blog/layering-guide/": (0, 0, ["Article", "BreadcrumbList"]),
    "/blog/stove-fuel-guide/": (0, 0, ["Article", "BreadcrumbList"]),
    "/blog/winter-camping-checklist/": (0, 0, ["Article", "HowTo", "BreadcrumbList"]),
}


def schema_rows():
    rows = []
    for (path, code, *_rest) in P:
        if code != 200:
            continue
        e, w, types = SCHEMA.get(path, (0, 0, []))
        r = {"Address": SITE + path, "Errors": e, "Warnings": w, "Total Types": len(types),
             "Unique Types": len(set(types))}
        for i in range(3):
            r[f"Type-{i + 1}"] = types[i] if i < len(types) else ""
        rows.append(r)
    return rows


SCHEMA_HTML = """<!-- Page source excerpt: https://www.example.com/backpacks/day-22l/ (synthetic sample) -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Day 22L Backpack",
  "image": "https://www.example.com/img/day-22l.jpg",
  "description": "22-litre day pack with a rain cover.",
  "sku": "NP-DAY22",
  "brand": {"@type": "Brand", "name": "NorthPine"},
  "offers": {
    "@type": "Offer",
    "url": "https://www.example.com/backpacks/day-22l/",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition"
  }
}
</script>
"""

# ---------------------------------------------------------------- Search Console, Core Web Vitals (mobile) issue tables
CWV = {
    "cwv-mobile-lcp-poor.csv": ("Group LCP", [("/tents/", "4.6")]),
    "cwv-mobile-inp-poor.csv": ("Group INP", [("/backpacks/", "520")]),
    "cwv-mobile-cls-poor.csv": ("Group CLS", [("/blog/how-to-choose-a-tent/", "0.31")]),
    "cwv-mobile-lcp-needs-improvement.csv": ("Group LCP", [("/tents/dome-2p/", "3.8")]),
}
CWV_CHART = [("2026-10-30", 9, 14, 6), ("2026-11-06", 9, 14, 6), ("2026-11-13", 10, 14, 5),
             ("2026-11-20", 11, 14, 4), ("2026-11-27", 11, 14, 4)]


def write_csv(name, rows, fields=None):
    path = os.path.join(DATA, name)
    fields = fields or list(rows[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    return path


INPUTS = {
    "technical-seo-crawl-triage": ["crawl-internal-html.csv", "gsc-pages-28d.csv"],
    "indexing-canonical-check": ["gsc-not-indexed.csv", "crawl-internal-html.csv", "gsc-pages-28d.csv"],
    "internal-link-audit": ["crawl-internal-html.csv", "crawl-inlinks-to-errors.csv", "gsc-pages-28d.csv"],
    "schema-markup-check": ["crawl-structured-data.csv", "schema-day-22l.html", "crawl-internal-html.csv", "gsc-pages-28d.csv"],
    "core-web-vitals-report": list(CWV) + ["cwv-mobile-chart.csv", "gsc-pages-28d.csv"],
}


def main():
    os.makedirs(DATA, exist_ok=True)
    write_csv("crawl-internal-html.csv", crawl_rows())
    write_csv("crawl-inlinks-to-errors.csv", inlink_rows())
    write_csv("gsc-pages-28d.csv", gsc_rows())
    write_csv("gsc-not-indexed.csv", notindexed_rows())
    write_csv("crawl-structured-data.csv", schema_rows())
    with open(os.path.join(DATA, "schema-day-22l.html"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SCHEMA_HTML)
    for name, (col, rows) in CWV.items():
        write_csv(name, [{"URL": SITE + p, col: v} for p, v in rows])
    write_csv("cwv-mobile-chart.csv", [{"Date": d, "Poor": a, "Need improvement": b, "Good": c}
                                        for d, a, b, c in CWV_CHART])
    for skill, files in INPUTS.items():
        dst = os.path.join(ROOT, "tests", skill, "input")
        os.makedirs(dst, exist_ok=True)
        for f in files:
            shutil.copyfile(os.path.join(DATA, f), os.path.join(dst, f))
    print("sample data written")


if __name__ == "__main__":
    main()
