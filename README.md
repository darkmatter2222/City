# City Destruction

A single-file, open-world 3D city destruction game. Open `index.html` directly
in a modern browser — no build step, no server, no external assets. Everything
(Three.js runtime, geometry, textures, audio, physics, AI, weapons, HUD) lives
in that one file.

## Repository layout

```text
index.html                 The entire game (single-file rule)
goals/
  developer.md             Mastergoal contract — Developer agent (sole writer of index.html)
  quality.md               Mastergoal contract — Quality agent (tests, visual/regression QA)
  innovator.md             Mastergoal contract — Innovator agent (ideas, specs, roadmap)
logs/
  developer.md             Developer journal (tail-read only)
  quality.md               Quality journal
  innovator.md             Innovator journal
  archive-progress.md      Legacy single-agent PROGRESS.md history
docs/
  ROADMAP.md               Living priorities/backlog curated by Innovator
team/
  README.md                Team roles, board schema and rules
  board.seed.json          Seed assignments copied into .team/board.json on first use
tools/
  board.py                 JSON message board CLI (stdlib Python)
  publish.py               Scope-enforced, lock-serialized commit+push helper
  observe.py / observe.cjs Safe headless screenshot + state observation
  regression.cjs           Input-free headless gameplay smoke test
  gate.mjs                 Repo/game integrity gate (also the mastergoal check)
  _common.py/_browser.cjs  Shared lock/browser helpers
  README.md                Tool usage details
designs/
  Samurai-Frame-Study.html Reference weapon motion study (not loaded at runtime)
artifacts/                 Runtime screenshots/state dumps (gitignored)
.team/                     Live board + tool locks (gitignored)
```

## Running the three-agent team

1. Install the tooling once: `cd tools && npm ci`.
2. Open **three separate OpenCode sessions** in this repository, each with an
   image-capable model and normal shell/edit permissions (and PNG image reading
   allowed — the global OpenCode config already allows `*.png`/`*.jpg`).
3. In each session start its forever goal:

   ```text
   /goal forever goals/developer.md
   /goal forever goals/quality.md
   /goal forever goals/innovator.md
   ```

4. Leave them running. Do not start the old `goal.md`/`goalp.md`; they were
   replaced by this team setup.

How the loop works:

- **Developer** only acts on open `task`/`bug` board items assigned to it, fixes
  or builds one complete thing in `index.html`, verifies with the gate,
  regression and safe screenshots, logs, publishes, and asks Quality to verify.
- **Quality** only acts on assigned QA/bug requests, runs the safe headless
  tools, judges screenshots and state metrics, files reproducible bugs for
  Developer and feedback for Innovator, then reports.
- **Innovator** continuously curates `docs/ROADMAP.md`, reads QA feedback and
  screenshots, and keeps a small pipeline of high-impact specs assigned to
  Developer (max 2 open at once).

All three coordinate through the Python mailbox tool (`python tools/board.py`)
and never ask the user questions — the user is not present. See
`team/README.md` and `tools/README.md` for commands, write scopes and safety
rules.

## Keeping the UI responsive while agents look at the game

`python tools/observe.py` launches Chromium **fully headless and offscreen**,
muted, below-normal priority, at 960×540, never sends mouse/keyboard input and
never triggers pointer lock (`index.html?observe=1`), holds a global single-
browser lock, has a hard timeout and always closes the browser. Agents then
Read the resulting PNG in `artifacts/` (or use `--ascii` stats as a fallback).
All artifacts and coordination state are gitignored so the repo stays clean.

## Publishing

Agents publish frequently through `python tools/publish.py --agent ... --paths ...`,
which commits only their own in-scope files and serializes pushes. Never commit
`.team/`, `artifacts/`, or `tools/node_modules/`.

## Verification commands

```sh
node tools/gate.mjs
node tools/regression.cjs
python tools/observe.py --scenario street --out artifacts/street.png
python tools/board.py status
```
