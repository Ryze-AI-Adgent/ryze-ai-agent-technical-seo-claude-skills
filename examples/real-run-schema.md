> Codex ran `schema-markup-check` 1.1.0 on the files in `examples/data/` on December 1, 2026. See the [run record](../tests/schema-markup-check/runs.md).

# Schema markup check

The expected type appears on 1 of 1 home pages, 5 of 5 shop categories, 6 of 7 product pages and 4 of 4 blog posts. Shop promotions, post lists, pagination and info pages are outside those coverage totals. Fix the two reported validation errors on the Day 22L backpack first.

| Kind | URL | Finding | Clicks | What to do |
|---|---|---|---|---|
| Error | /backpacks/day-22l/ | Crawler reports 2 errors. The supplied Product block lacks the offer amount and currency | 110 | Add the two missing fields. Test the live markup to identify both crawler errors |
| Missing | /jackets/down-hoodie/ | No Product markup | 170 | Check the theme's product markup and use the hoodie page's actual product data |
| Warning | /tents/tunnel-4p/ | 1 crawler warning | 140 | Use the Rich Results Test to identify the warning |
| No rich result | /blog/winter-camping-checklist/ | Google retired HowTo rich results | 340 | Keep the markup if another tool uses it |
| No rich result | /blog/how-to-choose-a-tent/ | Google retired FAQ rich results in May 2026 | 280 | Keep the markup if another tool uses it |

### Day 22L Backpack

Use this Product block in the shop theme. The amount and stock status come from the supplied context. The source excerpt contains only Product markup, so test the BreadcrumbList separately.

```json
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
    "itemCondition": "https://schema.org/NewCondition",
    "price": "59.00",
    "priceCurrency": "EUR"
  }
}
```

For the Down Hoodie, use the same structure when you have its image, offer amount, currency and availability. Those values were outside the supplied files.

### Indexing to review

Set aside /tents/dome-2p/ (noindex), /backpacks/trail-45l/ (declares /backpacks/ as canonical), and the blue and red /jackets/rain-shell/ parameter URLs (likely duplicates with no canonical). Check the indexing skill for a closer look.

Test a corrected page from each template in the [Rich Results Test](https://search.google.com/test/rich-results), then validate the issue in the applicable Search Console report. See Google's [merchant listing guide](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing) and [Search updates](https://developers.google.com/search/updates).

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-technical-seo-claude-skills&utm_content=example_schema_markup_check), I could inspect /backpacks/day-22l/ in Search Console after the fix and see when Google last crawled it.
