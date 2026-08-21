#!/usr/bin/env python3
"""Check that a vista HTML file is *self-contained* and well-formed.

Hard constraint of the skill: a rendered page must open offline, by
double-click, with no external asset required to view.

Checks:
  1. Has a root <html> element (well-formed-ish).
  2. No external <link rel="stylesheet"> (styles must be inlined).
  3. No external <script> / <img> / <source> / <link> to http(s) EXCEPT a
     Chart.js script from cdn.jsdelivr.net — and that's only allowed when the
     file also contains a <canvas> fallback (per chart-rules.md) so a failed
     / offline CDN load still reads. '#' anchors are ignored.

Usage:
  python3 scripts/check_html.py path/to/page.html [more.html ...]
Exit code 0 = all pass.
"""

import re
import sys
from html.parser import HTMLParser

ALLOWED_CDN_HOSTS = ("cdn.jsdelivr.net",)
SKIP_SECHEMES = ("#", "mailto:", "tel:", "data:")
EXTERNAL_TAGS = {"link", "script", "img", "source", "iframe", "video", "audio", "object", "embed"}


class SelfContainmentParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.root_html = False
        self.external = []          # (tag, attr, url)
        self.has_canvas = False

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "html":
            self.root_html = True
        if tag == "canvas":
            self.has_canvas = True
        for attr in ("src", "href", "poster", "data"):
            url = d.get(attr)
            if url is None:
                continue
            if any(url.startswith(s) for s in SKIP_SECHEMES):
                continue
            if url.startswith("//"):
                self.external.append((tag, attr, url))
            elif url.startswith("http://") or url.startswith("https://"):
                self.external.append((tag, attr, url))
            elif attr in ("src", "data") and re.match(r"^[\w./]+\.[a-z0-9]{2,4}([?#]|$)", url, re.I):
                self.external.append((tag, attr, url))  # relative file asset


def check(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    p = SelfContainmentParser()
    p.feed(src)
    errors = []

    if not p.root_html:
        errors.append("no root <html> element")

    for tag, attr, url in p.external:
        host_ok = any(url.startswith(f"https://{h}") or url.startswith(f"http://{h}") for h in ALLOWED_CDN_HOSTS)
        if tag == "link" and attr == "href":
            errors.append(f"external stylesheet <link href={url!r}> (styles must be inlined)")
        elif (tag, attr) == ("script", "src"):
            if not host_ok:
                errors.append(f"external script {url!r} (runs offline-breaking; only Chart.js CDN allowed)")
            elif not p.has_canvas:
                errors.append(f"external script {url!r} without a <canvas> fallback (offline reader sees nothing)")
        else:
            errors.append(f"external {attr}={url!r} in <{tag}>")

    return errors, p.has_canvas


def main(argv):
    paths = [p for p in argv if p.endswith(".html")]
    if not paths:
        print("usage: check_html.py <page.html> [more...]")
        return 2
    failed = 0
    for path in paths:
        errors, has_canvas = check(path)
        if errors:
            failed += 1
            print(f"[FAIL] {path}")
            for e in errors:
                print(f"        - {e}")
        else:
            tag = " (canvas fallback present)" if has_canvas else ""
            print(f"[ ok ] {path}{tag}")
    print(f"\n{len(paths) - failed}/{len(paths)} self-contained")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))