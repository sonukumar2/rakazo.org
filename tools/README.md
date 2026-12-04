# Site tools

Helpers for making rakazo.org guide images and checking pages. Not served by the site.

- `annotate_lib.py`: orange boxes, numbered labels and arrows on screenshots. Import it, then call `go(src, dst, items, crop)`.
- `featured.py`: 1200x630 featured image from a screenshot and two title lines.
- `full.js`: full-page desktop and phone screenshots of a URL, with overflow and broken-image checks.

Setup: `npm install` in this folder (puppeteer-core, uses the installed Google Chrome). Needs Python Pillow.
