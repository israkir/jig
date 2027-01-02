#!/usr/bin/env python3
"""The backlog: number, claim and close items, in one repository or several.

An item is one Markdown file in the `backlog/` folder of the repository that has to change. This
tool applies the rules, so a caller need not know them.

    backlog.py next [--repo api] [-n 3]        what to pick up now
    backlog.py list [--repo api] [--why]       the index, one row an item (--all: parked too)
    backlog.py show api/slow-search            one item in full; `show 3` takes an index
    backlog.py find search page                items that hold every word, parked ones too
    backlog.py new api/slow-search --title ".." --why ".." --type trust [--by web]
    backlog.py set api/slow-search priority=high
    backlog.py set api/slow-search before=web/filters          (`before=` undoes it)
    backlog.py set api/slow-search status=ready effort=M
    backlog.py start api/slow-search --by <branch or person>
    backlog.py stop api/slow-search
    backlog.py done api/slow-search [--follow-up web/use-it | --follow-up none]
    backlog.py shipped [--since 2026-12-01]    closed items, from Git
    backlog.py check                           refuse an item that breaks a rule

With nothing set up it reads the repository it is run in, and an id is the file name alone. For
several repositories kept side by side, copy it into one of them and put a `backlog.json` beside it:

    {"repositories": {"api": "acme-api", "web": "acme-web"}}

which maps the short name used in an id to the folder. Add `"colors": {"api": "#d2b281"}` to print
the ids of a repository in its colour, on a terminal only and never with `NO_COLOR` set. The index
is worked out on every run and never stored, so a new, changed or closed item moves the others by
itself. Standard library only, Python 3.9 or newer. It never commits.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import re
import subprocess
import sys
from collections.abc import Collection, Sequence
from dataclasses import dataclass, field, replace
from datetime import date
from pathlib import Path
from typing import TextIO

CONFIG = Path(__file__).resolve().with_name("backlog.json")
STATUSES = ("in-progress", "ready", "blocked", "idea", "parked")
TYPES = ("trust", "feature", "upkeep", "rollout", "decision")
PRIORITIES = ("high", "medium", "low")
EFFORTS = ("S", "M", "L")
WAITING_ON = ("owner", "source", "production")
HIGH_LIMIT = 5
STATE_FIELDS = {"blocked": "waiting_on", "parked": "revisit_when", "in-progress": "claimed"}

REQUIRED = ("status", "type", "priority", "why", "requested_by", "created")
OPTIONAL = ("effort", "target", "depends_on", "before", *STATE_FIELDS.values())
FIELDS = (*REQUIRED, *OPTIONAL)
CHOICES = {
    "status": STATUSES,
    "type": TYPES,
    "priority": PRIORITIES,
    "effort": EFFORTS,
    "waiting_on": WAITING_ON,
}
READY_SECTIONS = ("Current Gap", "Product Value", "Required Changes", "Acceptance Criteria")
SECTIONS = {
    "idea": ("Current Gap", "Product Value"),
    "blocked": ("Current Gap", "Product Value"),
    "parked": ("Current Gap",),
    "ready": READY_SECTIONS,
    "in-progress": READY_SECTIONS,
}

SLUG = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)
BOX = re.compile(r"^\s*- \[([ xX])\] ", re.M)
PLACEHOLDER = "TODO"
HEX = re.compile(r"#[0-9a-fA-F]{6}")

TEMPLATE = """\
---
status: idea
type: {type}
priority: {priority}
why: {why}
requested_by: {by}
created: {created}
---

# {title}

## Current Gap

TODO What is missing or wrong, who meets it, and the evidence: what was seen, where, on what date.

## Product Value

TODO What a person can do or trust once this ships, and what it costs to leave it.

## Options Considered

TODO Doing nothing, the smallest change, and the one chosen, with the reason.

## Required Changes

TODO The smallest change that closes the gap, inside this repository's charter. Then what is left
out, and why.

## Success And Risk

TODO What will be observably different, and the date to look. Then what it costs to keep, and any
risk to data, privacy, security or money.

## Acceptance Criteria

- [ ] TODO A concrete, testable condition.
"""


class BacklogError(RuntimeError):
    """A request this tool refuses, in words the caller can act on."""


def make_id(repo: str, path: Path) -> str:
    return f"{repo}/{path.stem}" if repo else path.stem


def split_id(id: str) -> tuple[str, str]:
    """The repository, empty when there is only one, and the file name."""
    repo, _, slug = id.rpartition("/")
    return repo, slug


@dataclass
class Item:
    repo: str
    path: Path
    meta: dict[str, str | list[str]]
    title: str
    body: str
    problems: list[str] = field(default_factory=list)

    @property
    def id(self) -> str:
        return make_id(self.repo, self.path)

    def text(self, key: str) -> str:
        value = self.meta.get(key, "")
        return value if isinstance(value, str) else ", ".join(value)

    def many(self, key: str) -> list[str]:
        value = self.meta.get(key, [])
        return value if isinstance(value, list) else [value]

    def section(self, name: str) -> str | None:
        """The text under the first heading that starts with `name`."""
        found = re.search(
            rf"^## {re.escape(name)}[^\n]*\n(.*?)(?=^## |\Z)", self.body, re.S | re.M | re.I
        )
        return found.group(1).strip() if found else None

    @property
    def boxes(self) -> tuple[int, int]:
        marks = BOX.findall(self.section("Acceptance Criteria") or "")
        return sum(mark != " " for mark in marks), len(marks)


# --- reading -----------------------------------------------------------------------------------


def parse_value(raw: str) -> str | list[str]:
    raw = raw.strip()
    if raw.startswith('"'):
        value, _ = json.JSONDecoder().raw_decode(raw)
        return str(value)
    raw = re.sub(r"\s+#.*$", "", raw)
    if raw.startswith("[") and raw.endswith("]"):
        return [part.strip() for part in raw[1:-1].split(",") if part.strip()]
    return raw


def parse_item(repo: str, path: Path, text: str) -> Item:
    item = Item(repo, path, {}, path.stem, text)
    front = FRONT.match(text)
    if not front:
        item.problems.append("no frontmatter between two `---` lines")
        return item
    item.body = text[front.end() :]
    for line in front.group(1).splitlines():
        key, colon, raw = line.partition(":")
        if not colon or not re.fullmatch(r"[a-z_]+", key):
            item.problems.append(f"frontmatter line is not `key: value`: {line}")
            continue
        try:
            item.meta[key] = parse_value(raw)
        except json.JSONDecodeError:
            item.problems.append(f"{key}: the quoted text does not close")
    heading = re.search(r"^# (.+)$", item.body, re.M)
    if heading:
        item.title = heading.group(1).strip()
    else:
        item.problems.append("no `# Title`")
    return item


def git(root: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    if done.returncode:
        raise BacklogError(f"git {args[0]} failed in {root}: {done.stderr.strip()}")
    return done.stdout


def main_checkout(root: Path) -> Path:
    """The checkout a worktree belongs to, or the folder itself."""
    common = git(root, "rev-parse", "--path-format=absolute", "--git-common-dir").strip()
    return Path(common).parent


def read_config() -> tuple[dict[str, str], dict[str, str]]:
    """Short name to folder, and short name to `#rrggbb` for the repositories given a colour."""
    if not CONFIG.is_file():
        return {}, {}
    try:
        found = json.loads(CONFIG.read_text(encoding="utf-8"))
        maps = found["repositories"], found.get("colors", {})
        names, colors = ({str(key): str(value) for key, value in each.items()} for each in maps)
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        raise BacklogError(f'{CONFIG} is not {{"repositories": {{name: folder}}}}') from error
    if bad := [k for k, v in colors.items() if k not in names or not HEX.fullmatch(v)]:
        wrong = ", ".join(bad)
        raise BacklogError(f"{CONFIG}: colors gives `#rrggbb` to a repository, not {wrong}")
    return names, colors


def configured() -> dict[str, str]:
    """Short name to folder, for several repositories. Empty for one."""
    return read_config()[0]


def escapes(colors: dict[str, str], stream: TextIO) -> dict[str, str]:
    """Short name to the escape that starts its colour. Empty unless `stream` is a terminal."""
    if os.environ.get("NO_COLOR") or not stream.isatty():
        return {}
    exact = os.environ.get("COLORTERM") in ("truecolor", "24bit")
    out = {}
    for name, value in colors.items():
        rgb = [int(value[n : n + 2], 16) for n in (1, 3, 5)]
        if exact:
            out[name] = f"\033[38;2;{rgb[0]};{rgb[1]};{rgb[2]}m"
        else:  # the nearest of the 216 colours an older terminal has
            r, g, b = (0 if v < 48 else 1 if v < 115 else (v - 35) // 40 for v in rgb)
            out[name] = f"\033[38;5;{16 + 36 * r + 6 * g + b}m"
    return out


def find_roots(cwd: Path, names: dict[str, str]) -> dict[str, Path]:
    """Each repository's folder. In a worktree, the caller's own copy stands for its repository."""
    if not names:
        return {"": Path(git(cwd, "rev-parse", "--show-toplevel").strip())}
    parent = main_checkout(CONFIG.parent).parent
    roots = {name: parent / folder for name, folder in names.items() if (parent / folder).is_dir()}
    try:
        here = Path(git(cwd, "rev-parse", "--show-toplevel").strip())
        owner = main_checkout(here)
    except BacklogError:
        return roots  # called from the folder that holds them, which is not a repository
    for name, root in roots.items():
        if root.resolve() == owner.resolve():
            roots[name] = here
    return roots


def load(roots: dict[str, Path]) -> list[Item]:
    return [
        parse_item(repo, path, path.read_text(encoding="utf-8"))
        for repo, root in roots.items()
        for path in sorted((root / "backlog").glob("*.md"))
    ]


def past_ids(repo: str, root: Path) -> set[str]:
    """Every item Git has ever held, so a closed one is told from a misspelt one."""
    names = git(root, "log", "--all", "--format=", "--name-only", "--", "backlog")
    return {make_id(repo, Path(name)) for name in names.splitlines() if name.endswith(".md")}


def pick(items: list[Item], wanted: str) -> Item:
    matches = [i for i in items if wanted in (i.id, i.path.stem)]
    if len(matches) == 1:
        return matches[0]
    if matches:
        raise BacklogError(f"{wanted} names several: {', '.join(i.id for i in matches)}")
    raise BacklogError(f"no open item {wanted}. Search with: backlog.py find <words>")


# --- rules -------------------------------------------------------------------------------------


def open_dependencies(item: Item, items: list[Item]) -> list[str]:
    """What the item still waits for. A closed item has no file, so it is not listed."""
    present = {i.id for i in items}
    return [d for d in item.many("depends_on") if d in present]


def order(items: list[Item]) -> list[Item]:
    """Every item, first to last, parked ones at the end. No judgement is left to the caller.

    Priority, then trust, then what frees the most work, then the smaller, then the older. Then
    `before` moves an item to just above another, for as long as that one is open. Last, what an
    item waits for is pulled above it, so a small item that holds up an urgent one comes first.
    """
    live = {i.id: i for i in items if i.text("status") != "parked"}
    frees = {id: sum(id in other.many("depends_on") for other in live.values()) for id in live}

    def rank(item: Item) -> tuple[int, bool, int, int, str, str]:
        priority, effort = item.text("priority"), item.text("effort")
        return (
            PRIORITIES.index(priority) if priority in PRIORITIES else len(PRIORITIES),
            item.text("type") != "trust",
            -frees[item.id],
            EFFORTS.index(effort) if effort in EFFORTS else len(EFFORTS),
            item.text("created"),
            item.id,
        )

    queue = [i.id for i in sorted(live.values(), key=rank)]
    placed: set[str] = set()

    def place(id: str) -> None:
        target = live[id].text("before")
        if id in placed or target not in live or target == id:
            return
        placed.add(id)
        place(target)  # it may move too, and this one goes above where it ends up
        queue.remove(id)
        queue.insert(queue.index(target), id)

    for id in list(queue):
        place(id)

    out: dict[str, Item] = {}
    seen: set[str] = set()

    def emit(id: str) -> None:
        if id in seen:
            return
        seen.add(id)
        for needed in queue:
            if needed in live[id].many("depends_on"):
                emit(needed)
        out[id] = live[id]

    for id in queue:
        emit(id)
    parked = sorted((i for i in items if i.id not in live), key=lambda i: i.id)
    return [*out.values(), *parked]


def numbers(items: list[Item]) -> dict[str, int]:
    """The index of each item that is not parked, from 1."""
    live = [i for i in order(items) if i.text("status") != "parked"]
    return {item.id: n for n, item in enumerate(live, 1)}


def position(id: str, items: list[Item]) -> str:
    index = numbers(items)
    if id not in index:
        return f"{id} is parked and has no index."
    at = {n: other for other, n in index.items()}
    n = index[id]
    near = [f"after {at[n - 1]}"] if n > 1 else []
    near += [f"before {at[n + 1]}"] if n < len(at) else []
    return f"{id} is {n} of {len(at)}{', ' if near else ''}{', '.join(near)}."


def item_problems(item: Item) -> list[str]:
    out = list(item.problems)
    meta, status = item.meta, item.text("status")
    if not SLUG.fullmatch(item.path.stem):
        out.append("file name must be lowercase words joined by hyphens")
    out += [f"unknown field `{key}`" for key in meta if key not in FIELDS]
    out += [f"`{key}` is missing" for key in REQUIRED if not item.text(key)]
    for key, allowed in CHOICES.items():
        if item.text(key) and item.text(key) not in allowed:
            out.append(f"{key}: `{item.text(key)}` is not one of {', '.join(allowed)}")
    if item.text("created"):
        try:
            date.fromisoformat(item.text("created"))
        except ValueError:
            out.append(f"created: `{item.text('created')}` is not a YYYY-MM-DD date")

    for state, key in STATE_FIELDS.items():
        if status == state and not item.text(key):
            out.append(f"{state} needs `{key}`")
        if status != state and item.text(key):
            out.append(f"`{key}` belongs to a {state} item only")
    if status in ("ready", "in-progress"):
        if not item.text("effort"):
            out.append(f"{status} needs `effort`")
        if not item.boxes[1]:
            out.append(f"{status} needs at least one acceptance checkbox")
        if PLACEHOLDER in item.body:
            out.append(f"{status} still holds a {PLACEHOLDER}")
    out += [
        f"{status} needs a `## {name}` section with text"
        for name in SECTIONS.get(status, ())
        if not item.section(name)
    ]
    return out


def check(items: list[Item], roots: dict[str, Path], names: Collection[str] = ()) -> list[str]:
    """Every broken rule. `names` holds the configured repositories, checked out or not."""
    out = [f"{item.id}: {problem}" for item in items for problem in item_problems(item)]
    present = {i.id: i for i in items}
    known = {*names, *roots}
    for item in items:
        by = item.text("requested_by")
        if names and by and by not in (*names, "owner"):
            out.append(f"{item.id}: requested_by: `{by}` is not one of {', '.join(names)}, owner")
        for key in ("depends_on", "before"):
            for wanted in filter(None, item.many(key)):
                repo = split_id(wanted)[0]
                if repo not in known:
                    out.append(f"{item.id}: {key} `{wanted}` is not the id of an item")
                    continue
                settled = wanted in present or repo not in roots
                if not settled and wanted not in past_ids(repo, roots[repo]):
                    out.append(f"{item.id}: {key} `{wanted}` never existed")
            if loops(item.id, present, key):
                out.append(f"{item.id}: {key} leads back to the item itself")
    high = [i.id for i in items if i.text("priority") == "high" and i.text("status") != "parked"]
    if len(high) > HIGH_LIMIT:
        out.append(f"{len(high)} items are high and the limit is {HIGH_LIMIT}: {', '.join(high)}")
    return out


def loops(start: str, present: dict[str, Item], key: str) -> bool:
    seen: set[str] = set()
    todo = list(present[start].many(key))
    while todo:
        current = todo.pop()
        if current == start:
            return True
        if current in present and current not in seen:
            seen.add(current)
            todo += present[current].many(key)
    return False


# --- writing -----------------------------------------------------------------------------------


def rewrite(item: Item, changes: dict[str, str | None]) -> None:
    """Change frontmatter lines and nothing else. `None` removes the line."""
    text = item.path.read_text(encoding="utf-8")
    front = FRONT.match(text)
    if not front:
        raise BacklogError(f"{item.id} has no frontmatter")
    left = dict(changes)
    lines = []
    for line in front.group(1).splitlines():
        key = line.partition(":")[0]
        if key not in left:
            lines.append(line)
        elif (value := left.pop(key)) is not None:
            lines.append(f"{key}: {value}")
    lines += [f"{key}: {value}" for key, value in left.items() if value is not None]
    header = "\n".join(lines)
    item.path.write_text(f"---\n{header}\n---\n{text[front.end() :]}", encoding="utf-8")


def new_item(id: str, roots: dict[str, Path], values: dict[str, str]) -> Path:
    repo, slug = split_id(id)
    if repo not in roots:
        here = ", ".join(roots) if "" not in roots else "none, so give the file name alone"
        raise BacklogError(f"`{id}` names no repository that is here ({here})")
    if not SLUG.fullmatch(slug):
        raise BacklogError("the file name must be lowercase words joined by hyphens")
    path = roots[repo] / "backlog" / f"{slug}.md"
    if path.exists():
        raise BacklogError(f"{id} exists already: add to it")
    path.parent.mkdir(exist_ok=True)
    quoted = {**values, "why": json.dumps(values["why"], ensure_ascii=False)}
    path.write_text(TEMPLATE.format(**quoted), encoding="utf-8")
    return path


def change(
    item: Item,
    items: list[Item],
    roots: dict[str, Path],
    pairs: list[str],
    names: Collection[str] = (),
) -> None:
    """Set fields, and refuse a change that breaks a rule before anything is written."""
    values: dict[str, str] = {}
    for pair in pairs:
        key, equals, value = pair.partition("=")
        if not equals or key not in FIELDS:
            raise BacklogError(f"`{pair}` is not field=value. Fields: {', '.join(FIELDS)}")
        values[key] = value.strip()
    if "claimed" in values or values.get("status") == "in-progress":
        raise BacklogError("claim an item with `start`")
    if item.text("status") == "in-progress" and "status" in values:
        raise BacklogError(f"{item.id} is taken: give it back with `stop` first")
    if "status" in values:  # a field of the state it leaves goes with that state
        for state, key in STATE_FIELDS.items():
            if state != values["status"] and item.text(key):
                values.setdefault(key, "")
    lines: dict[str, str | None] = {}
    for key, value in values.items():
        quoted = key in ("why", "revisit_when")
        lines[key] = (json.dumps(value, ensure_ascii=False) if quoted else value) or None
        if not value:
            lines[key] = None
    meta = {k: v for k, v in item.meta.items() if k not in lines}
    meta |= {k: parse_value(v) for k, v in lines.items() if v is not None}
    after = [replace(i, meta=meta) if i.id == item.id else i for i in items]
    if broken := [p for p in check(after, roots, names) if p not in check(items, roots, names)]:
        raise BacklogError("nothing changed:\n  " + "\n  ".join(broken))
    rewrite(item, lines)


def start(item: Item, items: list[Item], by: str, today: date) -> None:
    if item.text("status") == "in-progress":
        raise BacklogError(f"{item.id} is taken: {item.text('claimed')}")
    if item.text("status") != "ready":
        raise BacklogError(f"{item.id} is {item.text('status')}. Shape it until it is ready first")
    if waits := open_dependencies(item, items):
        raise BacklogError(f"{item.id} waits for {', '.join(waits)}")
    if problems := item_problems(item):
        raise BacklogError(f"{item.id} breaks a rule: {'; '.join(problems)}")
    claim = json.dumps(f"{today.isoformat()} {by}", ensure_ascii=False)
    rewrite(item, {"status": "in-progress", "claimed": claim})


def close(item: Item, items: list[Item], root: Path, follow_up: str | None) -> None:
    met, total = item.boxes
    if not total or met < total:
        raise BacklogError(f"{item.id} has {met} of {total} acceptance criteria ticked")
    if item.section("Consumer Follow-up") and not follow_up:
        raise BacklogError(
            f"{item.id} names work for another repository, which would be lost with the file. Log "
            "it as an item there and pass --follow-up <its id>, or --follow-up none if "
            "nothing is left"
        )
    if follow_up and follow_up != "none":
        pick(items, follow_up)
    where = str(item.path.relative_to(root))
    if not git(root, "log", "--all", "-1", "--format=%h", "--", where).strip():
        raise BacklogError(f"{item.id} was never committed, so deleting it would leave no record")
    item.path.unlink()


# --- printing ----------------------------------------------------------------------------------


def as_json(item: Item, items: list[Item]) -> dict[str, object]:
    met, total = item.boxes
    return {
        "id": item.id,
        "title": item.title,
        **item.meta,
        "waits_for": open_dependencies(item, items),
        "criteria": {"met": met, "total": total},
        "path": str(item.path),
    }


HEAD = ("#", "item", "status", "priority", "type", "effort", "met", "notes")


def cells(item: Item, items: list[Item], index: dict[str, int]) -> list[str]:
    """One row of the index, a cell for each name in `HEAD`."""
    met, total = item.boxes
    notes = []
    if item.text("claimed"):
        notes.append(f"by {item.text('claimed')}")
    if item.text("waiting_on"):
        notes.append(f"on {item.text('waiting_on')}")
    if waits := [str(index.get(d, d)) for d in open_dependencies(item, items)]:
        notes.append(f"after {', '.join(waits)}")
    if item.text("before") in index:
        notes.append(f"placed before {index[item.text('before')]}")
    fields = [item.text(key) for key in HEAD[2:6]]
    done = f"{met}/{total}" if met else ""
    return [str(index.get(item.id, "-")), item.id, *fields, done, " ".join(notes)]


def table(
    shown: list[Item], items: list[Item], index: dict[str, int], why: bool, paint: dict[str, str]
) -> str:
    """The rows under one heading, each column as wide as its longest cell."""
    rows = [cells(item, items, index) for item in shown]
    widths = [max(len(row[n]) for row in (HEAD, *rows)) for n in range(len(HEAD))]

    def line(row: Sequence[str], color: str = "") -> str:
        padded = [cell.ljust(widths[n]) for n, cell in enumerate(row)]
        padded[0] = row[0].rjust(widths[0])
        if color:
            padded[1] = f"{color}{row[1]}\033[0m{padded[1][len(row[1]) :]}"
        return "  ".join(padded).rstrip()

    out = [line(HEAD)]
    for n, item in enumerate(shown):
        out.append(line(rows[n], paint.get(item.repo, "")))
        if why:
            back = f" Back when: {item.text('revisit_when')}" if item.text("revisit_when") else ""
            out.append(f"{' ' * (widths[0] + 2)}{item.text('why')}{back}")
    return "\n".join(out)


def print_items(
    items: list[Item], shown: list[Item], use_json: bool, why: bool, colors: dict[str, str]
) -> None:
    index = numbers(items)
    if use_json:
        rows = [{"index": index.get(i.id), **as_json(i, items)} for i in shown]
        print(json.dumps(rows, ensure_ascii=False))
    elif shown:
        print(table(shown, items, index, why, escapes(colors, sys.stdout)))
    else:
        print("Nothing here.")


def print_shipped(roots: dict[str, Path], since: str) -> None:
    for repo, root in roots.items():
        log = git(
            root, "log", f"--since={since}", "-M", "--diff-filter=D", "--date=short",
            "--format=@%ad %h %s", "--name-only", "--", "backlog",
        )  # fmt: skip
        commit = ""
        for row in log.splitlines():
            if row.startswith("@"):
                commit = row[1:]
            elif row.endswith(".md"):
                print(f"{commit[:10]}  {make_id(repo, Path(row))}  ({commit[11:]})")


def parser() -> argparse.ArgumentParser:
    top = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    commands = top.add_subparsers(dest="command", required=True)

    def add(name: str, summary: str) -> argparse.ArgumentParser:
        return commands.add_parser(name, help=summary, description=summary)

    for name, summary in (("list", "the board"), ("next", "what to pick up")):
        sub = add(name, summary)
        sub.add_argument("--repo", help="one repository of several")
        sub.add_argument("--json", action="store_true")
        if name == "next":
            sub.add_argument("-n", type=int, default=1)
        else:
            sub.add_argument("--why", action="store_true", help="the reason under each item")
            sub.add_argument("--status", choices=STATUSES)
            sub.add_argument("--all", action="store_true", help="parked items too")
    find = add("find", "items that hold every word")
    find.add_argument("words", nargs="+")
    find.add_argument("--json", action="store_true")
    add("show", "one item in full").add_argument("id", help="an id, or an index")
    new = add("new", "log an idea")
    new.add_argument("id", help="<repository that has to change>/<file-name>")
    new.add_argument("--title", required=True)
    new.add_argument("--why", required=True, help="one sentence: why it is worth doing")
    new.add_argument("--type", required=True, choices=TYPES)
    new.add_argument("--priority", choices=PRIORITIES, help="left out: trust medium, else low")
    new.add_argument("--by", default="owner", help="the repository that needs it, or owner")
    change_ = add("set", "change fields; the index follows")
    change_.add_argument("id")
    change_.add_argument("pairs", nargs="+", metavar="field=value")
    begin = add("start", "claim a ready item")
    begin.add_argument("id")
    begin.add_argument("--by", required=True, help="the branch or person doing it")
    add("stop", "give a claimed item back").add_argument("id")
    finish = add("done", "delete an item whose criteria are met")
    finish.add_argument("id")
    finish.add_argument("--follow-up", help="the consumer's item, or none")
    add("shipped", "closed items, from Git").add_argument("--since", default="30 days ago")
    add("check", "refuse an item that breaks a rule")
    return top


def run(
    args: argparse.Namespace,
    roots: dict[str, Path],
    names: Collection[str],
    colors: dict[str, str],
) -> int:
    items = load(roots)
    if args.command == "check":
        problems = check(items, roots, names)
        print("\n".join(problems) or f"backlog: ok, {len(items)} items")
        return 1 if problems else 0
    if args.command == "shipped":
        print_shipped(roots, args.since)
        return 0
    if args.command == "new":
        values = {k: getattr(args, k) for k in ("title", "why", "type", "by")}
        values["priority"] = args.priority or ("medium" if args.type == "trust" else "low")
        values["created"] = date.today().isoformat()
        path = new_item(args.id, roots, values)
        before, items = check(items, roots, names), load(roots)
        if broken := [p for p in check(items, roots, names) if p not in before]:
            path.unlink()  # written a moment ago by this call
            raise BacklogError("not logged:\n  " + "\n  ".join(broken))
        print(position(args.id, items))
        print(f"Replace each TODO in {path}")
        print("Then, if an agent could start from the file alone: set status=ready effort=S|M|L")
        return 0
    if args.command == "find":
        words = [w.lower() for w in args.words]
        hits = [
            i
            for i in items
            if all(w in f"{i.id} {i.title} {i.text('why')} {i.body}".lower() for w in words)
        ]
        print_items(items, [i for i in order(items) if i in hits], args.json, True, colors)
        return 0
    if args.command in ("list", "next"):
        if args.repo is not None and args.repo not in roots:
            raise BacklogError(f"no repository `{args.repo}` here. Known: {', '.join(roots)}")
        shown = [i for i in order(items) if args.repo in (None, i.repo)]
        if args.command == "next":
            able = [i for i in shown if i.text("status") == "ready"]
            shown = [i for i in able if not open_dependencies(i, items)][: args.n]
        elif args.status:
            shown = [i for i in shown if i.text("status") == args.status]
        elif not args.all:
            shown = [i for i in shown if i.text("status") != "parked"]
        print_items(items, shown, args.json, args.command == "next" or args.why, colors)
        return 0

    if args.command == "show" and args.id.isdigit():
        ids = {n: id for id, n in numbers(items).items()}
        args.id = ids.get(int(args.id), args.id)
    item = pick(items, args.id)
    if args.command == "show":
        print(f"{item.path}\n{item.path.read_text(encoding='utf-8')}")
    elif args.command == "set":
        change(item, items, roots, args.pairs, names)
        print(position(item.id, load(roots)))
    elif args.command == "start":
        start(item, items, args.by, date.today())
        print(f"{item.id} is yours. Read it in full: {item.path}")
    elif args.command == "stop":
        if item.text("status") != "in-progress":
            raise BacklogError(f"{item.id} is {item.text('status')}, not in progress")
        rewrite(item, {"status": "ready", "claimed": None})
        print(f"{item.id} is ready again. Write in it what you learned.")
    else:
        close(item, items, roots[item.repo], args.follow_up)
        print(f"{item.id} is closed. Commit the deletion with the change that shipped it.")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")  # an item may hold any letter, on Windows too
    try:
        names, colors = read_config()
        roots = find_roots(Path.cwd(), names)
        if missing := [name for name in names if name not in roots]:
            print(f"Not checked out here, so not read: {', '.join(missing)}", file=sys.stderr)
        return run(args, roots, names, colors)
    except BacklogError as error:
        print(f"backlog: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
