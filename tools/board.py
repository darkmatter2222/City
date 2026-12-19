#!/usr/bin/env python3
"""JSON mailbox / task board shared by the Developer, Quality and Innovator agents.

State lives in ``.team/board.json`` (gitignored) and is seeded from
``team/board.seed.json`` on first use. Every mutation is serialized with a
lock file and written atomically, so multiple agents can safely share one
working tree.

Run ``python tools/board.py --help`` for commands.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import (  # noqa: E402
    AGENTS,
    ALL_ROLES,
    BOARD_FILE,
    BOARD_LOCK,
    BOARD_SEED,
    MESSAGE_TYPES,
    PRIORITIES,
    PRIORITY_ORDER,
    SENDERS,
    LockTimeout,
    die,
    file_lock,
    utc_now,
)

SCHEMA_VERSION = 1


def empty_board() -> dict:
    return {"schema": SCHEMA_VERSION, "next_id": 1, "messages": []}


def load_board() -> dict:
    if not BOARD_FILE.exists():
        board = empty_board()
        if BOARD_SEED.exists():
            seed = json.loads(BOARD_SEED.read_text(encoding="utf-8"))
            messages = seed.get("messages", [])
            board["messages"] = messages
            max_id = max((int(m.get("id", 0)) for m in messages), default=0)
            board["next_id"] = max(int(seed.get("next_id", 1)), max_id + 1)
        atomic_save(board)
        return board
    try:
        board = json.loads(BOARD_FILE.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        die(f"board file {BOARD_FILE} is not valid JSON: {exc}")
    if not isinstance(board, dict) or not isinstance(board.get("messages"), list):
        die(f"board file {BOARD_FILE} has an unexpected shape; run tools/gate.mjs")
    board.setdefault("schema", SCHEMA_VERSION)
    board.setdefault("next_id", max((int(m.get("id", 0)) for m in board["messages"]), default=0) + 1)
    return board


def atomic_save(board: dict) -> None:
    BOARD_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp = BOARD_FILE.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(board, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, BOARD_FILE)


def run_locked(fn, mutate=False):
    with file_lock(BOARD_LOCK):
        board = load_board()
        result = fn(board)
        if mutate:
            atomic_save(board)
        return result


def find_message(board: dict, msg_id: int) -> dict:
    for msg in board["messages"]:
        if int(msg.get("id", -1)) == msg_id:
            return msg
    die(f"message #{msg_id} not found")
    raise AssertionError


def is_actionable_for(msg: dict, agent: str) -> bool:
    """Open work addressed to ``agent`` (or broadcast), not authored by them."""
    if msg.get("from") == agent:
        return False
    recipients = msg.get("to", [])
    return agent in recipients or "all" in recipients


def priority_key(msg: dict):
    return (PRIORITY_ORDER.get(msg.get("priority", "normal"), 1), int(msg.get("id", 0)))


def format_short(msg: dict) -> str:
    status = msg.get("status", "open")
    claimed = f" claimed_by={msg['claimed_by']}" if msg.get("claimed_by") else ""
    related = f" related={msg['related']}" if msg.get("related") else ""
    recipients = ",".join(msg.get("to", []))
    return (
        f"#{msg.get('id')} [{str(msg.get('priority', 'normal')).upper()}] "
        f"[{msg.get('type', 'note')}/{status}] {msg.get('from')} -> {recipients}{claimed}{related} | "
        f"{msg.get('subject', '')}"
    )


def format_preview(msg: dict, width: int = 180) -> str:
    body = " ".join(str(msg.get("body", "")).split())
    if len(body) > width:
        body = body[: width - 1] + "…"
    return f"{format_short(msg)}\n    {body}"


def format_full(msg: dict) -> str:
    lines = [
        f"Message #{msg.get('id')}  created {msg.get('created_at')}  updated {msg.get('updated_at')}",
        f"From: {msg.get('from')}  To: {', '.join(msg.get('to', []))}  Type: {msg.get('type')}  Priority: {msg.get('priority')}",
        f"Status: {msg.get('status')}" + (f"  claimed_by: {msg.get('claimed_by')} at {msg.get('claimed_at')}" if msg.get("claimed_by") else ""),
    ]
    if msg.get("related"):
        lines.append(f"Related: {msg.get('related')}")
    lines.append(f"Subject: {msg.get('subject')}")
    lines.append("")
    lines.append(str(msg.get("body", "")))
    if msg.get("resolution"):
        lines.append("")
        lines.append(f"Resolution ({msg.get('done_by')} at {msg.get('done_at')}): {msg.get('resolution')}")
    replies = msg.get("replies") or []
    if replies:
        lines.append("")
        lines.append(f"Replies ({len(replies)}):")
        for reply in replies:
            lines.append(f"  - [{reply.get('ts')}] {reply.get('from')}: {reply.get('body')}")
    return "\n".join(lines)


def parse_recipients(raw: str) -> list[str]:
    items = [p.strip().lower() for p in raw.replace(";", ",").split(",") if p.strip()]
    if not items:
        die("--to requires at least one recipient")
    for item in items:
        if item not in ALL_ROLES:
            die(f"unknown recipient '{item}' (use: {', '.join(ALL_ROLES)})")
    return items


def read_text_arg(body: str | None, body_file: str | None, flag: str = "--body") -> str:
    if body is not None and body_file is not None:
        die(f"pass either {flag} or --body-file, not both")
    if body_file is not None:
        try:
            return Path(body_file).read_text(encoding="utf-8")
        except OSError as exc:
            die(f"cannot read --body-file: {exc}")
    if body is None or not body.strip():
        die(f"{flag} text is required (or use --body-file - to read stdin)")
    if body == "-":
        return sys.stdin.read()
    return body


# ---------------------------------------------------------------------------
# commands
# ---------------------------------------------------------------------------

def cmd_init(_args):
    def fn(board):
        return len(board["messages"])
    count = run_locked(fn, mutate=False)  # load_board seeds if missing
    print(f"Board ready: {BOARD_FILE} ({count} seeded messages)")


def cmd_send(args):
    recipients = parse_recipients(args.to)
    sender = args.sender.lower()
    if sender not in SENDERS:
        die(f"unknown sender '{sender}' (use: {', '.join(SENDERS)})")
    msg_type = args.type.lower()
    if msg_type not in MESSAGE_TYPES:
        die(f"unknown type '{msg_type}' (use: {', '.join(MESSAGE_TYPES)})")
    priority = args.priority.lower()
    if priority not in PRIORITIES:
        die(f"unknown priority '{priority}' (use: {', '.join(PRIORITIES)})")
    body = read_text_arg(args.body, args.body_file)

    def fn(board):
        now = utc_now()
        msg_id = int(board.get("next_id", 1))
        msg = {
            "id": msg_id,
            "created_at": now,
            "updated_at": now,
            "from": sender,
            "to": recipients,
            "type": msg_type,
            "priority": priority,
            "subject": args.subject.strip(),
            "body": body.strip(),
            "status": "open",
            "claimed_by": None,
            "claimed_at": None,
            "done_by": None,
            "done_at": None,
            "resolution": None,
            "related": args.related,
            "replies": [],
        }
        board["messages"].append(msg)
        board["next_id"] = msg_id + 1
        return msg

    msg = run_locked(fn, mutate=True)
    print(f"Posted #{msg['id']} [{msg['priority']}/{msg['type']}] {msg['from']} -> {','.join(msg['to'])}: {msg['subject']}")
    print(f"  inbox: python tools/board.py inbox --agent {msg['to'][0] if msg['to'][0] != 'all' else 'developer'}")


def cmd_inbox(args):
    agent = args.agent.lower()
    if agent not in AGENTS:
        die(f"unknown agent '{agent}' (use: {', '.join(AGENTS)})")

    def fn(board):
        msgs = []
        for msg in board["messages"]:
            if not is_actionable_for(msg, agent):
                continue
            if not args.all and msg.get("status") == "done":
                continue
            if args.type and msg.get("type") != args.type:
                continue
            if args.status and msg.get("status") != args.status:
                continue
            msgs.append(msg)
        msgs.sort(key=priority_key)
        return msgs[-args.limit :] if args.limit else msgs

    msgs = run_locked(fn)
    if args.json:
        print(json.dumps(msgs, indent=2, ensure_ascii=False))
        return
    if not msgs:
        print(f"No{' matching' if args.type or args.status else ''} messages for {agent}. (Idle: no assigned work.)")
        return
    print(f"Inbox for {agent} ({len(msgs)} message{'s' if len(msgs) != 1 else ''}):")
    for msg in msgs:
        print(format_preview(msg, width=args.preview))


def cmd_recent(args):
    def fn(board):
        all_msgs = list(board["messages"])
        if args.agent:
            agent = args.agent.lower()
            all_msgs = [m for m in all_msgs if m.get("from") == agent or agent in m.get("to", []) or "all" in m.get("to", [])]
        if args.since:
            all_msgs = [m for m in all_msgs if int(m.get("id", 0)) > args.since]
        return all_msgs[-args.limit :]

    msgs = run_locked(fn)
    if args.json:
        print(json.dumps(msgs, indent=2, ensure_ascii=False))
        return
    if not msgs:
        print("Board is empty.")
        return
    print(f"Last {len(msgs)} board message{'s' if len(msgs) != 1 else ''} (oldest first):")
    for msg in msgs:
        if args.full:
            print(format_full(msg))
            print("-" * 72)
        else:
            print(format_preview(msg, width=args.preview))


def cmd_show(args):
    def fn(board):
        return find_message(board, args.id)
    print(format_full(run_locked(fn)))


def cmd_claim(args):
    agent = args.agent.lower()
    if agent not in AGENTS:
        die(f"unknown agent '{agent}'")

    def fn(board):
        msg = find_message(board, args.id)
        if msg.get("status") == "done":
            die(f"message #{args.id} is already done")
        if not is_actionable_for(msg, agent):
            die(f"message #{args.id} is not addressed to {agent}")
        claimed_by = msg.get("claimed_by")
        if claimed_by and claimed_by != agent:
            die(f"message #{args.id} is already claimed by {claimed_by}")
        msg["claimed_by"] = agent
        msg["claimed_at"] = msg.get("claimed_at") or utc_now()
        msg["status"] = "claimed"
        msg["updated_at"] = utc_now()
        return msg

    msg = run_locked(fn, mutate=True)
    print(f"Claimed #{msg['id']} as {agent}: {msg['subject']}")


def cmd_reply(args):
    sender = args.sender.lower()
    if sender not in SENDERS:
        die(f"unknown sender '{sender}'")
    body = read_text_arg(args.body, args.body_file)

    def fn(board):
        msg = find_message(board, args.id)
        now = utc_now()
        msg.setdefault("replies", []).append({"ts": now, "from": sender, "body": body.strip()})
        msg["updated_at"] = now
        if args.reopen:
            msg["status"] = "open"
            msg["claimed_by"] = None
            msg["claimed_at"] = None
            msg["done_by"] = None
            msg["done_at"] = None
        return msg

    msg = run_locked(fn, mutate=True)
    print(f"Replied to #{msg['id']} as {sender}" + (" (reopened)" if args.reopen else ""))


def cmd_done(args):
    agent = args.agent.lower()
    if agent not in AGENTS:
        die(f"unknown agent '{agent}'")
    note = None
    if args.note is not None or args.note_file is not None:
        note = read_text_arg(args.note, args.note_file, flag="--note")

    def fn(board):
        msg = find_message(board, args.id)
        if msg.get("status") == "done":
            return msg
        claimed_by = msg.get("claimed_by")
        if claimed_by and claimed_by != agent:
            die(f"message #{args.id} is claimed by {claimed_by}, not {agent}")
        if not claimed_by and not is_actionable_for(msg, agent):
            die(f"message #{args.id} is not addressed to {agent}")
        now = utc_now()
        msg["status"] = "done"
        msg["done_by"] = agent
        msg["done_at"] = now
        msg["updated_at"] = now
        if note:
            msg["resolution"] = note.strip()
        return msg

    msg = run_locked(fn, mutate=True)
    print(f"Marked #{msg['id']} done by {agent}: {msg['subject']}")


def cmd_reopen(args):
    agent = args.agent.lower()
    if agent not in AGENTS:
        die(f"unknown agent '{agent}'")

    def fn(board):
        msg = find_message(board, args.id)
        msg["status"] = "open"
        msg["claimed_by"] = None
        msg["claimed_at"] = None
        msg["done_by"] = None
        msg["done_at"] = None
        msg["updated_at"] = utc_now()
        return msg

    msg = run_locked(fn, mutate=True)
    print(f"Reopened #{msg['id']} for {agent}: {msg['subject']}")


def cmd_status(_args):
    def fn(board):
        return board
    board = run_locked(fn)
    messages = board["messages"]
    print(f"Board: {BOARD_FILE}")
    print(f"Messages: {len(messages)} total | open={sum(1 for m in messages if m.get('status') == 'open')} "
          f"claimed={sum(1 for m in messages if m.get('status') == 'claimed')} "
          f"done={sum(1 for m in messages if m.get('status') == 'done')}")
    for agent in AGENTS:
        actionable = [m for m in messages if is_actionable_for(m, agent) and m.get("status") in ("open", "claimed")]
        open_unclaimed = [m for m in actionable if m.get("status") == "open"]
        mine = [m for m in actionable if m.get("claimed_by") == agent]
        ids = ", ".join(f"#{m['id']}" for m in sorted(actionable, key=priority_key)) or "-"
        print(f"  {agent:9s} actionable={len(actionable)} open={len(open_unclaimed)} claimed_by_self={len(mine)} ids={ids}")


def cmd_wait(args):
    agent = args.agent.lower()
    if agent not in AGENTS:
        die(f"unknown agent '{agent}'")
    deadline = time.time() + args.timeout
    while True:
        def fn(board):
            msgs = [
                m for m in board["messages"]
                if is_actionable_for(m, agent) and m.get("status") == "open"
            ]
            msgs.sort(key=priority_key)
            return msgs

        msgs = run_locked(fn)
        if msgs:
            if args.json:
                print(json.dumps(msgs, indent=2, ensure_ascii=False))
            else:
                print(f"New work for {agent} ({len(msgs)}):")
                for msg in msgs:
                    print(format_preview(msg, width=180))
            return
        if time.time() >= deadline:
            if args.json:
                print(json.dumps({"timeout": True, "agent": agent, "messages": []}))
            else:
                print(f"WAIT_TIMEOUT: no open work assigned to {agent} after {args.timeout:g}s.")
            return
        time.sleep(min(args.poll, max(0.1, deadline - time.time())))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="board.py",
        description="JSON message board / task inbox for the City Destruction agent team.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("init", help="create .team/board.json from the seed if needed")
    p.set_defaults(func=cmd_init)

    p = sub.add_parser("send", help="post a new message / assignment")
    p.add_argument("--from", dest="sender", required=True, help=f"sender ({', '.join(SENDERS)})")
    p.add_argument("--to", required=True, help=f"recipient(s), comma separated ({', '.join(ALL_ROLES)})")
    p.add_argument("--type", default="task", help=f"message type ({', '.join(MESSAGE_TYPES)})")
    p.add_argument("--priority", default="normal", help=f"high|normal|low")
    p.add_argument("--subject", required=True)
    p.add_argument("--body", help="message body (use '-' to read stdin)")
    p.add_argument("--body-file", help="read body from a UTF-8 file")
    p.add_argument("--related", help="optional commit hash / file / feature reference")
    p.set_defaults(func=cmd_send)

    p = sub.add_parser("inbox", help="list messages assigned to an agent")
    p.add_argument("--agent", required=True)
    p.add_argument("--all", action="store_true", help="include done messages")
    p.add_argument("--type", help="filter by type")
    p.add_argument("--status", choices=["open", "claimed", "done"])
    p.add_argument("--limit", type=int, default=30)
    p.add_argument("--preview", type=int, default=180)
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_inbox)

    p = sub.add_parser("recent", help="show the last N board messages (catch-up view)")
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--agent", help="only messages involving this agent")
    p.add_argument("--since", type=int, help="only messages with id greater than N")
    p.add_argument("--full", action="store_true")
    p.add_argument("--preview", type=int, default=180)
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_recent)

    p = sub.add_parser("show", help="show one message with its replies")
    p.add_argument("--id", type=int, required=True)
    p.set_defaults(func=cmd_show)

    p = sub.add_parser("claim", help="claim an assigned message before working on it")
    p.add_argument("--agent", required=True)
    p.add_argument("--id", type=int, required=True)
    p.set_defaults(func=cmd_claim)

    p = sub.add_parser("reply", help="append a reply to a message")
    p.add_argument("--agent", "--from", dest="sender", required=True)
    p.add_argument("--id", type=int, required=True)
    p.add_argument("--body", help="reply text (use '-' for stdin)")
    p.add_argument("--body-file")
    p.add_argument("--reopen", action="store_true", help="reopen the message")
    p.set_defaults(func=cmd_reply)

    p = sub.add_parser("done", help="mark an assigned message done (with optional resolution note)")
    p.add_argument("--agent", required=True)
    p.add_argument("--id", type=int, required=True)
    p.add_argument("--note", help="resolution note (use '-' for stdin)")
    p.add_argument("--note-file")
    p.set_defaults(func=cmd_done)

    p = sub.add_parser("reopen", help="reopen a message for more work")
    p.add_argument("--agent", required=True)
    p.add_argument("--id", type=int, required=True)
    p.set_defaults(func=cmd_reopen)

    p = sub.add_parser("status", help="summary counts per agent")
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("wait", help="wait until open work is assigned to an agent")
    p.add_argument("--agent", required=True)
    p.add_argument("--timeout", type=float, default=60)
    p.add_argument("--poll", type=float, default=2)
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_wait)

    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        args.func(args)
    except LockTimeout as exc:
        die(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
