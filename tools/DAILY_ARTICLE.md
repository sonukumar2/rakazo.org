# Daily article playbook (rakazo.org)

Used by the scheduled task "rakazo-daily-article". Each run publishes ONE new article from the content plan, the same way the first 11 were made. The owner (repo owner sonukumar2) approved unattended publishing on 7 Dec 2026.

## Paths and accounts

- Repo: `/Users/sonu/Downloads/AI-saas-new-folder/rakazo.org` (git remote `git@github.com:sonukumar2/rakazo.org.git`, branch `main`).
- Site source: `public/` (static HTML, one folder per page with `index.html`). Shared CSS: `public/styles.css`. Images: `public/images/<slug>/`.
- Deploy: `npx wrangler deploy` from the repo root (Cloudflare Workers, serves `public/` on rakazo.org and www.rakazo.org). Wrangler is already logged in.
- Tracker (source of truth for what to write next): local file `content-plan/rakazo-content-plan.html` (gitignored, never commit it) and the published artifact `https://claude.ai/artifact/J5b5KmZ7CcNeJ9e4CpRvud` (slug `8a4f54dc-23c0-46f1-b438-ad2a1fe51130`).
- Tools in `tools/`: `annotate_lib.py` (boxes, numbered labels, arrows on screenshots), `featured.py` (1200x630 featured image), `full.js` (desktop and phone screenshots with overflow and broken-image counts), `check_site.py` (link, schema, canonical and tag checks), `node_modules/puppeteer-core` (run `npm install` in `tools/` if it is missing).

## 0. Safety checks before starting

1. `df -h ~`: if under 1 GB is free, stop and report. Do not delete anything to make room.
2. `git status --short` must be clean, or contain only changes you can explain. If there are changes you did not make, do not touch or commit them; work around them with `git add` on your own paths only.
3. `git pull --ff-only` to pick up any changes.

## 1. Pick the article

In the tracker file, the article rows look like `<tr><td class="num">N</td><td>TITLE</td><td class="slug">/PATH/</td><td>KEYWORDS</td>...<td><span class="pill st-plan">Planned</span></td></tr>`. Take the row with the lowest number that is still `Planned`. Its title, URL path and keywords are the brief. If the page already exists in `public/`, skip to the next Planned row.

If the topic overlaps an existing guide heavily (for example "first bot" vs `/guides/how-rakazo-bots-work/`), still write it, but focus on the new keyword's angle, keep it practical, and link to the existing guide instead of repeating it.

## 2. Research (accuracy first)

- Use only real, current sources: Rakazo's docs in the repo (`https://raw.githubusercontent.com/elie222/rakazo/main/docs/<name>.md`), `https://rakazo.com/docs/...`, the README, releases (`https://api.github.com/repos/elie222/rakazo/releases/latest`), and rakazo.com pages.
- Note the latest release version and use it in the byline. Prices: rakazo.com/pricing, with the date checked.
- Any claim about another product must be checked in that product's own docs. If a site blocks automated access, do not try to get around it; use its docs or a web search instead.
- Never invent numbers, steps or button names. When something is your own reasoning, say so in the text.

## 3. Real screenshots with arrows

- Capture 2 to 5 real screenshots with puppeteer-core (`require('/Users/sonu/Downloads/AI-saas-new-folder/rakazo.org/tools/node_modules/puppeteer-core')`, executablePath `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`, `headless:'new'`, light colour scheme, width 1280). Use `waitUntil:'domcontentloaded'` plus a few seconds' wait; retry once on a timeout. rakazo.com docs pages scroll inside a panel: use a tall viewport and crop instead of scrolling.
- Good sources: rakazo.com docs pages, rakazo.com marketing pages, GitHub pages, and the app screenshots in the repo's `docs/screenshots/` (Apache-2.0: credit them as "Real screenshot from the project's README (Apache-2.0)"). Existing annotated images in `public/images/` can be reused.
- Annotate with `tools/annotate_lib.py` (`from annotate_lib import go`; script run as `python3 script.py <screenshot_dir> <output_dir>`). Use orange boxes, short numbered labels (1, 2, 3) and arrows, at most 3 per image, with labels that do not cover what they point at. Look at every result image before using it. Save as .webp in `public/images/<slug>/`.
- Featured image: `python3 tools/featured.py SHOT x0,y0,x1,y1 public/images/<slug>/<slug>-featured 'TAG' 'Line one' 'Line two' 'Sub line 1' 'Sub line 2'`.
- Use the built-in browser or the user's Chrome only to read pages. Never sign in, create accounts, enter passwords, accept terms or submit forms.

## 4. Write the page

- Copy the newest article page as the template (for example `public/integrations/gmail/index.html`): keep the `<head>` structure (Google Tag Manager snippet GTM-5QCB4236 first), header, footer and copy-button script.
- Update everything in `<head>`: `<title>`, meta description, `og:title`, `og:description`, canonical, `og:url`, `og:image` (the featured .png) and the `article:` times. Rebuild the JSON-LD: Article, BreadcrumbList and FAQPage (from the `<details>` FAQ), plus HowTo for step guides. Check that no URL from the template page is left behind.
- Order at the top: breadcrumb, eyebrow, H1, lead, byline ("Updated D Mon YYYY · what it was checked against · N min read"), featured image, contents list, then sections.
- Style: beginner-friendly, plain words, short sentences, numbered real steps with the exact button names, tables where they help, a "Fix common problems" table and a 5 or 6 question FAQ. Every screenshot is followed by an `<ol class="callouts">` explaining each number.
- Rules from the owner: no "short answer" box; no external links inside `<main>` (write addresses as `<code>`); the line "Independent guide, not affiliated with Rakazo" stays only in the footer bar; images open full size when tapped (`<a class="zoom">`). Do not remove "apk" or "download" wording unless asked, except on `/install/apps/`, which must not use either word.
- Keep contents-list entries short (about 25 characters), or they collide in the two-column list.
- Reuse existing CSS classes (`check-list`, `plain-steps`, `build`, `fit`, `paths`, `two-notes`, `box-mini`, `note`, `note warn`, `codeblock`, `table-wrap`, `examples`). Only add CSS to `public/styles.css` when needed.

## 5. Link it in

- Footer of every page: add `<li><a href="/PATH/">Short title</a></li>` after the previous article's footer link (all `public/**/index.html`).
- Add 1 or 2 contextual links from related existing guides, and a homepage Guides card if it replaces a "Coming soon" placeholder (keep the grid at 6 cards).
- `public/sitemap.xml`: add the URL with today's lastmod.

## 6. Check before publishing (all must pass)

1. Start a local server: `python3 -m http.server 8788 -d public` (in the background; stop it at the end).
2. `python3 tools/check_site.py --new /PATH/` must print OK for every page and exit 0.
3. `node tools/full.js <tmpdir> http://localhost:8788/PATH/` must show scrollWidth 1440 (desktop) and 390 (phone) and `broken 0`. Look at the desktop screenshot for layout problems.
4. If anything fails and you cannot fix it, do NOT publish. Leave the files uncommitted and report what failed.

## 7. Publish

1. `git status --short`: commit only `public/` changes this run made (`git add public`, plus `tools/` only if you changed a tool). Never commit `content-plan/` or files you did not create.
2. Commit message: "Add <title>" plus a short bullet body, ending with the line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Then `git push`.
3. `npx wrangler deploy`. If it does not print "Success", run it once more.
4. Verify live: the new page, every new image, its `og:image` URL and all sitemap URLs return 200 on https://rakazo.org.

## 8. Update the tracker

1. Local file: replace the row's `<tr>` with `<tr class="is-live">` and its status cell with `<td><a class="pill st-live" href="https://rakazo.org/PATH/" target="_blank" rel="noopener">● Live</a><div class="st-date">D Mon</div></td>`. Update `>N of 48</b> articles live`, the progress `width:X%` (N/48*100, 2 decimals), `<span>Updated D Mon YYYY</span></div>`, and `>N</b><span>articles live so far` (or `article live` for 1).
2. Artifact: `get_artifact` for the version, then `edit_version` with the same edits (claude-artifacts tools). If that fails, report it; the local file is still updated.

## 9. Report

End with a short summary: the article published, its live URL, screenshots used, anything unverified or skipped, and the next Planned article.
