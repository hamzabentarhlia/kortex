import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {".git", ".audit", "node_modules", "docs", "scripts", "src", "media", "assets", "data"}
MIN_LINKS = 3


def pages():
    for f in ROOT.rglob("index.html"):
        if SKIP & set(f.relative_to(ROOT).parts):
            continue
        html = f.read_text(encoding="utf-8")
        if 'name="robots" content="noindex' in html or 'http-equiv="refresh"' in html:
            continue
        url = "/" + str(f.parent.relative_to(ROOT)).replace(".", "").strip("/") + "/"
        yield url.replace("//", "/"), html


def main_links(html):
    m = re.search(r'<main[^>]*>(.*)</main>', html, re.S)
    body = m.group(1) if m else ""
    body = re.sub(r'<nav\b.*?</nav>', "", body, flags=re.S)
    body = re.sub(r'<div class="cta-band.*', "", body, flags=re.S)
    out = set()
    for href in re.findall(r'<a\b[^>]*href="(/[^"#?]*)', body):
        if not href.endswith("/"):
            continue
        out.add(href)
    return out


def run():
    site = dict(pages())
    inbound = defaultdict(set)
    weak = []
    for url, html in site.items():
        links = {l for l in main_links(html) if l in site and l != url}
        for l in links:
            inbound[l].add(url)
        if len(links) < MIN_LINKS and url not in ("/", "/fr/"):
            weak.append((url, len(links)))
    orphans = sorted(u for u in site if not inbound[u] and u not in ("/", "/fr/"))
    print(f"pages checked: {len(site)}")
    print(f"orphans (no in-content inbound link): {len(orphans)}")
    for u in orphans:
        print("  orphan", u)
    print(f"pages with fewer than {MIN_LINKS} in-content links to other pages: {len(weak)}")
    for u, n in sorted(weak):
        print(f"  weak {u} ({n})")
    return 1 if orphans or weak else 0


if __name__ == "__main__":
    sys.exit(run())
