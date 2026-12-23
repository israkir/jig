#!/usr/bin/env python3
"""Read a site the way a crawler without JavaScript does, and list what breaks the search standard.

    python3 seo_check.py http://localhost:3000 --json after.json --compare before.json

It sends only GET requests, only to the host you name. Links to the production host found in
canonicals and sitemaps are read from the host you name, so a local build can be checked.
It finds pages by links and the sitemap. Pass the project's own route list with --paths, one path a
line, to find the pages that neither one reaches. It cannot judge content, demand, or ranking.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

AGENT = "Mozilla/5.0 (compatible; seo-check/1.0)"
MAX_BYTES = 5_000_000
THIN_WORDS = 50
SEARCH_BOTS = ("Googlebot", "Bingbot", "OAI-SearchBot", "Claude-SearchBot", "PerplexityBot")
OTHER_BOTS = ("GPTBot", "ClaudeBot", "Google-Extended", "ChatGPT-User", "Claude-User", "Perplexity-User")
MISSING_PATH = "/seo-check-page-that-does-not-exist"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


OPENER = build_opener(NoRedirect)


def fetch(url: str) -> dict:
    """One GET without following redirects. status 0 means no answer."""
    try:
        reply = OPENER.open(Request(url, headers={"User-Agent": AGENT}), timeout=15)
    except HTTPError as error:
        reply = error
    except (URLError, OSError, ValueError) as error:
        return {"status": 0, "error": str(error), "type": "", "robots": "", "location": "", "text": ""}
    with reply:
        kind = reply.headers.get("Content-Type", "")
        try:
            raw = reply.read(MAX_BYTES) if re.search(r"html|xml|text/plain", kind) else b""
        except OSError as error:
            return {"status": 0, "error": str(error), "type": "", "robots": "", "location": "", "text": ""}
        charset = reply.headers.get_content_charset() or "utf-8"
        try:
            text = raw.decode(charset, "replace")
        except LookupError:
            text = raw.decode("utf-8", "replace")
        return {
            "status": reply.status if hasattr(reply, "status") else reply.code,
            "type": kind,
            "robots": ",".join(reply.headers.get_all("X-Robots-Tag") or []),
            "location": reply.headers.get("Location", ""),
            "text": text,
        }


class Page(HTMLParser):
    def __init__(self, text: str) -> None:
        super().__init__(convert_charrefs=True)
        self.titles: list[str] = []
        self.description = ""
        self.viewport = False
        self.robots: list[str] = []
        self.canonicals: list[str] = []
        self.hreflang: list[tuple[str, str]] = []
        self.links: list[str] = []
        self.h1 = 0
        self.lang = ""
        self.no_alt = 0
        self.jsonld: list[str] = []
        self.words = 0
        self._inside = ""
        self._svg = 0
        self.feed(text)
        self.close()

    def handle_starttag(self, tag: str, attrs: list) -> None:
        a = {key: value or "" for key, value in attrs}
        if tag == "svg":
            self._svg += 1
        elif tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "title" and not self._svg:
            self._inside = "title"
            self.titles.append("")
        elif tag in ("script", "style", "template", "noscript"):
            is_data = a.get("type", "").lower() == "application/ld+json"
            self._inside = "jsonld" if is_data else tag
            if is_data:
                self.jsonld.append("")
        elif tag == "meta":
            name = a.get("name", "").lower()
            if name == "description":
                self.description = a.get("content", "").strip()
            elif name == "viewport":
                self.viewport = True
            elif name in ("robots", "googlebot"):
                self.robots.append(a.get("content", ""))
        elif tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonicals.append(a.get("href", "").strip())
            elif "alternate" in rel and a.get("hreflang"):
                self.hreflang.append((a["hreflang"].lower(), a.get("href", "").strip()))
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"].strip())
        elif tag == "h1":
            self.h1 += 1
        elif tag == "img" and "alt" not in a:
            self.no_alt += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "svg":
            self._svg = max(0, self._svg - 1)
        elif tag in ("title", "script", "style", "template", "noscript"):
            self._inside = ""

    def handle_data(self, data: str) -> None:
        if self._inside == "title":
            self.titles[-1] += data
        elif self._inside == "jsonld":
            self.jsonld[-1] += data
        elif not self._inside:
            self.words += len(data.split())


def is_noindex(values: list[str]) -> bool:
    words = {part.split(":")[-1].strip().lower() for value in values for part in value.split(",")}
    return bool(words & {"noindex", "none"})


def parse_robots(text: str) -> tuple[dict[str, list[tuple[bool, str]]], list[str]]:
    """Agent -> its (allow, path) rules, and the sitemap URLs."""
    groups: dict[str, list[tuple[bool, str]]] = {}
    sitemaps: list[str] = []
    agents: list[str] = []
    open_group = False
    for line in text.splitlines():
        key, _, value = line.split("#", 1)[0].partition(":")
        key, value = key.strip().lower(), value.strip()
        if key == "sitemap" and value:
            sitemaps.append(value)
        elif key == "user-agent":
            if not open_group:
                agents = []
            open_group = True
            agents.append(value.lower())
            groups.setdefault(value.lower(), [])
        elif key in ("allow", "disallow"):
            open_group = False
            if value:
                for agent in agents:
                    groups[agent].append((key == "allow", value))
    return groups, sitemaps


def allowed(groups: dict, bot: str, path: str) -> bool:
    """The longest matching rule wins, and allow wins a tie (RFC 9309)."""
    best = (-1, True)
    for allow, rule in groups.get(bot.lower(), groups.get("*", [])):
        ends = rule.endswith("$")
        pattern = ".*".join(re.escape(part) for part in rule.rstrip("$").split("*"))
        if re.match(pattern + ("$" if ends else ""), path):
            best = max(best, (len(rule), allow))
    return best[1]


class Site:
    def __init__(self, start: str, limit: int, paths: list[str] | None = None) -> None:
        parts = urlsplit(start)
        self.origin = f"{parts.scheme}://{parts.netloc}"
        self.hosts = {parts.netloc.lower()}
        self.start = self.path_of(start) or "/"
        self.limit = limit
        self.given = {path for path in map(self.path_of, paths or []) if path}
        self.replies: dict[str, dict] = {}
        self.pages: dict[str, Page] = {}
        self.linked_from: dict[str, set[str]] = defaultdict(set)
        self.in_sitemap: set[str] = set()
        self.sitemap_found = False
        self.truncated = False
        self.findings: set[tuple[str, str, str]] = set()

    def path_of(self, url: str, base: str = "/") -> str | None:
        """The path and query on this site, or None for another site or another kind of link."""
        try:
            parts = urlsplit(urljoin(self.origin + base, url))
        except ValueError:
            return None
        if parts.scheme not in ("http", "https") or parts.netloc.lower() not in self.hosts:
            return None
        path = quote(unquote(parts.path or "/"), safe="/~!$&'()*+,;=:@-._")
        return path + (f"?{parts.query}" if parts.query else "")

    def add(self, rule: str, problem: str, path: str = "") -> None:
        self.findings.add((rule, problem, path))

    def read_sitemaps(self, declared: list[str]) -> None:
        queue, seen = list(declared) or ["/sitemap.xml"], set()
        while queue and len(seen) < 50:
            url = queue.pop(0)
            path = self.path_of(url)
            if path is None or path in seen:
                if path is None:
                    self.add("SEO6", "sitemap on another host, not read", url)
                continue
            seen.add(path)
            reply = fetch(self.origin + path)
            locs = [unescape(loc) for loc in re.findall(r"<loc>\s*(.*?)\s*</loc>", reply["text"], re.S)]
            if reply["status"] != 200 or not locs:
                self.add("SEO6", "sitemap missing, empty, or compressed", path)
                continue
            self.sitemap_found = True
            if "<sitemapindex" in reply["text"]:
                queue.extend(locs)
                continue
            for loc in locs:
                page = self.path_of(loc)
                if page is None:
                    self.add("SEO6", "sitemap lists another host", loc)
                else:
                    self.in_sitemap.add(page)

    def crawl(self) -> None:
        queue = [self.start, *sorted((self.in_sitemap | self.given) - {self.start})]
        known = set(queue)
        with ThreadPoolExecutor(max_workers=4) as pool:
            while queue and len(self.replies) < self.limit:
                room = self.limit - len(self.replies)
                batch, queue = queue[: min(room, 20)], queue[min(room, 20):]
                for path, reply in zip(batch, pool.map(lambda p: fetch(self.origin + p), batch)):
                    self.replies[path] = reply
                    found = []
                    if 300 <= reply["status"] < 400:
                        found = [reply["location"]]
                    elif reply["status"] == 200 and "html" in reply["type"]:
                        page = self.pages[path] = Page(reply["text"])
                        found = page.links
                    reply["text"] = ""
                    for url in found:
                        target = self.path_of(url, path)
                        if target is None:
                            continue
                        if reply["status"] == 200 and target != path:
                            self.linked_from[target].add(path)
                        if target not in known:
                            known.add(target)
                            queue.append(target)
        self.truncated = bool(queue)

    def final_status(self, path: str) -> int:
        """The status after at most five redirects on this site."""
        for _ in range(6):
            reply = fetch(self.origin + path)
            target = self.path_of(reply["location"], path) if 300 <= reply["status"] < 400 else None
            if target is None:
                break
            path = target
        return reply["status"]

    def noindex(self, path: str) -> bool:
        return is_noindex([self.replies[path]["robots"], *self.pages[path].robots])

    def canonical(self, path: str) -> str | None:
        found = self.pages[path].canonicals
        return self.path_of(found[0], path) if found and found[0] else None

    def check(self, groups: dict) -> None:
        for path, reply in self.replies.items():
            status = reply["status"]
            if status == 200:
                continue
            what = f"redirect ({status})" if 300 <= status < 400 else f"status {status}"
            if path in self.in_sitemap:
                self.add("SEO6", f"sitemap lists a {what}", path)
            if path in self.given:
                self.add("SEO3", f"route list has a {what}", path)
            if self.linked_from[path]:
                self.add("SEO3", f"internal link to a {what}", path)
            if 300 <= status < 400:
                target = self.path_of(reply["location"], path)
                if target in self.replies and 300 <= self.replies[target]["status"] < 400:
                    self.add("SEO3", "redirect leads to another redirect", path)
                if status in (302, 303, 307):
                    self.add("SEO3", "temporary redirect, wrong if the move is permanent", path)
        if self.final_status(MISSING_PATH) not in (404, 410):
            self.add("SEO3", "a page that does not exist does not return 404", MISSING_PATH)

        titles, descriptions = defaultdict(list), defaultdict(list)
        for path, page in self.pages.items():
            hidden = self.noindex(path)
            blocked = [bot for bot in SEARCH_BOTS if not allowed(groups, bot, path)]
            if hidden:
                if "Googlebot" in blocked:
                    self.add("SEO2", "noindex cannot be seen, robots.txt blocks the page", path)
                if path in self.in_sitemap:
                    self.add("SEO6", "sitemap lists a noindex page", path)
                continue
            canonical = self.canonical(path)
            if len(page.canonicals) > 1:
                self.add("SEO5", "more than one canonical", path)
            if not page.canonicals:
                self.add("SEO5", "no canonical", path)
            elif not re.match(r"https?://", page.canonicals[0]):
                self.add("SEO5", "canonical is not an absolute URL", path)
            if canonical and canonical != path:
                if path in self.in_sitemap:
                    self.add("SEO6", "sitemap lists a page whose canonical is another URL", path)
                if canonical in self.replies and self.replies[canonical]["status"] != 200:
                    self.add("SEO5", "canonical points to a URL that does not return 200", path)
                elif canonical in self.pages and self.noindex(canonical):
                    self.add("SEO5", "canonical points to a noindex page", path)
                elif canonical == "/":
                    self.add("SEO5", "canonical points to the home page", path)
                else:
                    continue  # A deliberate duplicate. The canonical page carries the rest.
            for bot in blocked:
                self.add("SEO14", f"robots.txt blocks {bot}", path)
            title = " ".join(page.titles[0].split()) if page.titles else ""
            if title:
                titles[title].append(path)
            else:
                self.add("SEO8", "no title", path)
            if page.description:
                descriptions[page.description].append(path)
            else:
                self.add("SEO8", "no description", path)
            if page.h1 != 1:
                self.add("SEO8", "no h1" if page.h1 == 0 else "more than one h1", path)
            if page.words < THIN_WORDS:
                self.add("SEO4", f"fewer than {THIN_WORDS} words in the HTML; see if a script adds the rest", path)
            if page.no_alt:
                self.add("SEO15", "image without an alt attribute", path)
            if not page.viewport:
                self.add("SEO16", "no viewport tag for phones", path)
            if not page.lang:
                self.add("SEO12", "html has no lang", path)
            for block in page.jsonld:
                try:
                    json.loads(block)
                except ValueError:
                    self.add("SEO11", "structured data does not parse", path)
            self.check_languages(path, page)
            # The rest of the site is unknown when the crawl stopped early.
            if not self.truncated:
                if self.sitemap_found and path not in self.in_sitemap and canonical in (None, path):
                    self.add("SEO6", "indexable page is not in the sitemap", path)
                if path != self.start and not self.linked_from[path]:
                    self.add("SEO7", "no internal link leads to this page", path)
        for name, groups_of in (("title", titles), ("description", descriptions)):
            for paths in groups_of.values():
                for path in paths if len(paths) > 1 else ():
                    self.add("SEO8", f"{name} is used by more than one page", path)

    def check_languages(self, path: str, page: Page) -> None:
        if not page.hreflang:
            return
        targets = {self.path_of(url, path) for _, url in page.hreflang}
        if path not in targets:
            self.add("SEO12", "hreflang does not list the page itself", path)
        for target in targets - {path, None}:
            other = self.pages.get(target)
            if other and path not in {self.path_of(url, target) for _, url in other.hreflang}:
                self.add("SEO12", "hreflang is not returned by the other page", path)

    def run(self) -> dict:
        first = fetch(self.origin + self.start)
        if first["status"] == 0:
            raise SystemExit(f"error: no answer from {self.origin}: {first['error']}")
        if 300 <= first["status"] < 400 and self.path_of(first["location"], self.start) is None:
            raise SystemExit(f"error: {self.origin} redirects to {first['location']}. Check that address instead.")
        if first["status"] == 200:
            for url in Page(first["text"]).canonicals[:1]:
                host = urlsplit(url).netloc.lower()
                if host:
                    self.hosts.add(host)
        robots = fetch(self.origin + "/robots.txt")
        is_text = robots["status"] == 200 and "html" not in robots["type"]
        groups, declared = parse_robots(robots["text"] if is_text else "")
        if not is_text:
            self.add("SEO14", "no robots.txt, so every crawler is allowed", "/robots.txt")
        elif not declared:
            self.add("SEO6", "robots.txt does not name a sitemap", "/robots.txt")
        self.read_sitemaps(declared)
        self.crawl()
        self.check(groups)
        return {
            "site": self.origin,
            "read": len(self.replies),
            "html_pages": len(self.pages),
            "indexable": sum(
                not self.noindex(path)
                and allowed(groups, "Googlebot", path)
                and self.canonical(path) in (None, path)
                for path in self.pages
            ),
            "paths": sorted(self.replies),
            "stopped_early": self.truncated,
            "crawlers": {bot: allowed(groups, bot, self.start) for bot in SEARCH_BOTS + OTHER_BOTS},
            "findings": [list(row) for row in sorted(self.findings)],
        }


def print_rows(rows: list, examples: int) -> None:
    grouped = defaultdict(list)
    for rule, problem, path in rows:
        grouped[(int(rule[3:]), rule, problem)].append(path)
    for (_, rule, problem), paths in sorted(grouped.items()):
        more = f" and {len(paths) - examples} more" if len(paths) > examples else ""
        print(f"  {rule:6}{len(paths):4}  {problem}: {', '.join(paths[:examples])}{more}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("url")
    parser.add_argument("--max", type=int, default=200, help="stop after this many URLs (default 200)")
    parser.add_argument("--paths", type=Path, help="a file of paths that should exist, one a line")
    parser.add_argument("--json", type=Path, help="write the full result here")
    parser.add_argument("--compare", type=Path, help="an earlier --json file; prints what is fixed and new")
    args = parser.parse_args()
    if not re.match(r"https?://[^/]+", args.url):
        parser.error("give a full URL, such as http://localhost:3000")
    old = json.loads(args.compare.read_text(encoding="utf-8")) if args.compare else None
    paths = args.paths.read_text(encoding="utf-8").split() if args.paths else []
    result = Site(args.url, args.max, paths).run()
    if args.json:
        args.json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"{result['site']}: {result['read']} URLs read, {result['indexable']} pages Google may index")
    if result["stopped_early"]:
        print(f"Stopped at --max {args.max}. Orphan and missing-from-sitemap checks were skipped.")
    blocked = [bot for bot, ok in result["crawlers"].items() if not ok]
    print(f"Blocked by robots.txt at the start page: {', '.join(blocked) or 'none'}")
    print(f"{len(result['findings'])} findings")
    print_rows(result["findings"], 3)
    if old:
        before, after = ({tuple(row) for row in side["findings"]} for side in (old, result))
        print(f"\nSince {args.compare}: {len(before - after)} gone, {len(after - before)} new")
        read_before, new = set(old["paths"]), after - before
        first_read = {row for row in new if row[2] in result["paths"] and row[2] not in read_before}
        for label, rows in (
            ("Gone", before - after),
            ("New", new - first_read),
            ("On pages the earlier run did not reach", first_read),
        ):
            if rows:
                print(label)
                print_rows(sorted(rows), 3)


if __name__ == "__main__":
    sys.exit(main())
