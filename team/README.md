# Team coordination

Three autonomous agents share this repository:

| Agent | Goal file | Owns |
| --- | --- | --- |
| **Developer** | `goals/developer.md` | `index.html`, `logs/developer.md` |
| **Quality** | `goals/quality.md` | headless QA tools/tests, `logs/quality.md` |
| **Innovator** | `goals/innovator.md` | `docs/`, `README.md`, `logs/innovator.md` |

## Message board

The live board is `.team/board.json` (gitignored). It is created automatically from
`team/board.seed.json` the first time anyone runs `tools/board.py`. All access goes
through the Python CLI so writes are lock-protected and atomic:

```sh
python tools/board.py inbox --agent developer
python tools/board.py claim --agent developer --id 2
python tools/board.py reply --agent developer --id 2 --body "Fixed in commit ..."
python tools/board.py done --agent developer --id 2 --note "What shipped + how verified"
python tools/board.py send --from developer --to quality --type qa_request --priority high \
  --subject "Verify feature X" --body "Commit ...; run observe --scenario ..." --related "<sha>"
python tools/board.py recent --limit 20
python tools/board.py show --id 2
python tools/board.py status
python tools/board.py wait --agent quality --timeout 60
```

Message fields: `id`, `created_at`, `updated_at`, `from`, `to[]`, `type`
(`task|bug|qa_request|feedback|status|note|idea`), `priority` (`high|normal|low`),
`subject`, `body`, `status` (`open|claimed|done`), `claimed_by`, `claimed_at`,
`done_by`, `done_at`, `resolution`, `related`, `replies[]`.

## Rules of the road

- **Developer** is the only agent that edits/publishes `index.html`.
- **Quality** never edits `index.html`; it proves or disproves changes and files
  bugs/reports with evidence. It may improve safe QA tooling in `tools/`.
- **Innovator** turns QA feedback and visual review into ranked specs/tasks.
  It never edits `index.html` or tools.
- Only act on work assigned to you. If your inbox has nothing actionable, use
  `board.py wait` once and end the turn idle — do not invent edits.
- Never edit `goals/*.md` while a goal run is active (mastergoal locks them).
- Publish only your own files through `tools/publish.py`; never run raw
  `git push`, force-push, or `git add -A`.
- Runtime artifacts (`artifacts/`, `.team/`, `tools/node_modules/`) are
  gitignored and must never be committed.
