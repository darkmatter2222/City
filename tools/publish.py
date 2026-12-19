#!/usr/bin/env python3
"""Safe, serialized git publisher for the City Destruction agents.

All three agents share one working tree. This tool:

* only stages/commits the explicit ``--paths`` you pass (so another agent's
  half-finished files are never swept into your commit),
* enforces per-agent write scopes (in particular, only Developer may publish
  ``index.html``),
* serializes commit + push with ``.team/git.lock``,
* commits with a path-limited commit and pushes to the tracking remote,
  rebasing with autostash only if the remote moved ahead.

Usage:
  python tools/publish.py --agent developer --message "Add X" --paths index.html logs/developer.md
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import (  # noqa: E402
    AGENTS,
    GIT_LOCK,
    ROOT,
    LockTimeout,
    die,
    file_lock,
)

WRITE_SCOPES = {
    "developer": ("index.html", "logs/developer.md"),
    "quality": (
        "tools/observe.cjs",
        "tools/observe.py",
        "tools/_browser.cjs",
        "tools/regression.cjs",
        "tools/gate.mjs",
        "tools/tests/",
        "logs/quality.md",
    ),
    "innovator": ("docs/", "logs/innovator.md", "README.md"),
}

FORBIDDEN_PREFIXES = (".git/", ".team/", "artifacts/", "tools/node_modules/", "node_modules/")
FORBIDDEN_EXACT = {".git", ".team", "artifacts", "tools/node_modules", "node_modules"}


def run(cmd, *, timeout=180, env=None):
    merged_env = os.environ.copy()
    merged_env.setdefault("GIT_TERMINAL_PROMPT", "0")
    if env:
        merged_env.update(env)
    return subprocess.run(
        cmd,
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        env=merged_env,
    )


def normalize_path(raw: str) -> str:
    path = raw.replace("\\", "/").strip()
    while path.startswith("./"):
        path = path[2:]
    if not path:
        die("empty path in --paths")
    if path.startswith("/") or (len(path) > 1 and path[1] == ":"):
        die(f"absolute paths are not allowed: {raw}")
    candidate = (ROOT / path).resolve()
    try:
        rel = candidate.relative_to(ROOT).as_posix()
    except ValueError:
        die(f"path escapes repository: {raw}")
    if rel in FORBIDDEN_EXACT or any(rel.startswith(prefix) for prefix in FORBIDDEN_PREFIXES):
        die(f"refusing to publish ignored/runtime path: {rel}")
    return rel


def path_allowed(agent: str, rel: str) -> bool:
    for scope in WRITE_SCOPES[agent]:
        if scope.endswith("/"):
            if rel.startswith(scope):
                return True
        elif rel == scope:
            return True
    return False


def validate_paths(agent: str, raw_paths: list[str]) -> list[str]:
    seen = []
    for raw in raw_paths:
        rel = normalize_path(raw)
        if not path_allowed(agent, rel):
            allowed = ", ".join(WRITE_SCOPES[agent])
            die(
                f"{agent} is not allowed to publish '{rel}'. "
                f"Allowed scope for {agent}: {allowed}. "
                "Report cross-scope changes through tools/board.py instead."
            )
        if not (ROOT / rel).exists():
            die(f"path does not exist: {rel}")
        if rel not in seen:
            seen.append(rel)
    return seen


def git(*args, **kwargs):
    return run(["git", *args], **kwargs)


def ensure_remote(branch: str) -> str:
    upstream = git("rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}")
    if upstream.returncode == 0 and upstream.stdout.strip():
        return upstream.stdout.strip()
    remote = git("remote")
    remotes = [r.strip() for r in remote.stdout.splitlines() if r.strip()]
    if "upstream" in remotes:
        return f"upstream/{branch}"
    if "origin" in remotes:
        return f"origin/{branch}"
    die("no git remote configured (expected 'upstream' or 'origin')")
    raise AssertionError


def publish(agent: str, message: str, paths: list[str], dry_run: bool = False) -> int:
    status = git("status", "--porcelain", "--", *paths)
    if status.returncode != 0:
        die(f"git status failed: {status.stderr.strip()}")
    if not status.stdout.strip():
        print(f"Nothing to publish for {agent} in: {', '.join(paths)}")
        return 0

    if dry_run:
        print(f"[dry-run] Would commit paths: {', '.join(paths)}")
        print(f"[dry-run] Message: {message}")
        print(status.stdout.rstrip())
        return 0

    add = git("add", "--", *paths)
    if add.returncode != 0:
        die(f"git add failed: {add.stderr.strip() or add.stdout.strip()}")

    branch_res = git("rev-parse", "--abbrev-ref", "HEAD")
    branch = branch_res.stdout.strip() or "main"
    upstream = ensure_remote(branch)
    full_message = f"{message}\n\nAgent: {agent}"

    commit = git("commit", "-m", full_message, "--", *paths)
    if commit.returncode != 0:
        combined = (commit.stdout + "\n" + commit.stderr).strip()
        if "nothing to commit" in combined.lower() or "no changes added" in combined.lower():
            print(f"Nothing to publish for {agent} (no staged changes in: {', '.join(paths)})")
            return 0
        die(f"git commit failed: {combined}")

    commit_hash = git("rev-parse", "--short", "HEAD").stdout.strip()
    subject = git("log", "-1", "--pretty=%s").stdout.strip()

    push = git("push", "upstream" if upstream.startswith("upstream/") else "origin", branch, timeout=180)
    if push.returncode != 0:
        # Another commit may exist on the remote (e.g. pushed from another clone).
        # Rebase our commit safely on top of it, keeping unrelated local edits stashed.
        pull = git("pull", "--rebase", "--autostash", timeout=180)
        if pull.returncode != 0:
            git("rebase", "--abort", timeout=60)
            die(f"git push failed ({push.stderr.strip()}); rebase also failed: {pull.stderr.strip() or pull.stdout.strip()}")
        remote_name = "upstream" if upstream.startswith("upstream/") else "origin"
        push = git("push", remote_name, branch, timeout=180)
        if push.returncode != 0:
            die(f"git push failed after rebase: {push.stderr.strip() or push.stdout.strip()}")

    print(f"Published {commit_hash} [{agent}] {subject}")
    print(f"  files: {', '.join(paths)}")
    print(f"  pushed to {upstream}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Commit and push only your files, safely and serially.")
    parser.add_argument("--agent", required=True, choices=AGENTS)
    parser.add_argument("--message", "-m", required=True, help="commit message")
    parser.add_argument("--paths", nargs="+", required=True, help="explicit files/directories to commit")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    paths = validate_paths(args.agent, args.paths)
    if not args.message.strip():
        die("--message cannot be empty")

    try:
        with file_lock(GIT_LOCK, timeout=120, stale_after=300):
            return publish(args.agent, args.message.strip(), paths, dry_run=args.dry_run)
    except LockTimeout as exc:
        die(str(exc))
    except subprocess.TimeoutExpired as exc:
        die(f"git command timed out: {exc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
