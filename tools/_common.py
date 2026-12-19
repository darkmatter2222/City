"""Shared helpers for City Destruction coordination tools (stdlib only)."""
from __future__ import annotations

import json
import os
import sys
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEAM_DIR = ROOT / ".team"
BOARD_FILE = TEAM_DIR / "board.json"
BOARD_SEED = ROOT / "team" / "board.seed.json"
BOARD_LOCK = TEAM_DIR / "board.lock"
GIT_LOCK = TEAM_DIR / "git.lock"
OBSERVE_LOCK = TEAM_DIR / "observe.lock"

AGENTS = ("developer", "quality", "innovator")
ALL_ROLES = AGENTS + ("all",)
SENDERS = AGENTS + ("system",)
MESSAGE_TYPES = ("task", "bug", "qa_request", "feedback", "status", "note", "idea")
PRIORITIES = ("high", "normal", "low")
PRIORITY_ORDER = {"high": 0, "normal": 1, "low": 2}


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def repo_root() -> Path:
    return ROOT


class LockTimeout(RuntimeError):
    pass


@contextmanager
def file_lock(path: Path, timeout: float = 15.0, stale_after: float = 120.0):
    """Cross-platform exclusive lock using an O_EXCL marker file.

    The marker stores the owner PID and acquisition time. Stale markers older
    than ``stale_after`` seconds are reclaimed so a crashed tool cannot wedge
    the workflow forever.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    deadline = time.time() + timeout
    fd = None
    while True:
        try:
            fd = os.open(str(path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            break
        except FileExistsError:
            try:
                age = time.time() - path.stat().st_mtime
                if age > stale_after:
                    try:
                        path.unlink()
                    except FileNotFoundError:
                        pass
                    continue
            except FileNotFoundError:
                continue
            if time.time() >= deadline:
                raise LockTimeout(
                    f"Timed out waiting for lock {path}. "
                    "Another agent is probably running this tool; retry shortly."
                )
            time.sleep(0.05)
    try:
        os.write(fd, json.dumps({"pid": os.getpid(), "at": utc_now()}).encode("utf-8"))
    finally:
        os.close(fd)
    try:
        yield
    finally:
        try:
            path.unlink()
        except FileNotFoundError:
            pass


def die(message: str, code: int = 1) -> "None":
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(code)
