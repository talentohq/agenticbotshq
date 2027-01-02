#!/usr/bin/env python3
"""Check internal links, assets, hreflang, and language-switcher URLs."""
from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse

ROOT = Path(__file__).resolve().parents[1] / "public"
ORIGIN_HOSTS = {"agenticbotshq.com", "www.agenticbotshq.com"}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.assets = []
        self.hreflang = []
        self.canonical = None
        self.lang_switch = []
        self._in_langs = False
        self._langs_depth = 0

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "ul" and "langs" in data.get("class", "").split():
            self._in_langs = True
            self._langs_depth = 1
        elif self._in_langs:
            self._langs_depth += 1
        if tag == "a" and "href" in data:
            href = data["href"]
            self.links.append(href)
            if self._in_langs:
                self.lang_switch.append(href)
        if tag in {"img", "script"} and data.get("src"):
            self.assets.append(data["src"])
        if tag == "link":
            href = data.get("href")
            rel = data.get("rel", "")
            if href and ("stylesheet" in rel or "icon" in rel or "apple-touch-icon" in rel or "alternate" in rel):
                if href.startswith("/") or href.startswith("http"):
                    self.assets.append(href)
            if "alternate" in rel and data.get("hreflang"):
                self.hreflang.append((data["hreflang"], href))
            if "canonical" in rel:
                self.canonical = href
        if tag == "meta" and data.get("property") in {"og:image"} and data.get("content"):
            self.assets.append(data["content"])
        if tag == "meta" and data.get("name") == "twitter:image" and data.get("content"):
            self.assets.append(data["content"])

    def handle_endtag(self, tag):
        if self._in_langs:
            self._langs_depth -= 1
            if self._langs_depth <= 0:
                self._in_langs = False


def local_path(url: str, page: Path) -> Path | None:
    if url.startswith(("mailto:", "tel:", "#", "javascript:")):
        return None
    parsed = urlparse(url)
    if parsed.scheme in {"http", "https"}:
        if parsed.netloc not in ORIGIN_HOSTS and parsed.netloc not in {"", "127.0.0.1"}:
            return None
        path = parsed.path or "/"
    elif url.startswith("/"):
        path = parsed.path if parsed.scheme else url.split("#")[0].split("?")[0]
        path = urlparse(url).path or "/"
    else:
        joined = urljoin("/" + str(page.relative_to(ROOT)).replace("index.html", ""), url)
        path = urlparse(joined).path
    if path.endswith("/"):
        candidate = ROOT / path.lstrip("/") / "index.html"
        return candidate
    direct = ROOT / path.lstrip("/")
    if direct.is_file():
        return direct
    index = ROOT / path.lstrip("/") / "index.html"
    if index.is_file():
        return index
    return direct


def main() -> int:
    errors = []
    pages = sorted(ROOT.rglob("*.html"))
    known = set()
    for page in pages:
        rel = "/" + str(page.relative_to(ROOT)).replace("index.html", "")
        known.add(rel if rel.endswith("/") else rel + "/")
        known.add("/" + str(page.relative_to(ROOT)))

    for page in pages:
        parser = PageParser()
        parser.feed(page.read_text(encoding="utf-8"))
        rel = page.relative_to(ROOT)
        for href in parser.links + parser.assets:
            target = local_path(href, page)
            if target is None:
                continue
            if not target.exists():
                errors.append(f"{rel}: missing {href} -> {target}")
        langs = {code for code, _ in parser.hreflang}
        if page.name == "index.html" and "privacy" not in str(rel) and "terms" not in str(rel) and "support" not in str(rel) and "security" not in str(rel) and "setup" not in str(rel):
            needed = {"en", "es", "de", "fr", "it", "x-default"}
            if langs and langs != needed and langs != {"en", "x-default"}:
                # localized marketing pages should have all 6
                if not langs.issuperset(needed):
                    errors.append(f"{rel}: hreflang set {sorted(langs)}")
        for href in parser.lang_switch:
            target = local_path(href, page)
            if target is None or not target.exists():
                errors.append(f"{rel}: language switcher missing {href}")
        if parser.canonical:
            target = local_path(parser.canonical, page)
            if target is None or not target.exists():
                errors.append(f"{rel}: canonical missing {parser.canonical}")
        html = page.read_text(encoding="utf-8")
        blocks = re.findall(
            r'<script type="application/ld\+json">(.*?)</script>',
            html,
            flags=re.S,
        )
        marketing = (
            page.name == "index.html"
            and "privacy" not in str(rel)
            and "terms" not in str(rel)
            and "support" not in str(rel)
            and "security" not in str(rel)
            and "setup" not in str(rel)
        )
        if marketing:
            if not blocks:
                errors.append(f"{rel}: missing JSON-LD")
            for block in blocks:
                try:
                    data = json.loads(block)
                except json.JSONDecodeError as exc:
                    errors.append(f"{rel}: JSON-LD parse error {exc}")
                    continue
                graph = data.get("@graph", [data])
                types = {item.get("@type") for item in graph}
                if "SoftwareApplication" not in types or "FAQPage" not in types:
                    errors.append(f"{rel}: JSON-LD missing SoftwareApplication or FAQPage")
                faq = next((item for item in graph if item.get("@type") == "FAQPage"), None)
                if faq:
                    for entity in faq.get("mainEntity", []):
                        question = entity.get("name", "")
                        answer = entity.get("acceptedAnswer", {}).get("text", "")
                        if question not in html or answer not in html:
                            errors.append(f"{rel}: FAQ schema text missing from page: {question}")

    # required new files
    required = []
    for lang, prefix in [("en", ""), ("es", "es/"), ("de", "de/"), ("fr", "fr/"), ("it", "it/")]:
        for slug in ["crm", "invoicing", "expenses", "quotes", "projects", "booking", "documents", "time-tracking", "guide"]:
            required.append(ROOT / prefix / slug / "index.html")
    for path in required:
        if not path.exists():
            errors.append(f"missing required page {path.relative_to(ROOT)}")
    for name in ("llms.txt", "llms-full.txt", "setup.md", "robots.txt", "sitemap.xml"):
        if not (ROOT / name).is_file():
            errors.append(f"missing required file {name}")

    if errors:
        print("\n".join(errors))
        print(f"{len(errors)} problems")
        return 1
    print(f"OK: {len(pages)} HTML pages, links, assets, hreflang, and language switchers")
    return 0


if __name__ == "__main__":
    sys.exit(main())
