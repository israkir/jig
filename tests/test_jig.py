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

    def test_rejects_unterminated(self):
        with self.assertRaises(ValueError):
            jig.parse_frontmatter("---\nname: x\n")


class ExecutionContract(unittest.TestCase):
    def test_parses_modes_lists_and_bools(self):
        data = jig.parse_simple_yaml(
            "\n".join(
                [
                    "name: debug",
                    'version: "1.2.1"',
                    'purpose: "Finds a cause."',
                    "mode: build",
                    "mutates_files: true",
                    "requires_approval: false",
                    "inputs:",
                    "  required:",
                    "    - failure",
                    "  optional: []",
                    "outputs:",
                    "  - cause",
                ]
            )
        )
        self.assertEqual(data["mode"], "build")
        self.assertTrue(data["mutates_files"])
        self.assertFalse(data["requires_approval"])
        self.assertEqual(data["inputs"]["required"], ["failure"])
        self.assertEqual(data["inputs"]["optional"], [])
        self.assertEqual(data["outputs"], ["cause"])

    def test_rejects_unknown_mode(self):
        errors = jig.execution_errors(
            "jig.yaml",
            {
                "name": "debug",
                "version": "1.2.1",
                "purpose": "Finds a cause.",
                "mode": "magic",
                "mutates_files": False,
                "requires_approval": False,
                "inputs": {"required": ["failure"], "optional": []},
                "outputs": ["cause"],
            },
            "debug",
            "1.2.1",
        )
        self.assertTrue(any("mode" in message for message in errors))


class EvidenceRecord(unittest.TestCase):
    def test_debug_fixture_is_valid(self):
        code, out = run("evidence", str(ROOT / "evals" / "fixtures" / "debug" / "evidence.yaml"))
        self.assertEqual(code, 0, out)
        self.assertIn("debug", out)

    def test_evidence_rejects_a_mode_that_disagrees(self):
        # Guards: an evidence file whose mode is not the skill's mode passes.
        data = {
            "skill": "debug",
            "mode": "audit",
            "rules": ["D1"],
            "files": ["tests/test_checkout.py"],
            "commands": ["python3 -m unittest tests/test_checkout.py"],
            "approval": "approved",
        }
        errors = jig.evidence_errors("evidence.yaml", data, jig.require_skills())
        self.assertTrue(any("mode" in error for error in errors), errors)


class ProjectProfile(unittest.TestCase):
    def test_no_database_fixture_skips_postgres_contract(self):
        code, out = run("context", str(ROOT / "evals" / "fixtures" / "no-database"))
        self.assertEqual(code, 0, out)
        applies, skips = out.split("skips:", 1)
        self.assertNotIn("audit-database", applies)
        self.assertIn("audit-database: database is none", skips)
        self.assertIn("audit-security", applies)


class Catalog(unittest.TestCase):
    def test_repo_is_valid(self):
        code, out = run("check")
        self.assertEqual(code, 0, out)

    def test_every_distributed_skill_has_eval(self):
        for skill in jig.require_skills():
            if skill.distributed:
                self.assertTrue((ROOT / "evals" / f"{skill.name}.yaml").is_file(), skill.name)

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

    def test_validate_eval_flags_todo_and_short_lists(self):
        skill = next(s for s in jig.require_skills() if s.name == "new-project")
        path = ROOT / "evals" / "new-project.yaml"
        original = path.read_text(encoding="utf-8")
        try:
            path.write_text("skill: new-project\nshould_trigger:\n  - TODO\nfirst_action: x\n", encoding="utf-8")
            errors = jig.validate_eval(skill)
        finally:
            path.write_text(original, encoding="utf-8")
        self.assertTrue(any("TODO" in e for e in errors))
        self.assertTrue(any("should_not_trigger needs" in e for e in errors))

    def test_list_json(self):
        code, out = run("list", "--json")
        self.assertEqual(code, 0)
        self.assertIn('"name": "new-project"', out)


@unittest.skipUnless(SYMLINKS, "symlinks unavailable")
class Linking(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.project = Path(self.tmp.name) / "app"
        self.project.mkdir()

    def distributed(self) -> list[str]:
        return [s.name for s in jig.require_skills() if s.distributed]

    def test_link_is_idempotent_and_healthy(self):
        self.assertEqual(run("link", str(self.project))[0], 0)
        _, second = run("link", str(self.project))
        self.assertFalse([l for l in second.splitlines() if l.startswith("linked")])
        code, out = run("doctor", str(self.project))
        self.assertEqual(code, 0)
        self.assertIn("/audit-observability", out)
        self.assertIn("$audit-observability", out)
        self.assertIn("@audit-observability", out)
        for name in self.distributed():
            self.assertTrue((self.project / ".claude" / "skills" / name / "SKILL.md").is_file())

    def test_link_accepts_nested_windows_style_destination(self):
        # Guards: a nested path like %USERPROFILE%\git\app fails to link.
        nested = self.project / "git" / "app"
        nested.mkdir(parents=True)
        target = str(nested)
        if os.name == "nt":
            target = str(nested).replace("/", "\\")
        self.assertEqual(run("link", target)[0], 0)
        self.assertTrue((nested / ".agents" / "skills").is_dir())

    def test_dry_run_writes_nothing(self):
        run("link", str(self.project), "--dry-run")
        self.assertFalse((self.project / ".agents").exists())

    def test_doctor_flags_removed_link_and_link_heals(self):
        run("link", str(self.project))
        name = self.distributed()[0]
        (self.project / ".agents" / "skills" / name).unlink()
        code, out = run("doctor", str(self.project))
        self.assertEqual(code, 1)
        self.assertIn(name, out)
        run("link", str(self.project))
        self.assertEqual(run("doctor", str(self.project))[0], 0)

    def test_unlink_removes_only_jig_links(self):
        run("link", str(self.project))
        mine = self.project / ".agents" / "skills" / "mine"
        mine.mkdir()
        (mine / "SKILL.md").write_text("x", encoding="utf-8")
        run("unlink", str(self.project))
        self.assertTrue(mine.is_dir())
        for name in self.distributed():
            self.assertFalse((self.project / ".agents" / "skills" / name).exists())


class Contracts(unittest.TestCase):
    def test_swapped_heading_order_fails(self):
        # Guards: a contract with D13 before D12 passes jig check.
        text = "\n".join(
            [
                "## D1. One",
                "## D13. Late",
                "## D12. Early",
                "",
                "## Evidence",
                "",
                "D1: a. D12: b. D13: c.",
            ]
        )
        errors = jig.validate_contract("contract.md", text)
        self.assertTrue(any("D13" in error and "D12" in error for error in errors), errors)

    def test_evidence_must_name_every_rule(self):
        # Guards: a rule id missing from Evidence passes jig check.
        text = "\n".join(
            [
                "| Id | Rule |",
                "| D1 | one |",
                "| D2 | two |",
                "",
                "## Evidence",
                "",
                "D1: a.",
            ]
        )
        errors = jig.validate_contract("contract.md", text)
        self.assertTrue(any("D2" in error and "Evidence" in error for error in errors), errors)

    def test_evidence_range_covers_the_span(self):
        # Guards: D1–D2 in Evidence is treated as D2 missing.
        text = "\n".join(
            [
                "## D1. One",
                "Severity: mandatory",
                "## D2. Two",
                "Severity: mandatory",
                "",
                "## Evidence",
                "",
                "D1–D2: the files.",
            ]
        )
        self.assertEqual(jig.validate_contract("contract.md", text), [])

    def test_rule_without_severity_fails(self):
        # Guards: a numbered rule with no severity passes jig check.
        text = "\n".join(["## D1. One", "A rule with no severity.", "", "## Evidence", "", "D1: a."])
        errors = jig.validate_contract("contract.md", text)
        self.assertTrue(any("D1" in error and "Severity" in error for error in errors), errors)

    def test_skill_cite_must_name_a_real_rule(self):
        # Guards: a skill citing D99 passes jig check.
        errors = jig.unknown_rule_cites("SKILL.md", "Stop after D99.", {"D1", "D12", "D13"})
        self.assertTrue(any("D99" in error for error in errors), errors)
        self.assertEqual(jig.unknown_rule_cites("SKILL.md", "Report using D12.", {"D12"}), [])


class EvalAndReadme(unittest.TestCase):
    def test_readme_powershell_block_uses_userprofile(self):
        # Guards: README PowerShell clone drops $env:USERPROFILE or link --user.
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(jig.validate_readme_windows_link(text), [])

    def test_eval_vocabulary_flags_trigger_closer_to_neighbour(self):
        # Guards: a should_trigger prompt that matches another skill's description passes.
        skills = jig.require_skills()
        skill = next(s for s in skills if s.name == "debug")
        neighbour = next(s for s in skills if s.name == "audit-secrets")
        lists = {
            "should_trigger": [neighbour.description],
            "should_not_trigger": [],
        }
        errors = jig.validate_eval_vocabulary(
            "evals/debug.yaml", skill, lists, skills
        )
        self.assertTrue(any("overlaps" in e for e in errors), errors)

    def test_choose_skill_honours_explicit_name(self):
        skills = jig.require_skills()
        name, margin = jig.choose_skill(
            "Use the debug skill. The waiting room returns 500.", skills, ""
        )
        self.assertEqual(name, "debug")
        self.assertEqual(margin, 1.0)

    def test_expanduser_matches_readme_userprofile_contract(self):
        # Guards: README's $env:USERPROFILE\git\jig shape is not home/git/jig.
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(r"$env:USERPROFILE\git\jig", text)
        self.assertIn(r'python "$env:USERPROFILE\git\jig\bin\jig" link --user', text)
        # Guards: the Use section drops the per-agent try command.
        for prompt in ("/audit-observability", "$audit-observability", "@audit-observability"):
            self.assertIn(prompt, text)
        # Path.home() is what jig link --user uses; expanduser must agree.
        self.assertEqual(Path("~").expanduser(), Path.home())


class Scaffold(unittest.TestCase):
    def test_new_creates_skill_and_eval_and_refuses_duplicates(self):
        skill_dir = ROOT / ".agents" / "skills" / "zz-demo"
        eval_file = ROOT / "evals" / "zz-demo.yaml"
        self.addCleanup(lambda: eval_file.unlink(missing_ok=True))
        self.addCleanup(
            lambda: __import__("shutil").rmtree(skill_dir, ignore_errors=True)
        )
        code, _ = run("new", "zz-demo", "--category", "dev")
        self.assertEqual(code, 0)
        self.assertTrue((skill_dir / "SKILL.md").is_file())
        self.assertIn("name: zz-demo", (skill_dir / "jig.yaml").read_text(encoding="utf-8"))
        self.assertIn("zz-demo", eval_file.read_text(encoding="utf-8"))
        self.assertEqual(run("new", "zz-demo", "--category", "dev")[0], 1)


if __name__ == "__main__":
    unittest.main()
