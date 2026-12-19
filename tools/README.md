# Tools

Development and coordination tools for City Destruction. The game itself is
still only `../index.html`; nothing in this folder is loaded at runtime.

One-time setup for headless observation/regression (already cached browsers are
reused; run `npx playwright install chromium` if Playwright reports a missing
browser):

```sh
cd tools
npm ci
```

## Message board — `board.py`

Stdlib-only Python CLI wrapping the JSON mailbox at `.team/board.json`
(gitignored, auto-seeded from `team/board.seed.json`). Safe for concurrent use —
writes are lock-protected and atomic. See `team/README.md` for message schema
and team rules.

```sh
python tools/board.py inbox --agent developer
python tools/board.py inbox --agent quality --json
python tools/board.py claim --agent developer --id 2
python tools/board.py reply --agent developer --id 2 --body "Fixed in ..."
python tools/board.py done --agent developer --id 2 --note "What shipped + verification"
python tools/board.py send --from developer --to quality --type qa_request --priority high \
  --subject "Verify X" --body "Commit <sha>; run python tools/observe.py ..." --related "<sha>"
python tools/board.py send --from quality --to developer --type bug --priority high \
  --subject "Bug: ..." --body "Steps / evidence / expected vs actual"
python tools/board.py recent --limit 20
python tools/board.py show --id 2
python tools/board.py status
python tools/board.py wait --agent developer --timeout 60
```

If your inbox has no actionable work, run `wait` once and then end your turn
idle — do not edit files or invent work.

## Safe publisher — `publish.py`

Commits **only** the explicit files you pass and pushes to the tracking remote
(`upstream`), serialized by `.team/git.lock` across all agents.

```sh
python tools/publish.py --agent developer --message "Fix ..." --paths index.html logs/developer.md
python tools/publish.py --agent quality  --message "QA report ..." --paths logs/quality.md
python tools/publish.py --agent innovator --message "Roadmap ..." --paths docs/ROADMAP.md logs/innovator.md
```

Per-agent write scopes are enforced:

| Agent | Publishable paths |
| --- | --- |
| developer | `index.html`, `logs/developer.md` |
| quality | `tools/observe.cjs`, `tools/observe.py`, `tools/_browser.cjs`, `tools/regression.cjs`, `tools/gate.mjs`, `tools/tests/`, `logs/quality.md` |
| innovator | `docs/`, `logs/innovator.md`, `README.md` |

Never run raw `git commit`/`git push` or `git add -A` — other agents' unfinished
files share this working tree. If a `goals/*.md` file or another agent's file
needs changing, describe it on the board instead.

## Safe image observation — `observe.py` / `observe.cjs`

Headless-only Chromium capture that never touches the user's display, pointer,
mouse or keyboard. It loads `index.html?observe=1` (so the game skips audio and
never calls `requestPointerLock`), drives the game only through
`window.__city` JS APIs, runs muted/offscreen at low CPU priority, enforces one
browser at a time via `.team/observe.lock`, has a hard timeout, and always
closes browser processes. Prefer `observe.py` — it lowers process priority and
prints PNG pixel statistics.

```sh
python tools/observe.py --scenario street --out artifacts/dev-street.png
python tools/observe.py --scenario rain   --out artifacts/qa-rain.png
python tools/observe.py --scenario explosion --js "window.__city.look(0.4,-0.15)"
node tools/observe.cjs --list
```

Built-in scenarios: `title`, `street`, `rain`, `night`, `explosion`, `storm`,
`cryo`, `incendiary`, `blank`. `--js "CODE"` runs extra `window.__city` calls
after scenario setup (repeatable); `--wait MS` sets settle time. Output is a
PNG plus a `<name>.state.json` sidecar with summary + full `window.__city.state`
and console errors. Exit codes: `0` ok, `2` busy/usage, `3` timeout, `9` page or
console errors (image still saved).

**Seeing the image:** agents with image-capable models should use their Read
tool on the PNG path and describe honestly what they observe. If image reading
is blocked or the model is text-only, add `--ascii` to print a small brightness
preview plus luma statistics, and rely on the sidecar metrics.

Never use Playwright `click`, `keyboard`, `mouse`, hover, pointer lock, or a
non-headless browser. Never leave browsers running.

## Headless regression — `regression.cjs`

Input-free smoke test of the game through `window.__city` only (launcher,
sticky, detonation, reload, rocket, incendiary, movement, vehicle enter/drive/
exit, destruction, decals, zero errors). Uses the same lock/timeout/safety
policy as `observe`.

```sh
node tools/regression.cjs
```

## Repository gate — `gate.mjs`

Fast deterministic check used before every publish and as the mastergoal check
for all three agents: verifies required layout, root cleanliness, goal contract
blocks, board JSON validity, single-file game structure and inline script syntax.

```sh
node tools/gate.mjs
```
