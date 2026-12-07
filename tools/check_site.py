"""Check every page of the built site before deploying.

Usage (from the repo root, with a local server running):
    python3 -m http.server 8788 -d public &
    python3 tools/check_site.py [--new /path/of/new/page/]

Checks each public/**/index.html for: valid JSON-LD, in-page anchors that exist,
internal links and images that return 200 locally, links to other pages' #anchors,
absolute https://rakazo.org URLs (canonical, og:image, schema) that exist on disk,
a canonical that matches the page's own path, balanced structural tags, and Copy
buttons that have a target and the copy script. For the page given with --new it
also requires zero external links inside <main>. Exits 1 if anything fails.
"""
import glob, json, os, re, subprocess, sys
from html.parser import HTMLParser

BASE = 'http://localhost:8788'
new_page = None
if '--new' in sys.argv:
    new_page = sys.argv[sys.argv.index('--new') + 1]


class Tags(HTMLParser):
    T = ('ol', 'ul', 'li', 'table', 'tr', 'td', 'th', 'section', 'figure', 'details', 'div', 'a', 'p', 'pre')

    def __init__(self):
        super().__init__()
        self.stack, self.errors = [], []

    def handle_starttag(self, tag, attrs):
        if tag in self.T:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.T:
            if self.stack and self.stack[-1] == tag:
                self.stack.pop()
            else:
                self.errors.append((tag, self.getpos()))


def status(path):
    return subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', BASE + path],
                          capture_output=True, text=True).stdout


failed = False
for p in sorted(glob.glob('public/**/index.html', recursive=True)):
    s = open(p).read()
    page = '/' + p.replace('public/', '').replace('index.html', '')
    problems = []
    try:
        json.loads(re.search(r'ld\+json">(.*?)</script>', s, re.S).group(1))
    except Exception as e:  # noqa: BLE001
        problems.append(f'JSON-LD: {e}')
    problems += [f'missing #{a}' for a in set(re.findall(r'href="#([a-z0-9-]+)"', s)) if f'id="{a}"' not in s]
    for link in set(re.findall(r'(?:href|src)="(/[^"#]*)"', s)):
        code = status(link)
        if code != '200':
            problems.append(f'{link} -> {code}')
    for target, anchor in set(re.findall(r'href="(/[a-z0-9/-]+/)#([a-z0-9-]+)"', s)):
        f = 'public' + target + 'index.html'
        if not os.path.exists(f) or f'id="{anchor}"' not in open(f).read():
            problems.append(f'{target}#{anchor} missing')
    for url in set(re.findall(r'"(https://rakazo\.org[^"#]*)"', s)):
        path = url.replace('https://rakazo.org', '') or '/'
        if not os.path.exists('public' + path + ('index.html' if path.endswith('/') else '')):
            problems.append(f'absolute URL missing: {url}')
    canon = re.search(r'rel="canonical" href="https://rakazo\.org([^"]*)"', s)
    if not canon or canon.group(1) != page:
        problems.append(f'canonical {canon.group(1) if canon else None} != {page}')
    if '<main' in s:
        main = s[s.index('<main'):s.index('</main>')]
        t = Tags()
        t.feed(main)
        problems += [f'tag error {e}' for e in t.errors[:3]]
        if new_page and page == new_page and re.search(r'href="https?://', main):
            problems.append('external link inside <main>')
    for target in re.findall(r'data-copy="([^"]+)"', s):
        if f'id="{target}"' not in s:
            problems.append(f'copy target {target} missing')
    if 'data-copy=' in s and "querySelectorAll('[data-copy]')" not in s:
        problems.append('copy buttons without copy script')
    print(('OK   ' if not problems else 'FAIL ') + page + ('' if not problems else ' :: ' + '; '.join(problems)))
    failed = failed or bool(problems)

sys.exit(1 if failed else 0)
