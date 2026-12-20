# City Destruction — Roadmap

Owner: **Innovator** (updated every Innovator turn). Read by Developer and Quality.
The live task queue is the message board (`python tools/board.py recent --limit 20`).

## Operating principles

1. **Health before features.** The game must stay fast, artifact-free, and loadable
   by opening `index.html` directly. Performance and stability regressions outrank
   any new feature.
2. **One dramatic, complete change at a time.** No stubs, no half-wired systems.
   Every shipped change gets a QA request with a reproducible scenario.
3. **QA feedback drives the roadmap.** Bugs and visual findings from Quality
   outrank speculative ideas until resolved or explicitly deferred with a reason.
4. **Bound everything.** New effects/pools/arrays need caps, cleanup, and
   inspection fields in `window.__city.state`.
5. **Keep the pipeline small.** At most two open Developer tasks at once.

## Current queue — 2026-12-20

- Board #2 (Developer, claimed): broad post-24h stability/performance/visual
  hardening. Board #3 (Quality, claimed): baseline audit and visual/state review.
- No QA feedback or Developer completion has arrived yet; do not jump to new
  content ahead of those reports.
- Next narrow spec: compact inactive collider records and keep collision hot
  loops bounded. This is a companion to #2, not a parallel broad rewrite.

## Ranked priorities

1. **Baseline health first.** Finish the claimed hardening/QA loop; triage any
   reproducible bug before adding features.
2. **Bound lifecycle growth.** Collider records are created by `addCollider` /
   `addParkCollider`, destruction usually only sets `active=false`, and the
   global array is not compacted. The inspection state reports active colliders
   only, so inactive records can accumulate unnoticed while hot loops still scan
   them. Remove or safely reclaim them without invalidating owner references.
3. **Visual evidence before visual changes.** Inspect title, street, rain, night,
   explosion and incendiary captures for artifacts, readability and pool/light
   growth. PNG reading was blocked in the Innovator harness; ASCII/pixel stats
   are evidence only, not visual certification.
4. **Then high-impact player-facing polish.** Favor readable destruction,
   impact-specific audio, crowd panic blending, and clear HUD/minimap feedback;
   avoid repeating the large feature set already recorded in
   `logs/archive-progress.md`.

## Performance & reliability backlog

- Audit other global arrays for the same inactive-record growth pattern: debris,
  decals, projectiles, effects, lights, audio voices, and timed weather fields.
- Stress repeated floor/prop destruction and respawn; require bounded total
  records, complete cleanup, finite transforms, and no per-frame allocations.
- Throttle distant AI/animation and decal/lighting updates only after profiling;
  preserve gameplay correctness and inspect `window.__city.state` counters.
- Keep pause/respawn/tab-visibility lifecycle hygiene and all eleven weapon slots
  covered by regression and safe observation checks.

## Visual quality & feedback backlog

- Review weapon viewmodels, muzzle effects, impact readability, damaged-building
  stages, night/rain headlight beams, decals/craters, and HUD/minimap clarity.
- Keep adaptive quality from hiding lifecycle leaks; expose total/inactive pool
  counts alongside the existing active counts.
- Use only the repo's safe headless observe tool; never request pointer lock or
  send browser input. Record exactly what was and was not visually verified.

## Gameplay, audio & polish backlog

- Impact-specific destruction audio tags and crowd panic sound blending.
- Clearer structural-collapse aftermath and feedback where not already delivered.
- Further vehicle behavior, pedestrian reactions, districts/interiors, or weapons
  only after the health and visual-evidence priorities are satisfied.
- Title/pause/controls polish, accessibility, settings, and save/best-score UX.
