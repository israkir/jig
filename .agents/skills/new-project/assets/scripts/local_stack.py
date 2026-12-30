#!/usr/bin/env python3
"""Run the API and the web app in the background.

    local_stack.py up       start what is not running and wait until it answers
    local_stack.py status   show what runs and whether it answers
    local_stack.py down     stop what `up` started

Each service is the make target that also runs it in a terminal, so its settings stay in the
Makefile. `.stack/` holds the logs and the record of what was started. Nothing else is stopped.
"""

import json
import os
import signal
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
RUNTIME = ROOT / ".stack"
RECORD = RUNTIME / "processes.json"
READY_SECONDS = 120
STOP_SECONDS = 15
# name, make target, port, path that answers when it is ready
SERVICES = (
    ("api", "be-dev", {{api_port}}, "/api/health"),
    ("web", "fe-dev", {{web_port}}, "/api/health"),
)


class StackError(RuntimeError):
    """The stack cannot be started. The message says what to do."""


def output(*command: str) -> str:
    return subprocess.run(command, text=True, capture_output=True, check=False).stdout.strip()


def start_time(pid: int) -> str:
    return output("ps", "-p", str(pid), "-o", "lstart=")


def ours(item: dict[str, Any]) -> bool:
    """A reused pid has another start time, so another program is never taken for ours."""
    return bool(item["started"]) and start_time(item["pid"]) == item["started"]


def recorded() -> list[dict[str, Any]]:
    return json.loads(RECORD.read_text()) if RECORD.exists() else []


def record(items: list[dict[str, Any]]) -> None:
    scratch = RECORD.with_suffix(".new")
    scratch.write_text(json.dumps(items, indent=2) + "\n")
    os.replace(scratch, RECORD)


def answers(item: dict[str, Any]) -> bool:
    try:
        url = f"http://127.0.0.1:{item['port']}{item['path']}"
        with urllib.request.urlopen(url, timeout=10) as response:
            return response.status < 400
    except (urllib.error.URLError, OSError):
        return False


def launch(name: str, target: str, port: int, path: str) -> dict[str, Any]:
    # The flags of the make that runs this script are not for the one it starts.
    env = {k: v for k, v in os.environ.items() if k not in ("MAKEFLAGS", "MFLAGS", "MAKELEVEL")}
    with open(RUNTIME / f"{name}.log", "wb") as log:
        child = subprocess.Popen(
            ["make", "--no-print-directory", target],
            cwd=ROOT,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=log,
            stderr=subprocess.STDOUT,
            start_new_session=True,
        )
    return {
        "name": name,
        "pid": child.pid,
        "started": start_time(child.pid),
        "port": port,
        "path": path,
    }


def up() -> None:
    RUNTIME.mkdir(exist_ok=True)
    items = [item for item in recorded() if ours(item)]
    running = {item["name"] for item in items}
    missing = [service for service in SERVICES if service[0] not in running]
    for name, _, port, _ in missing:
        holder = output("lsof", "-nP", f"-iTCP:{port}", "-sTCP:LISTEN")
        if holder:
            raise StackError(f"Port {port} ({name}) is in use. Nothing was started.\n{holder}")
    for service in missing:
        items.append(launch(*service))
        record(items)
    deadline = time.monotonic() + READY_SECONDS
    for item in items:
        while not answers(item):
            if not ours(item):
                raise StackError(f"{item['name']} stopped. Read .stack/{item['name']}.log.")
            if time.monotonic() > deadline:
                raise StackError(f"{item['name']} does not answer. Read .stack/{item['name']}.log.")
            time.sleep(0.3)
    status()


def status() -> None:
    items = recorded()
    if not items:
        print("Nothing runs in the background. Start it with make stack-up.")
    for item in items:
        state = "stopped" if not ours(item) else "ok" if answers(item) else "does not answer"
        print(f"{item['name']:<5}{item['pid']:<8}http://127.0.0.1:{item['port']}  {state}")


def group_runs(item: dict[str, Any]) -> bool:
    return bool(output("pgrep", "-g", str(item["pid"])))


def signal_group(item: dict[str, Any], number: int) -> None:
    try:
        os.killpg(item["pid"], number)  # `up` makes each service the leader of its own group
    except ProcessLookupError:
        pass


def down() -> None:
    items = [item for item in recorded() if ours(item)]
    for item in items:
        signal_group(item, signal.SIGTERM)
    deadline = time.monotonic() + STOP_SECONDS
    while any(group_runs(item) for item in items) and time.monotonic() < deadline:
        time.sleep(0.2)
    for item in items:
        if group_runs(item):
            signal_group(item, signal.SIGKILL)
        print(f"Stopped {item['name']}.")
    RECORD.unlink(missing_ok=True)
    if not items:
        print("Nothing was running in the background.")


def main() -> int:
    actions = {"up": up, "status": status, "down": down}
    if len(sys.argv) != 2 or sys.argv[1] not in actions:
        print("Usage: local_stack.py up|status|down", file=sys.stderr)
        return 2
    try:
        actions[sys.argv[1]]()
    except StackError as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
