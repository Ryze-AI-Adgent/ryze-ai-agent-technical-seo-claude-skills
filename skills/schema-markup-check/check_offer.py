from argparse import ArgumentParser
from html.parser import HTMLParser
import json
from pathlib import Path


class JsonLdScripts(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.scripts = []
        self.pending = None

    def handle_starttag(self, tag, attrs):
        if tag == "script" and str(dict(attrs).get("type")).lower().strip() == "application/ld+json":
            self.pending = []

    def handle_data(self, data):
        if self.pending is not None:
            self.pending.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.pending is not None:
            self.scripts.append("".join(self.pending))
            self.pending = None


def entities(value):
    if isinstance(value, dict):
        yield value
        yield from entities(value.get("@graph"))
    elif isinstance(value, list):
        for entry in value:
            yield from entities(entry)


def types(value):
    return value if isinstance(value, list) else [value]


def main():
    parser = ArgumentParser(description="Check inline Product Offer price fields in saved HTML.")
    parser.add_argument("html", type=Path)
    args = parser.parse_args()
    try:
        page = JsonLdScripts()
        page.feed(args.html.read_text(encoding="utf-8-sig"))
        page.close()
        if page.pending is not None:
            raise ValueError("unclosed JSON-LD script")
        products = [
            entity for block in page.scripts for entity in entities(json.loads(block))
            if "Product" in types(entity.get("@type"))
        ]
        if not products:
            raise ValueError("no inline Product JSON-LD found")
    except (OSError, ValueError) as error:
        parser.exit(2, f"Input error: {error}\n")
    for product in products:
        print(f"Product: {product.get('name', '(unnamed)')}")
        offers = product.get("offers", [])
        for index, offer in enumerate(offers if isinstance(offers, list) else [offers], 1):
            if not isinstance(offer, dict) or "Offer" not in types(offer.get("@type")):
                print(f"offers[{index}]: review separately (only inline Offer supported)")
                continue
            if offer.get("priceSpecification") or ("@id" in offer and len(offer) <= 2):
                print(f"offers[{index}]: review price specification or reference separately")
                continue
            fields = (
                ("price", offer.get("price") not in (None, "")),
                ("priceCurrency", bool(str(offer.get("priceCurrency") or "").strip())),
            )
            missing = [field for field, present in fields if not present]
            print(f"offers[{index}]: " + ("missing " + ", ".join(missing) if missing else "price fields present"))
        if not offers:
            print("No inline offers to check.")
    print("Scope: saved markup only. Verify the corrected page in Google's Rich Results Test.")


if __name__ == "__main__":
    main()
