"""Tests for the site checker of improve-seo. Standard library only, against a local server."""

from __future__ import annotations

import importlib.util
import io
import json
import sys
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / ".agents" / "skills" / "improve-seo" / "assets" / "seo_check.py"
_spec = importlib.util.spec_from_file_location("seo_check", TOOL)
seo_check = importlib.util.module_from_spec(_spec)
sys.modules["seo_check"] = seo_check
_spec.loader.exec_module(seo_check)

HOST = "https://www.example.test"
WORDS = "word " * 60


def page(path: str, *, head: str = "", body: str = "", canonical: str | None = None) -> str:
    target = HOST + path if canonical is None else canonical
    return (
        f'<html lang="en"><head><title>Page {path}</title><meta name="description" content="About {path}">'
        f'<meta name="viewport" content="width=device-width"><link rel="canonical" href="{target}">{head}</head><body><h1>{path}</h1>{WORDS}{body}</body></html>'
    )


def sitemap(*paths: str) -> str:
    return "<urlset>" + "".join(f"<url><loc>{HOST}{path}</loc></url>" for path in paths) + "</urlset>"


def run(routes: dict, limit: int = 100, paths: list[str] | None = None) -> dict:
    """Serve routes (path -> body, or (status, headers, body)) and check them."""

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            entry = routes.get(self.path, (404, {}, "missing"))
            status, headers, body = entry if isinstance(entry, tuple) else (200, {}, entry)
            kind = {"txt": "text/plain", "xml": "text/xml"}.get(self.path.rsplit(".", 1)[-1], "text/html")
            self.send_response(status)
            self.send_header("Content-Type", kind)
            for name, value in headers.items():
                self.send_header(name, value)
            self.end_headers()
            self.wfile.write(body.encode())

        def log_message(self, *args) -> None:
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True).start()
    try:
        return seo_check.Site(f"http://127.0.0.1:{server.server_port}", limit, paths).run()
    finally:
        server.shutdown()
        server.server_close()


def healthy(routes: dict) -> dict:
    return {
        "/": page("/", body='<a href="/a">A</a>'),
        "/a": page("/a", body=f'<a href="{HOST}/">Home</a>'),
        "/robots.txt": f"User-agent: *\nAllow: /\nSitemap: {HOST}/sitemap.xml\n",
        "/sitemap.xml": sitemap("/", "/a"),
        **routes,
    }


class SiteTest(unittest.TestCase):
    def assertFound(self, result: dict, rule: str, words: str, path: str) -> None:
        hits = [row for row in result["findings"] if row[0] == rule and words in row[1] and row[2] == path]
        self.assertTrue(hits, f"no {rule} {words!r} for {path} in {result['findings']}")

    def test_a_healthy_site_with_production_canonicals_has_no_findings(self) -> None:
        result = run(healthy({}))
        self.assertEqual(result["findings"], [])
        self.assertEqual(result["indexable"], 2)

    def test_status_problems(self) -> None:
        routes = healthy({
            "/": page("/", body='<a href="/a">A</a><a href="/old">Old</a><a href="/gone">Gone</a>'),
            "/old": (301, {"Location": "/older"}, ""),
            "/older": (302, {"Location": "/a"}, ""),
            seo_check.MISSING_PATH: page("/"),
        })
        result = run(routes)
        self.assertFound(result, "SEO3", "status 404", "/gone")
        self.assertFound(result, "SEO3", "another redirect", "/old")
        self.assertFound(result, "SEO3", "temporary", "/older")
        self.assertFound(result, "SEO3", "does not return 404", seo_check.MISSING_PATH)

    def test_a_missing_page_may_redirect_before_its_404(self) -> None:
        routes = healthy({seo_check.MISSING_PATH: (302, {"Location": "/en/missing"}, "")})
        self.assertEqual(run(routes)["findings"], [])

    def test_a_start_page_that_moved_to_another_host_is_an_error(self) -> None:
        with self.assertRaisesRegex(SystemExit, "redirects to https://other.test/"):
            run({"/": (301, {"Location": "https://other.test/"}, "")})

    def test_noindex_in_a_header_or_a_tag_against_sitemap_and_robots(self) -> None:
        routes = healthy({
            "/a": (200, {"X-Robots-Tag": "noindex"}, page("/a")),
            "/b": page("/b", head='<meta name="robots" content="noindex, follow">'),
            "/": page("/", body='<a href="/a">A</a><a href="/b">B</a>'),
            "/robots.txt": f"User-agent: *\nDisallow: /b\nSitemap: {HOST}/sitemap.xml\n",
        })
        result = run(routes)
        self.assertFound(result, "SEO6", "noindex", "/a")
        self.assertFound(result, "SEO2", "cannot be seen", "/b")
        self.assertEqual(result["indexable"], 1)

    def test_canonical_problems(self) -> None:
        routes = healthy({
            "/": page("/", body='<a href="/a">A</a><a href="/b">B</a><a href="/c">C</a>'),
            "/a": page("/a", canonical=HOST + "/"),
            "/b": page("/b", canonical="/b"),
            "/c": page("/c", canonical=HOST + "/c", head=f'<link rel="canonical" href="{HOST}/">'),
        })
        result = run(routes)
        self.assertFound(result, "SEO5", "home page", "/a")
        self.assertFound(result, "SEO6", "another URL", "/a")
        self.assertEqual(result["indexable"], 3)
        self.assertFound(result, "SEO5", "not an absolute", "/b")
        self.assertFound(result, "SEO5", "more than one", "/c")

    def test_page_content_that_only_a_script_would_add(self) -> None:
        shell = '<html><head><title>App</title></head><body><div id="root"></div><script>var words = 1</script></body></html>'
        result = run(healthy({"/a": shell}))
        for rule, words in (("SEO4", "fewer"), ("SEO5", "no canonical"), ("SEO8", "no h1"), ("SEO12", "lang")):
            self.assertFound(result, rule, words, "/a")

    def test_an_orphan_is_reported_only_when_the_whole_site_was_read(self) -> None:
        routes = healthy({"/z": page("/z"), "/sitemap.xml": sitemap("/", "/a", "/z")})
        self.assertFound(run(routes), "SEO7", "no internal link", "/z")
        short = run(routes, limit=2)
        self.assertTrue(short["stopped_early"])
        self.assertEqual([row for row in short["findings"] if row[0] == "SEO7"], [])

    def test_repeated_titles_broken_data_and_one_way_languages(self) -> None:
        both = f'<link rel="alternate" hreflang="en" href="{HOST}/"><link rel="alternate" hreflang="de" href="{HOST}/a">'
        routes = healthy({
            "/": page("/", head=both, body='<a href="/a">A</a>'),
            "/a": page("/a", head='<script type="application/ld+json">{"a": }</script>').replace("Page /a", "Page /"),
        })
        result = run(routes)
        self.assertFound(result, "SEO8", "title is used", "/a")
        self.assertFound(result, "SEO11", "does not parse", "/a")
        self.assertFound(result, "SEO12", "not returned", "/")

    def test_a_route_that_no_link_reaches_is_read_from_the_route_list(self) -> None:
        routes = healthy({
            "/b": page("/b", canonical=HOST + "/").replace("<title>Page /b</title>", ""),
            "/robots.txt": f"User-agent: *\nDisallow: /b\nSitemap: {HOST}/sitemap.xml\n",
        })
        self.assertNotIn("/b", run(routes)["paths"])
        result = run(routes, paths=["/b", "/typo"])
        self.assertFound(result, "SEO7", "no internal link", "/b")
        self.assertFound(result, "SEO14", "blocks Googlebot", "/b")
        self.assertFound(result, "SEO5", "home page", "/b")
        self.assertFound(result, "SEO8", "no title", "/b")
        self.assertFound(result, "SEO3", "route list has a status 404", "/typo")
        self.assertEqual(result["indexable"], 2)

    def test_compare_keeps_newly_reached_pages_apart(self) -> None:
        old = {"paths": ["/"], "findings": [["SEO8", "no title", "/"]]}
        new = {
            "site": "x", "read": 2, "indexable": 2, "stopped_early": False, "crawlers": {},
            "paths": ["/", "/a"], "findings": [["SEO8", "no h1", "/"], ["SEO8", "no title", "/a"]],
        }
        with tempfile.TemporaryDirectory() as folder:
            earlier = Path(folder) / "old.json"
            earlier.write_text(json.dumps(old), encoding="utf-8")
            argv = ["seo_check.py", "http://x.test", "--compare", str(earlier)]
            out = io.StringIO()
            with mock.patch.object(sys, "argv", argv), mock.patch.object(seo_check.Site, "run", lambda _: new):
                with redirect_stdout(out):
                    seo_check.main()
        gone, rest = out.getvalue().split("Gone\n")[1].split("New\n")
        added, first = rest.split("On pages the earlier run did not reach\n")
        self.assertIn("no title: /\n", gone)
        self.assertIn("no h1: /\n", added)
        self.assertIn("no title: /a\n", first)

    def test_no_request_leaves_the_named_host(self) -> None:
        routes = healthy({"/sitemap.xml": "<urlset><url><loc>https://other.test/x</loc></url></urlset>"})
        result = run(routes)
        self.assertFound(result, "SEO6", "another host", "https://other.test/x")
        self.assertEqual(result["read"], 2)


class RobotsTest(unittest.TestCase):
    def test_the_longest_rule_wins_and_a_named_group_replaces_the_general_one(self) -> None:
        groups, sitemaps = seo_check.parse_robots(
            "User-agent: *\nDisallow: /shop\nAllow: /shop/open\nDisallow: /*.pdf$\n\n"
            "User-agent: GPTBot\nUser-agent: ClaudeBot\nDisallow: / # no training\n\n"
            "Sitemap: https://example.test/s.xml\n"
        )
        self.assertFalse(seo_check.allowed(groups, "Googlebot", "/shop/x"))
        self.assertTrue(seo_check.allowed(groups, "Googlebot", "/shop/open/x"))
        self.assertFalse(seo_check.allowed(groups, "Googlebot", "/a.pdf"))
        self.assertTrue(seo_check.allowed(groups, "Googlebot", "/a.pdf?x=1"))
        self.assertFalse(seo_check.allowed(groups, "ClaudeBot", "/"))
        self.assertTrue(seo_check.allowed(groups, "OAI-SearchBot", "/"))
        self.assertEqual(sitemaps, ["https://example.test/s.xml"])


if __name__ == "__main__":
    unittest.main()
