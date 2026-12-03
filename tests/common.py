"""Shared helpers for the expected.py scripts. Standard library only."""
import csv
import os
from urllib.parse import urlsplit

TESTS = os.path.dirname(os.path.abspath(__file__))

UTILITY = ("/cart", "/account", "/checkout", "/login", "/search", "/thank-you", "/wishlist")
SHOP_FOLDERS = ("tents", "sleeping-bags", "backpacks", "jackets", "stoves")


def read(skill, name):
    with open(os.path.join(TESTS, skill, "input", name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def path(url):
    p = urlsplit(url)
    return p.path + (("?" + p.query) if p.query else "")


def gsc_clicks(skill):
    return {path(r["Top pages"]): (int(r["Clicks"]), int(r["Impressions"])) for r in read(skill, "gsc-pages-28d.csv")}


def is_utility(p):
    return p.startswith(UTILITY)


def template(p):
    """Page template by URL pattern (the sample site's folders)."""
    bare = p.split("?")[0]
    seg = [s for s in bare.split("/") if s]
    if not seg:
        return "home"
    if seg[0] == "blog":
        if len(seg) == 1 or seg[1] == "page":
            return "blog list"
        return "blog post"
    if seg[0] in SHOP_FOLDERS:
        return "category" if len(seg) == 1 else "product"
    return "info"


def table(rows, head):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)
