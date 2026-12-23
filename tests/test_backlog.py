"""Tests for the backlog tool of plan-roadmap. Standard library and Git only."""

from __future__ import annotations

import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import date
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / ".agents" / "skills" / "plan-roadmap" / "assets" / "backlog.py"
_spec = importlib.util.spec_from_file_location("backlog", TOOL)
backlog = importlib.util.module_from_spec(_spec)
sys.modules["backlog"] = backlog
_spec.loader.exec_module(backlog)

NAMES = ("api", "web")
BODY = """
# A title

## Current Gap

Seen on 2026-12-01.

## Product Value

A figure can be trusted.

## Required Changes

One change.

## Acceptance Criteria

- [{box}] It works.
"""


def git(root: Path, *args: str) -> None:
    settings = ("user.name=t", "user.email=t@example.test", "commit.gpgsign=false")
    options = [part for setting in settings for part in ("-c", setting)]
    subprocess.run(["git", "-C", str(root), *options, *args], check=True, capture_output=True)


def write(root: Path, slug: str, *, box: str = " ", extra: str = "", **fields: str) -> Path:
    meta = {
        "status": "ready",
        "type": "feature",
        "priority": "medium",
        "why": '"Because: it matters"',
        "requested_by": "owner",
        "created": "2026-12-01",
        "effort": "M",
        **fields,
    }
    front = "\n".join(f"{key}: {value}" for key, value in meta.items() if value)
    path = root / "backlog" / f"{slug}.md"
    path.parent.mkdir(exist_ok=True)
    path.write_text(f"---\n{front}\n---\n{BODY.format(box=box)}{extra}", encoding="utf-8")
    return path


class Terminal(io.StringIO):
    def isatty(self) -> bool:
        return True


class Case(unittest.TestCase):
    def setUp(self) -> None:
        self.top = Path(tempfile.mkdtemp()).resolve()
        # Git's files are read-only, which Windows refuses to delete.
        self.addCleanup(shutil.rmtree, self.top, ignore_errors=True)
        self.roots = {name: self.repository(f"acme-{name}") for name in NAMES}
        self.api, self.web = self.roots["api"], self.roots["web"]

    def repository(self, name: str) -> Path:
        root = self.top / name
        root.mkdir()
        git(root, "init", "-q")
        return root

    def items(self) -> list:
        return backlog.load(self.roots)

    def ids(self) -> list[str]:
        return list(backlog.numbers(self.items()))

    def problems(self) -> list[str]:
        return backlog.check(self.items(), self.roots, NAMES)

    def item(self, id: str):
        return backlog.pick(self.items(), id)

    def refused(self, pattern: str):
        return self.assertRaisesRegex(backlog.BacklogError, pattern)


class Order(Case):
    def test_priority_then_trust_then_what_frees_work_then_small(self) -> None:
        write(self.web, "high-feature", priority="high", effort="L")
        write(self.api, "trust", type="trust", effort="L")
        write(self.api, "frees", effort="L")
        write(self.api, "small", effort="S")
        write(self.web, "waits", depends_on="[api/frees]", effort="S", created="2026-12-02")
        self.assertEqual(
            self.ids(), ["web/high-feature", "api/trust", "api/frees", "api/small", "web/waits"]
        )

    def test_what_an_urgent_item_waits_for_comes_first(self) -> None:
        write(self.api, "plain", type="trust", effort="S")
        write(self.api, "base", priority="low")
        write(self.api, "middle", priority="low", depends_on="[api/base]")
        write(self.web, "urgent", priority="high", depends_on="[api/middle]")
        self.assertEqual(self.ids(), ["api/base", "api/middle", "web/urgent", "api/plain"])

    def test_a_new_item_moves_the_others_and_touches_no_file(self) -> None:
        old = write(self.api, "old")
        kept = old.read_text(encoding="utf-8")
        self.assertEqual(self.ids(), ["api/old"])
        write(self.web, "worse", type="trust")
        write(self.web, "later", status="parked", revisit_when="x", effort="")
        self.assertEqual(self.ids(), ["web/worse", "api/old"])
        self.assertEqual(old.read_text(encoding="utf-8"), kept)

    def test_a_placement_wins_and_ends_with_the_item_it_names(self) -> None:
        top = write(self.api, "top", priority="high")
        write(self.api, "mid")
        write(self.web, "a", priority="low", before="web/b")
        write(self.web, "b", priority="low", before="api/top")
        self.assertEqual(self.ids(), ["web/a", "web/b", "api/top", "api/mid"])
        top.unlink()
        self.assertEqual(self.ids()[0], "api/mid")


class Rules(Case):
    def test_check_names_the_broken_rule(self) -> None:
        for fields, problem in (
            ({"status": "open"}, "status: `open` is not one of"),
            ({"why": ""}, "`why` is missing"),
            ({"effort": ""}, "ready needs `effort`"),
            ({"status": "blocked"}, "blocked needs `waiting_on`"),
            ({"status": "parked"}, "parked needs `revisit_when`"),
            ({"waiting_on": "owner"}, "`waiting_on` belongs to a blocked item only"),
            ({"created": "yesterday"}, "is not a YYYY-MM-DD date"),
            ({"colour": "red"}, "unknown field `colour`"),
            ({"requested_by": "nobody"}, "`nobody` is not one of api, web, owner"),
            ({"depends_on": "[api/bad]"}, "depends_on leads back to the item itself"),
            ({"depends_on": "[shop/x]"}, "`shop/x` is not the id of an item"),
        ):
            with self.subTest(problem):
                write(self.api, "bad", **fields)
                self.assertTrue(any(problem in found for found in self.problems()))

    def test_a_closed_dependency_is_told_from_a_misspelt_one(self) -> None:
        shipped = write(self.api, "shipped")
        git(self.api, "add", "-A")
        git(self.api, "commit", "-qm", "x")
        shipped.unlink()
        write(self.web, "after", depends_on="[api/shipped]")
        write(self.web, "typo", depends_on="[api/shiped]")
        self.assertEqual(self.problems(), ["web/typo: depends_on `api/shiped` never existed"])

    def test_high_stays_scarce(self) -> None:
        for n in range(backlog.HIGH_LIMIT):
            write(self.api, f"p{n}", priority="high")
        self.assertEqual(self.problems(), [])
        write(self.web, "one-more", priority="high")
        self.assertIn(f"the limit is {backlog.HIGH_LIMIT}", self.problems()[0])


class Changes(Case):
    def test_set_writes_only_a_change_that_keeps_the_rules(self) -> None:
        path = write(self.api, "x", status="blocked", waiting_on="owner", effort="")
        before = path.read_text(encoding="utf-8")
        for pairs, reason in (
            (["status=ready"], "ready needs `effort`"),
            (["priority=urgent"], "is not one of"),
            (["before=api/x"], "leads back to the item itself"),
            (["before=api/nothing"], "never existed"),
            (["colour=red"], "is not field=value"),
            (["status=in-progress"], "with `start`"),
        ):
            with self.subTest(reason), self.refused(reason):
                backlog.change(self.item("x"), self.items(), self.roots, pairs, NAMES)
            self.assertEqual(path.read_text(encoding="utf-8"), before)

        items = self.items()
        pairs = ["status=ready", "effort=S", "why=It: matters"]
        backlog.change(backlog.pick(items, "x"), items, self.roots, pairs, NAMES)
        self.assertEqual(self.item("x").text("status"), "ready")
        self.assertEqual(self.item("x").text("waiting_on"), "")
        self.assertEqual(self.item("x").text("why"), "It: matters")
        self.assertEqual(self.problems(), [])

    def test_one_agent_takes_an_item_that_is_ready_and_free(self) -> None:
        today = date(2026, 12, 23)
        write(self.api, "one")
        write(self.api, "loose", status="idea")
        write(self.web, "later", depends_on="[api/one]")
        for id, reason in (("api/loose", "is idea"), ("web/later", "waits for api/one")):
            with self.refused(reason):
                backlog.start(self.item(id), self.items(), "feat/x", today)
        backlog.start(self.item("one"), self.items(), "feat/a: b", today)
        self.assertEqual(self.item("one").text("claimed"), "2026-12-23 feat/a: b")
        self.assertEqual(self.problems(), [])
        with self.refused("taken: 2026-12-23"):
            backlog.start(self.item("one"), self.items(), "feat/c", today)

    def test_closing_needs_proof_a_record_and_a_home_for_the_follow_up(self) -> None:
        def close(follow_up: str | None = None) -> None:
            backlog.close(self.item("api/x"), self.items(), self.api, follow_up)

        write(self.api, "x")
        with self.refused("0 of 1"):
            close()
        path = write(self.api, "x", box="x", extra="\n## Consumer Follow-up (web)\n\n- Use it.\n")
        with self.refused("names work for another repository"):
            close()
        with self.refused("no open item web/use-x"):
            close("web/use-x")
        write(self.web, "use-x")
        with self.refused("never committed"):
            close("web/use-x")
        git(self.api, "add", "-A")
        git(self.api, "commit", "-qm", "x")
        close("web/use-x")
        self.assertFalse(path.exists())


class Command(Case):
    """The tool as an agent runs it."""

    def run_in(
        self,
        folder: Path,
        *argv: str,
        config: Path | None = None,
        out: io.StringIO | None = None,
    ) -> tuple[int, str]:
        out, old = out or io.StringIO(), Path.cwd()
        os.chdir(folder)
        try:
            with (
                mock.patch.object(backlog, "CONFIG", config or self.top / "none.json"),
                redirect_stdout(out),
                redirect_stderr(out),
            ):
                code = backlog.main(list(argv))
        finally:
            os.chdir(old)
        return code, out.getvalue()

    def test_one_repository_needs_no_setup_and_its_ids_have_no_prefix(self) -> None:
        words = ("--title", "T", "--why", 'It says "wrong"', "--type", "trust")
        code, out = self.run_in(self.api, "new", "slow-search", *words)
        self.assertEqual(code, 0, out)
        self.assertIn("slow-search is 1 of 1.", out)
        self.assertEqual(self.run_in(self.api, "check"), (0, "backlog: ok, 1 items\n"))
        code, out = self.run_in(self.api, "set", "slow-search", "status=ready", "effort=S")
        self.assertEqual(code, 1)
        self.assertIn("still holds a TODO", out)
        code, out = self.run_in(self.api, "new", "web/x", *words)
        self.assertEqual(code, 1)
        self.assertIn("give the file name alone", out)

    def test_the_index_is_a_table_with_a_blank_for_a_fact_an_item_lacks(self) -> None:
        write(self.api, "a", box="x")
        fields = {"status": "blocked", "waiting_on": "owner", "priority": "high", "effort": ""}
        write(self.api, "a-long-name", **fields)
        table = (
            "#  item         status   priority  type     effort  met  notes\n"
            "1  a-long-name  blocked  high      feature               on owner\n"
            "2  a            ready    medium    feature  M       1/1\n"
        )
        self.assertEqual(self.run_in(self.api, "list"), (0, table))
        reasons = self.run_in(self.api, "list", "--why")[1].splitlines()
        self.assertEqual(reasons[2], "   Because: it matters")
        self.assertEqual(self.run_in(self.api, "list", "--status", "idea"), (0, "Nothing here.\n"))

    def test_a_refused_new_item_leaves_no_file(self) -> None:
        for n in range(backlog.HIGH_LIMIT):
            write(self.api, f"p{n}", priority="high")
        words = ("--title", "T", "--why", "w", "--type", "trust", "--priority", "high")
        code, out = self.run_in(self.api, "new", "more", *words)
        self.assertEqual(code, 1)
        self.assertIn("not logged", out)
        self.assertFalse((self.api / "backlog" / "more.md").exists())

    def test_several_repositories_are_one_queue_from_any_folder(self) -> None:
        config = self.api / "backlog.json"
        folders = {"api": "acme-api", "web": "acme-web", "gone": "acme-gone"}
        config.write_text(json.dumps({"repositories": folders}), encoding="utf-8")
        write(self.api, "a")
        write(self.web, "b", type="trust")
        for folder in (self.top, self.api, self.web):
            code, out = self.run_in(folder, "next", config=config)
            self.assertEqual(code, 0, out)
            self.assertIn("1  web/b  ready", out)
            self.assertIn("not read: gone", out)

    def test_a_repository_given_a_colour_has_its_ids_in_it_on_a_terminal_only(self) -> None:
        config = self.api / "backlog.json"
        folders = {"api": "acme-api", "web": "acme-web"}
        setup = {"repositories": folders, "colors": {"web": "#d2b281"}}
        config.write_text(json.dumps(setup), encoding="utf-8")
        write(self.api, "a")
        write(self.web, "b", type="trust")

        def shown(*argv: str, **env: str) -> str:
            with mock.patch.dict(os.environ, {"NO_COLOR": "", "COLORTERM": "", **env}):
                return self.run_in(self.top, *argv, config=config, out=Terminal())[1]

        exact = shown("list", COLORTERM="truecolor")
        self.assertIn("1  \033[38;2;210;178;129mweb/b\033[0m  ready", exact)
        self.assertIn("2  api/a  ready", exact)
        self.assertIn("1  \033[38;5;180mweb/b\033[0m  ready", shown("list"))
        self.assertNotIn("\033", shown("list", NO_COLOR="1"))
        self.assertNotIn("\033", shown("list", "--json"))
        self.assertNotIn("\033", self.run_in(self.top, "list", config=config)[1])

        for colors in ({"web": "amber"}, {"shop": "#d2b281"}):
            config.write_text(json.dumps({**setup, "colors": colors}), encoding="utf-8")
            code, out = self.run_in(self.top, "list", config=config)
            self.assertEqual(code, 1)
            self.assertIn(f"colors gives `#rrggbb` to a repository, not {next(iter(colors))}", out)

    def test_a_worktree_reads_its_own_copy(self) -> None:
        config = self.api / "backlog.json"
        config.write_text(json.dumps({"repositories": {"web": "acme-web"}}), encoding="utf-8")
        write(self.web, "b")
        git(self.web, "add", "-A")
        git(self.web, "commit", "-qm", "x")
        tree = self.top / "tree"
        git(self.web, "worktree", "add", "-q", str(tree))
        write(tree, "only-here")
        self.assertIn("web/only-here", self.run_in(tree, "list", config=config)[1])
        self.assertNotIn("web/only-here", self.run_in(self.web, "list", config=config)[1])


if __name__ == "__main__":
    unittest.main()
