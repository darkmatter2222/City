# Developer log

Append one terse entry per turn at the bottom: date/time, board message id,
what changed, how it was verified (gate/regression/observe image path + what
you saw), commit hash, and what QA should test. Read only the tail (~80 lines).


## 2026-12-19 19:00 — Bootstrap handoff (board #2 open for follow-up)
- Recovered the pre-existing uncommitted Incendiary Mortar work (slot 11 / index 10: projectile, impact blast, persistent fire zones, ignition chains, audio, viewmodel/wheel, bounded pools and `window.__city.state` counters) and added safe headless observation support: `?observe=1` (`OBSERVE_MODE`) skips audio init and pointer lock; extended `window.__city` with `reload`, `toggleDrive`, `weapon(i)`, `input(code, down)`, `setBloom`, `triggerStorm`, `state.observeMode`.
- Infrastructure commit: `bef485b` (goals, board, publisher, safe observe/regression/gate tools, clean repo layout); game commit: `45e5d4e`.
- Verified: `node tools/gate.mjs` PASS; `node tools/regression.cjs` PASS (launcher, sticky+detonation, reload, rocket, incendiary fire, movement, vehicle enter/drive/exit, explosion/destruction/decals; score 450, debris 117, scorches 6, craters 4, 0 browser errors). Deterministic waits added for slow software-WebGL headless timing; sticky test aims skyward so the detonation is outside self-damage range.
- Observed (bootstrap session could not Read PNGs due to harness image permission; used printed pixel stats + sidecar state only, so visual quality is NOT certified): title, street, rain, night, explosion, storm, cryo, incendiary all exited 0 with zero console/page errors. Samples: street 960x540 mean_luma 73.0; rain 42.7; night 19.4 (night factor 0.86); explosion health 92.96, score 60, debris 12, scorch 1/crater 1; cryo ammo[9]=1; incendiary ammo[10]=1, incendiaryActive=1, scorch 1/crater 1, debris 9. Headless performanceAverage ~0.16-0.22 with SwiftShader and bloomPerformanceFallback=true; baseline for future perf work.
- QA should: visually inspect PNGs for all scenarios (especially incendiary fire/zone/aftermath, rain/night exposure, title/street), verify no leftover fire-zone/light/sound leaks after zones expire, and run `node tools/gate.mjs`, `node tools/regression.cjs`, targeted `observe.py` captures on commit 45e5d4e (or later).

## 2026-12-19 19:52 - Debris broadphase allocation hardening (board #2)
- Replaced per-frame debris spatial-hash Map/entry/bucket/string-key allocation with bounded reusable entry/bucket pools and safe numeric cell keys (string fallback for extreme coordinates); indexed hot loops and stable-index body lookup avoid stale body references. Added `window.__city.state` counters for entries, cells, pool capacity, peaks and rebuilds.
- Verified `node tools/gate.mjs` PASS, final `node tools/regression.cjs` PASS (score 325, debris 74, zero browser errors), `git diff --check`, 531,441 unique-key checks and 40-frame old/new broadphase equivalence PASS. Observe street/rain/explosion exited 0 with zero console errors; ASCII/pixel stats were inspected because PNG Read permission was denied (street mean_luma 70.9, rain 48.6, explosion 76.9). Stress capture: 143 debris, 143 entry pool / 116 bucket pool, 101 collisions, zero errors. Game commit `b373458`.
- QA should: repeat regression (earlier headless runs were intermittently timing-sensitive at the sticky self-damage assertion), stress repeated explosions and confirm debrisCollisionEntryPeak/bucket pool stay bounded, check debris settling/collisions and pause/respawn cleanup, and visually review the PNGs when image reading is available.
