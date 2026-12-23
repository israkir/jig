"""Tests for bin/jig. Standard library only."""

from __future__ import annotations

import importlib.machinery
import importlib.util
import io
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
_loader = importlib.machinery.SourceFileLoader("jig", str(ROOT / "bin" / "jig"))
_spec = importlib.util.spec_from_loader("jig", _loader)
jig = importlib.util.module_from_spec(_spec)
sys.modules["jig"] = jig
_loader.exec_module(jig)

def _can_symlink() -> bool:
    with tempfile.TemporaryDirectory() as tmp:
        try:
            os.symlink(tmp, os.path.join(tmp, "probe"))
        except (OSError, NotImplementedError):
            return False
    return True


SYMLINKS = _can_symlink()


def run(*argv: str) -> tuple[int, str]:
    out = io.StringIO()
    code = 0
    with redirect_stdout(out), redirect_stderr(io.StringIO()):
        try:
            jig.main(list(argv))
        except SystemExit as exc:
            code = exc.code if isinstance(exc.code, int) else 1
    return code, out.getvalue()


class Frontmatter(unittest.TestCase):
    def test_parses_nested_metadata(self):
        meta, body = jig.parse_frontmatter(
            '---\nname: x\nmetadata:\n  version: "1.0.0"\n---\n# Body\n'
        )
        self.assertEqual(meta["name"], "x")
        self.assertEqual(meta["metadata"]["version"], "1.0.0")
        self.assertTrue(body.startswith("# Body"))

    def test_rejects_missing_frontmatter(self):
        with self.assertRaises(ValueError):
            jig.parse_frontmatter("# no frontmatter")

    def test_rejects_values_a_strict_parser_rejects(self):
        # Guards: an unquoted colon passes here and the installer skips the skill.
        for value in ("Audits an API: routes", "Adds a skill #1", "[x]"):
            with self.assertRaises(ValueError):
                jig.parse_frontmatter(f"---\ndescription: {value}\n---\n")
        meta, _ = jig.parse_frontmatter('---\ndescription: "Audits an API: routes"\n---\n')
        self.assertEqual(meta["description"], "Audits an API: routes")

    def test_rejects_unterminated(self):
        with self.assertRaises(ValueError):
            jig.parse_frontmatter("---\nname: x\n")


class Catalog(unittest.TestCase):
    def test_repo_is_valid(self):
        code, out = run("check")
        self.assertEqual(code, 0, out)

    def test_validate_flags_bad_description(self):
        skill = next(s for s in jig.require_skills() if s.name == "new-project")
        bad = jig.Skill(
            name=skill.name,
            description="Scaffold things",
            directory=skill.directory,
            skill_md=skill.skill_md,
            meta=skill.meta,
            body=skill.body,
        )
        errors = jig.validate_skill(bad)
        self.assertTrue(any("third-person" in e for e in errors))
        self.assertTrue(any("Use when" in e for e in errors))

    def test_validate_flags_broken_sibling_cite(self):
        skill = next(s for s in jig.require_skills() if s.name == "integrate-service")
        bad = jig.Skill(
            name=skill.name,
            description=skill.description,
            directory=skill.directory,
            skill_md=skill.skill_md,
            meta=skill.meta,
            body=skill.body + "\nSee `../no-such-skill/references/x.md`.\n",
        )
        errors = jig.validate_sibling_cites(bad)
        self.assertTrue(any("no-such-skill" in e for e in errors))

    def test_list_json(self):
        code, out = run("list", "--json")
        self.assertEqual(code, 0)
        self.assertIn('"name": "new-project"', out)


@unittest.skipUnless(SYMLINKS, "symlinks unavailable")
class Linking(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name) / "home"
        self.project = Path(self.tmp.name) / "app"
        self.home.mkdir()
        self.project.mkdir()
        original = jig.Path.home
        jig.Path.home = staticmethod(lambda: self.home)
        self.addCleanup(setattr, jig.Path, "home", original)
        self.skills = [s for s in jig.require_skills() if s.distributed]

    def skill_at(self, directory: Path) -> Path:
        directory.mkdir(parents=True)
        (directory / "SKILL.md").write_text("x", encoding="utf-8")
        return directory

    def test_link_is_idempotent_and_healthy(self):
        self.assertEqual(run("link")[0], 0)
        _, second = run("link")
        self.assertFalse([line for line in second.splitlines() if line.startswith("linked")])
        self.assertEqual(run("doctor")[0], 0)
        for skill in self.skills:
            for folder in (".agents", ".claude"):
                self.assertTrue((self.home / folder / "skills" / skill.name / "SKILL.md").is_file())
        self.assertFalse((self.home / ".agents" / "skills" / "new-skill").exists())

    def test_dry_run_writes_nothing(self):
        run("link", "--dry-run")
        self.assertFalse((self.home / ".agents").exists())

    def test_doctor_flags_removed_link_and_link_heals(self):
        run("link")
        name = self.skills[0].name
        (self.home / ".agents" / "skills" / name).unlink()
        code, out = run("doctor")
        self.assertEqual(code, 1)
        self.assertIn(name, out)
        run("link")
        self.assertEqual(run("doctor")[0], 0)

    def test_link_clears_a_skill_deleted_from_the_checkout(self):
        # Guards: a retired skill stays behind as a dead link after a pull.
        run("link")
        agents = self.home / ".agents" / "skills"
        mine = self.skill_at(agents / "mine")
        dead = agents / "retired-skill"
        dead.symlink_to(jig.SKILLS_DIR / "retired-skill", target_is_directory=True)
        code, out = run("doctor")
        self.assertEqual(code, 1)
        self.assertIn("retired-skill", out)
        self.assertEqual(run("link")[0], 0)
        self.assertFalse(dead.is_symlink())
        self.assertTrue(mine.is_dir())
        self.assertEqual(run("doctor")[0], 0)

    def test_unlink_removes_only_jig_links(self):
        run("link")
        mine = self.skill_at(self.home / ".agents" / "skills" / "mine")
        run("unlink")
        self.assertTrue(mine.is_dir())
        for skill in self.skills:
            self.assertFalse((self.home / ".agents" / "skills" / skill.name).exists())

    def test_doctor_names_a_project_skill_hidden_by_a_personal_one(self):
        # Guards: a project's own fix-bug is silently replaced in Claude Code.
        run("link")
        self.skill_at(self.project / ".agents" / "skills" / "fix-bug")
        self.skill_at(self.project / ".agents" / "skills" / "only-here")
        code, out = run("doctor", str(self.project))
        self.assertEqual(code, 1)
        self.assertIn("fix-bug", out)
        self.assertNotIn("only-here", out)


class Contracts(unittest.TestCase):
    def test_swapped_heading_order_fails(self):
        # Guards: a contract with BUG13 before BUG12 passes jig check.
        text = "\n".join(
            [
                "## BUG1. One",
                "## BUG13. Late",
                "## BUG12. Early",
                "",
                "## Evidence",
                "",
                "BUG1: a. BUG12: b. BUG13: c.",
            ]
        )
        errors = jig.validate_contract("contract.md", text)
        self.assertTrue(any("BUG13" in error and "BUG12" in error for error in errors), errors)

    def test_evidence_must_name_every_rule(self):
        # Guards: a rule id missing from Evidence passes jig check.
        text = "\n".join(
            [
                "| Id | Rule |",
                "| BUG1 | one |",
                "| BUG2 | two |",
                "",
                "## Evidence",
                "",
                "BUG1: a.",
            ]
        )
        errors = jig.validate_contract("contract.md", text)
        self.assertTrue(any("BUG2" in error and "Evidence" in error for error in errors), errors)

    def test_evidence_range_covers_the_span(self):
        # Guards: BUG1–BUG2 in Evidence is treated as BUG2 missing.
        text = "\n".join(
            [
                "## BUG1. One",
                "Severity: mandatory",
                "## BUG2. Two",
                "Severity: mandatory",
                "",
                "## Evidence",
                "",
                "BUG1–BUG2: the files.",
            ]
        )
        self.assertEqual(jig.validate_contract("contract.md", text), [])

    def test_rule_without_severity_fails(self):
        # Guards: a numbered rule with no severity passes jig check.
        text = "\n".join(["## BUG1. One", "A rule with no severity.", "", "## Evidence", "", "BUG1: a."])
        errors = jig.validate_contract("contract.md", text)
        self.assertTrue(any("BUG1" in error and "Severity" in error for error in errors), errors)

    def test_skill_cite_must_name_a_real_rule(self):
        # Guards: a skill citing BUG99 passes jig check.
        errors = jig.unknown_rule_cites("SKILL.md", "Stop after BUG99.", {"BUG1", "BUG12", "BUG13"})
        self.assertTrue(any("BUG99" in error for error in errors), errors)
        self.assertEqual(jig.unknown_rule_cites("SKILL.md", "Report using BUG12.", {"BUG12"}), [])


class Readme(unittest.TestCase):
    def test_start_shows_the_install_command_and_a_first_skill(self):
        # Guards: the README's first step stops matching the skills that ship.
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("npx skills add israkir/jig -g", text)
        names = {s.name for s in jig.require_skills() if s.distributed}
        self.assertIn("`/audit-agent-setup`", text)
        self.assertIn("audit-agent-setup", names)

    def test_also_install_must_match_what_the_skill_cites(self):
        # Guards: a skill starts or stops citing another one and the README's column stays as it was.
        row = "| | [`a`](.agents/skills/a/SKILL.md) | Runs `x` | %s |"
        needs = {"a": {"b", "c"}}
        self.assertEqual(jig.also_install_errors(row % "`c`, `b`", needs), [])
        for cell in ("", "`b`", "`b`, `c`, `d`"):
            errors = jig.also_install_errors(row % cell, needs)
            self.assertTrue(any("a must list `b`, `c`" in error for error in errors), (cell, errors))
        self.assertEqual(jig.also_install_errors(row % "", {"a": set()}), [])

    def test_sibling_skills_come_from_the_procedure_and_its_standard(self):
        # Guards: a skill cited only from references/ is missing from the README's column.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "a"
            (root / "references").mkdir(parents=True)
            (root / "SKILL.md").write_text("`../b/references/x.md`, `references/r.md`, the d skill")
            (root / "references" / "r.md").write_text("`../../c/references/y.md` and `../../a/references/r.md`")
            skill = mock.Mock(skill_md=root / "SKILL.md")
            skill.name = "a"
            self.assertEqual(jig.sibling_skills(skill, {"a", "b", "c", "d"}), {"b", "c"})


class Routing(unittest.TestCase):
    def test_parses_prompts_per_skill(self):
        routes = jig.parse_routes("# note\nfix-bug:\n  - it broke\n  - why: 500\nnone:\n  - hi\n")
        self.assertEqual(routes, {"fix-bug": ["it broke", "why: 500"], "none": ["hi"]})

    def test_rejects_a_prompt_outside_a_skill(self):
        with self.assertRaises(ValueError):
            jig.parse_routes("  - orphan\n")

    def test_flags_unknown_short_and_self_naming_routes(self):
        # Guards: a prompt that names its skill, or a removed skill, passes jig check.
        routes = {"fix-bug": ["use fix-bug", "b", "c"], "gone": ["x"], "none": ["p", "q"]}
        errors = " ".join(jig.routing_errors(routes, {"fix-bug"}))
        self.assertIn("unknown skill gone", errors)
        self.assertIn("names its skill", errors)
        self.assertIn("none needs at least 3", errors)

    def test_request_hides_descriptions_and_repo_skills(self):
        # Guards: --names-only leaks descriptions, so the Codex test proves nothing.
        skills = jig.require_skills()
        text = jig.routing_request(skills, ["hello"], True)
        self.assertIn("- fix-bug\n", text)
        self.assertNotIn("Use when", text)
        self.assertNotIn("- new-skill", text)

    def eval_with(self, answer: str, *options: str) -> tuple[int, str]:
        """Run `jig eval` against a fake model that answers every prompt alike."""
        with tempfile.TemporaryDirectory() as tmp:
            fake = Path(tmp) / "model.py"
            fake.write_text(
                "import re, sys\n"
                "for n in re.findall(r'(?m)^(\\d+)\\. ', sys.stdin.read()):\n"
                f"    print(n + ': {answer}')\n",
                encoding="utf-8",
            )
            before = os.environ.get("JIG_EVAL_CMD")
            os.environ["JIG_EVAL_CMD"] = f'"{sys.executable}" "{fake}"'
            try:
                return run("eval", "fix-bug", *options)
            finally:
                if before is None:
                    del os.environ["JIG_EVAL_CMD"]
                else:
                    os.environ["JIG_EVAL_CMD"] = before

    def test_eval_fails_on_wrong_choices(self):
        # Guards: a model that always answers none is reported as passing.
        code, out = self.eval_with("none")
        self.assertEqual(code, 1)
        self.assertIn("fix-bug -> none", out)

    def test_eval_counts_the_runs_a_prompt_went_wrong_in(self):
        # Guards: --runs asks once, or a miss in every run is not reported as one.
        code, out = self.eval_with("none", "--runs", "3")
        self.assertEqual(code, 1)
        self.assertIn("fix-bug -> none (3 of 3 runs)", out)

    def test_eval_passes_when_no_miss_is_in_most_runs(self):
        # Guards: one unlucky answer fails the eval, so nobody can tell it from a real mistake.
        def answers(skills, prompts, names_only, seed):
            routes = jig.parse_routes(jig.ROUTING.read_text(encoding="utf-8"))
            right = {prompt: name for name, prompts in routes.items() for prompt in prompts}
            return {**right, routes["fix-bug"][0]: "refactor" if seed < missed else "fix-bug"}

        for missed, expected in ((2, 0), (3, 1)):
            with self.subTest(missed=missed), mock.patch.object(jig, "ask_model", answers):
                code, out = run("eval", "--runs", "4")
                self.assertEqual(code, expected)
                self.assertEqual("fix-bug -> refactor (3 of 4 runs)" in out, missed == 3)
                self.assertEqual("1 more went wrong" in out, missed == 2)

    def test_answers_are_matched_to_prompts_in_any_order(self):
        # Guards: each run asks in its own order, and an answer is read against the wrong prompt.
        prompts = [f"prompt {n}" for n in range(20)]
        echo = (
            "import re, sys\n"
            "for n, p in re.findall(r'(?m)^(\\d+)\\. prompt (\\d+)$', sys.stdin.read()):\n"
            "    print(f'{n}: skill-{p}')\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            fake = Path(tmp) / "model.py"
            fake.write_text(echo, encoding="utf-8")
            with mock.patch.dict(os.environ, {"JIG_EVAL_CMD": f'"{sys.executable}" "{fake}"'}):
                for seed in (0, 1):
                    picked = jig.ask_model([], prompts, False, seed)
                    self.assertEqual(picked, {f"prompt {n}": f"skill-{n}" for n in range(20)})

    def test_an_unusable_reply_is_asked_for_once_more(self):
        # Guards: one reply that is not a list throws away the answers of every other run.
        with tempfile.TemporaryDirectory() as tmp:
            fake = Path(tmp) / "model.py"
            fake.write_text(
                "import pathlib, sys\n"
                "seen = pathlib.Path(sys.argv[1])\n"
                "print('1: fix-bug' if seen.exists() else 'Sure, happy to help.')\n"
                "seen.touch()\n",
                encoding="utf-8",
            )
            command = f'"{sys.executable}" "{fake}" "{Path(tmp) / "seen"}"'
            with mock.patch.dict(os.environ, {"JIG_EVAL_CMD": command}):
                self.assertEqual(jig.ask_model([], ["it broke"], False, 0), {"it broke": "fix-bug"})
            always = f'"{sys.executable}" -c "print(\'Sure\')"'
            with mock.patch.dict(os.environ, {"JIG_EVAL_CMD": always}):
                with self.assertRaisesRegex(ValueError, "0 of 1 prompts, twice.*Sure"):
                    jig.ask_model([], ["it broke"], False, 0)


class Limits(unittest.TestCase):
    def test_listing_over_budget_fails(self):
        skill = next(s for s in jig.require_skills() if s.distributed)
        big = jig.Skill(
            name=skill.name,
            description="x" * (jig.LISTING_BUDGET + 1),
            directory=skill.directory,
            skill_md=skill.skill_md,
            meta=skill.meta,
            body=skill.body,
        )
        self.assertTrue(jig.validate_listing([big]))

    def test_rule_prefixes_are_unique(self):
        # Guards: two standards share a prefix, so a cited id is ambiguous.
        self.assertEqual(jig.validate_prefixes(), [])


class Portability(unittest.TestCase):
    def errors_for(self, body: str, extra: str = "") -> str:
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            path = directory / "SKILL.md"
            path.write_text(body, encoding="utf-8")
            if extra:
                (directory / extra).mkdir()
            skill = jig.Skill("zz", "Does X. Use when asked.", directory, path, {}, body)
            with mock.patch.object(jig, "ROOT", directory):
                return " ".join(jig.portability_errors(skill))

    def test_rejects_what_only_one_agent_understands(self):
        # Guards: a skill works in Claude Code and shows raw syntax in Codex.
        for body in ("Fix $ARGUMENTS", "State: !`git status`", "Call TodoWrite", "See ${CLAUDE_SKILL_DIR}/x"):
            self.assertTrue(self.errors_for(body), body)
        self.assertIn("one product", self.errors_for("ok", "agents"))

    def test_rejects_a_body_antigravity_would_cut(self):
        self.assertIn("cuts it", self.errors_for("x" * (jig.MAX_SKILL_BYTES + 1)))

    def test_accepts_plain_markdown(self):
        self.assertEqual(self.errors_for("Run `git status`. Not done!\n`make check` is next."), "")

    def test_frontmatter_keys_are_the_shared_ones(self):
        # Guards: a skill relies on a key that Antigravity ignores.
        self.assertEqual(jig.ALLOWED_KEYS, {"name", "description", "license", "metadata"})

    def test_this_repository_follows_its_own_working_agreement(self):
        # Guards: the section we hand out drifts from the one we follow.
        asset = jig.SKILLS_DIR / "audit-agent-setup" / "assets" / "working-agreement.md"
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn(asset.read_text(encoding="utf-8").strip(), agents)


class Scaffold(unittest.TestCase):
    def test_new_creates_a_skill_and_refuses_duplicates(self):
        skill_dir = ROOT / ".agents" / "skills" / "zz-demo"
        self.addCleanup(lambda: __import__("shutil").rmtree(skill_dir, ignore_errors=True))
        self.assertEqual(run("new", "zz-demo", "--category", "build")[0], 0)
        text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("name: zz-demo", text)
        self.assertNotIn("{{", text)
        self.assertEqual(run("new", "zz-demo", "--category", "build")[0], 1)


if __name__ == "__main__":
    unittest.main()
