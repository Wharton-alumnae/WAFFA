# WAFFA Holiday Gift Shop

The public gift shop page for the Wharton Alumnae Founders & Funders Association: a directory of gifts from companies founded by Wharton and Penn alumnae. Each card links out to the founder's own store; nothing is sold on this site.

## How it works

- `data/brands.json` is the list of brands on the page, grouped into sections. Only brands marked **Keep** in the 2026 decision column of the WAFFA Airtable belong here.
- `logos/` holds a copy of each brand's logo (Airtable attachment links expire, so logos are stored here).
- `data/site.json` holds page text and the founder submission form link (`submit_url`). The form is https://airtable.com/shrfCGzwfo3FYUBxv and appears as the "Complete the form" button in the footer.
- `build.py` turns those into `index.html`. Run `python3 build.py` after any change.
- GitHub Pages serves `index.html` from the `main` branch.

## Updating the list

A scheduled task checks the Airtable twice a day. New form submissions are researched (live link, ownership, logo, giftable, Wharton/Penn affiliation), noted in the "2026 update" column and set to **Pending review**. When a WAFFA admin changes a row to **Keep**, the next run adds it here, saves its logo, rebuilds and publishes. Rows changed to **Drop** are removed on the next run.

To add or remove a brand by hand: edit `data/brands.json`, add the logo to `logos/` (PNG, trimmed, max 480x240), run `python3 build.py`, and commit.

Each brand entry:

```json
{"name": "Brand", "url": "https://...", "desc": "One line.", "founder": "Jane Doe", "year": "WG20", "byline": "Jane Doe, WG20", "slug": "brand", "logo": "logos/brand.png", "airtable_id": "rec..."}
```

Set `"logo": ""` to show the brand name as text instead of a logo.
