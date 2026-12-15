#!/usr/bin/env python3
"""Check a built site without a network connection.

    python3 scripts/check_site.py [folder]        default: _site

Verifies that every internal link, fragment, image and download resolves (with
the exact case and accents), that ids are unique, that paired pages point to
each other, that every route, fragment, file and scholarly link listed in
tests/before-redesign.json still works, and that nothing private or left over
from the old theme was published. Exits with 1 on any failure.
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

REPO = Path(__file__).resolve().parent.parent
SITE = Path(sys.argv[1] if len(sys.argv) > 1 else REPO / "_site").resolve()
ORIGIN = "https://sagangromov.github.io"
BEFORE = json.loads((REPO / "tests/before-redesign.json").read_text(encoding="utf-8"))
# Links of the old theme's footer and the profile URL replaced by its current form.
RETIRED = {"https://github.com/alshedivat/al-folio", "https://jekyllrb.com/", "https://pages.github.com/",
           "https://unsplash.com",
           "https://math.stackexchange.com/users/508844/matheus-andrade?tab=profile"}
errors = []


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.refs, self.meta, self.alt, self.lang = [], [], {}, {}, None
        self.h1, self.images = 0, []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "h1":
            self.h1 += 1
        if tag == "img":
            self.images.append(a)
        for key in ("href", "src", "data-index"):
            if a.get(key):
                self.refs.append(a[key])
        if a.get("srcset"):
            self.refs += [c.split()[0] for c in a["srcset"].split(",")]
        if tag == "link" and a.get("rel") == "canonical":
            self.meta["canonical"] = a["href"]
        if tag == "link" and a.get("rel") == "alternate":
            self.alt[a["hreflang"]] = a["href"]
        if tag == "meta" and a.get("http-equiv") == "refresh":
            self.meta["refresh"] = a["content"].split("url=")[1]


files = {p.relative_to(SITE).as_posix() for p in SITE.rglob("*") if p.is_file()}


def locate(path):
    path = unquote(path).lstrip("/")
    if path == "" or path.endswith("/"):
        path += "index.html"
    return path if path in files else None


pages = {f: Page((SITE / f).read_text(encoding="utf-8")) for f in files if f.endswith(".html")}


def resolve(url, base="/"):
    """File and fragment of an internal URL; None for external ones."""
    u = urlsplit(urljoin(ORIGIN + base, url))
    if u.scheme not in ("http", "https") or u.netloc.lower() != urlsplit(ORIGIN).netloc:
        return None
    return locate(u.path), unquote(u.fragment), u.path


links = 0
for name, page in sorted(pages.items()):
    base = "/" + name.removesuffix("index.html")
    if len(page.ids) != len(set(page.ids)):
        errors.append(f"{name}: duplicate ids {sorted({i for i in page.ids if page.ids.count(i) > 1})}")
    for ref in page.refs:
        hit = resolve(ref, base)
        if hit is None:
            continue
        links += 1
        target, fragment, path = hit
        if target is None:
            errors.append(f"{name}: {path} does not exist")
        elif fragment and target in pages and fragment not in pages[target].ids:
            errors.append(f"{name}: {path} has no #{fragment}")
    if "refresh" in page.meta:
        continue
    if page.h1 != 1:
        errors.append(f"{name}: {page.h1} h1 elements")
    if page.lang not in ("en", "pt-BR"):
        errors.append(f"{name}: lang={page.lang}")
    if any("alt" not in i for i in page.images):
        errors.append(f"{name}: image without alt")
    if page.alt:
        own = page.alt.get(page.lang)
        if own != page.meta.get("canonical") or own != ORIGIN + base:
            errors.append(f"{name}: canonical {page.meta.get('canonical')} and hreflang {own} disagree")
        for code, url in page.alt.items():
            other = pages.get(resolve(url)[0])
            if other is None or other.alt != page.alt:
                errors.append(f"{name}: hreflang {code} is not reciprocal")


def follow(route):
    """The page a visitor of an old route ends up on."""
    target = locate(route)
    if target and "refresh" in pages[target].meta:
        target = resolve(pages[target].meta["refresh"])[0]
    return target


for route, ids in BEFORE["routes"].items():
    target = follow(route)
    if target is None:
        errors.append(f"old route {route} is gone")
        continue
    for i in ids:
        if i not in pages[target].ids:
            errors.append(f"old fragment {route}#{i} is gone")
for f in BEFORE["files"]:
    if f not in files:
        errors.append(f"old file /{f} is gone")

everywhere = {unquote(r).replace(ORIGIN, "") for p in pages.values() for r in p.refs}
for route, old in BEFORE["links"].items():
    for url in old:
        if url not in everywhere and url not in RETIRED:
            errors.append(f"link {url} (from {route}) appears nowhere")

private = re.compile(r"(^|/)(legacy|scripts|tests|vendor/bundle)/|\.(tex|rb|py|scss|liquid)$|(^|/)(README\.md|Gemfile)|banner", re.I)
errors += [f"should not be published: {f}" for f in files if private.search(f)]
leak = re.compile(r"al-folio|Einstein, A|/home/|unsplash|aspiring|aspirante", re.I)
for f in files:
    if f.endswith((".html", ".css", ".js", ".json", ".bib", ".xml", ".txt")) and "vendor" not in f:
        found = leak.search((SITE / f).read_text(encoding="utf-8"))
        if found:
            errors.append(f"{f}: contains {found.group(0)!r}")

print(f"{len(pages)} pages, {links} internal references, {len(BEFORE['routes'])} old routes, "
      f"{len(BEFORE['files'])} old files checked")
for e in sorted(errors):
    print("FAIL", e)
sys.exit(bool(errors))
