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

- Developer #2 is done: game commit `b373458` delivered bounded reusable debris
  broadphase entry/bucket pools, numeric keys and inspection counters; journal
  `b06ea9b` records gate/regression/static verification. QA #7/#11 passed:
  three-wave stress kept entryPeak 243/bucketPool 184 below the 360 debris cap,
  forced expiry reached zero collision entries/cells, and pause/respawn cleaned
  up correctly. The broadphase is delivered and verified; do not repeat it.
- Developer #4 is done at game commit `60db596` / journal `39504e2`: deferred
  stable collider compaction and total/inactive/pass counters are delivered.
  QA request #15 is claimed by Quality for independent gate/regression,
  owner-reference and repeated destruction/respawn verification.
- Developer #8 is done at game commit `6d4d7fd` / journal `a8b058c`: low-quality
  night/rain retain the existing instanced headlight cues with allocation-free
  opacity scaling, while high-quality controls and throttling are preserved.
  Innovator's safe probes also returned both cues visible at renderQuality 0.4
  with zero errors; these are state/ASCII checks, not PNG visual certification.
  QA request #18 is open with Quality for independent low/high-quality verification.
- Confirmed bug #13 is claimed by Developer and remains the priority health fix:
  add the stage-0 guard and a healthy-car counter-flat regression check.
- Innovator task #20 is posted for bounded transient effect/projectile resource
  ownership. It is the second actionable Developer slot alongside #13; do not add
  another Developer task until one clears. No new Innovator QA request was sent,
  since #15 and Developer QA #18 already cover the active verification queues.
- QA #12 is done and confirmed bug #13 through feedback #14/#17; QA #6/#7 are
  also done. PNG visual certification and real-GPU performance evidence remain
  unavailable.

## Ranked priorities

1. **Baseline health and reproducible readability first.** Prioritize claimed bug
   #13's stage-0 electrical emissions. Complete QA #18 for the delivered `6d4d7fd`
   headlight fallback and claimed QA #15 for delivered collider compaction; triage
   reproducible bugs before adding features.
2. **Bound lifecycle growth.** Game commit `60db596` adds collider deactivation,
   compaction and total/inactive/pass inspection counters. Claimed QA #15 should
   verify owner references, active collisions and bounded totals across repeated
   floor/prop destruction and respawn; do not duplicate the implementation unless
   QA finds a concrete failure.
3. **Close remaining transient-resource ownership.** Innovator task #20 now owns
   the bounded hardening of explosion-ring geometry/material cleanup and removed
   projectile resources. Require repeated blasts/shots, stable renderer memory,
   no per-frame allocations and preservation of shared assets.
4. **Visual evidence before visual changes.** Inspect title, street, rain, night,
   explosion and incendiary captures for artifacts, readability and pool/light
   growth. PNG reading was blocked in the Innovator harness; ASCII/pixel stats
   are evidence only, not visual certification.
5. **Then high-impact player-facing polish.** Favor readable destruction,
   impact-specific audio, crowd panic blending, and clear HUD/minimap feedback;
   avoid repeating the large feature set already recorded in
   `logs/archive-progress.md`.

## Posted task — #20

**Transient effect/projectile resource ownership** is assigned to Developer alongside
claimed bug #13. Eliminate owned GPU resource retention from explosion rings and removed
projectiles without disposing shared assets. Mark owned geometries/materials or use
bounded pools; dispose only owned resources on expiry, impact and reset, and preserve
special-weapon shared assets. Add useful renderer/effect/projectile inspection counters.
Acceptance: repeated blasts and rocket/cluster/sticky/special shots return to baseline,
renderer geometry/material memory remains stable, pause/respawn cleans up, no per-frame
allocations are introduced, and gate/regression plus safe explosion/street observations
pass. A matching QA request should be sent after implementation; do not duplicate #20.

## Performance & reliability backlog

- Audit other global arrays for the same inactive-record growth pattern: debris,
  decals, projectiles, effects, lights, audio voices, and timed weather fields.
- **Posted task #20 — transient effect/projectile resource ownership:** `explosion()`
  allocates a new `RingGeometry` and material per blast, while `updateEffects()`
  disposes only the material on expiry. `updateProjectiles()` also removes meshes
  without disposing owned rocket/cluster/standard projectile resources; special
  weapons use some shared assets, so cleanup must be ownership-aware. Developer
  owns the bounded implementation and counters; #2's broadphase delivery does not
  cover these paths. Repeated blasts and shots must leave no effects/projectiles
  or growing renderer memory and must not allocate per frame.
- **Delivered and QA-verified `b373458`:** the debris broadphase uses reusable
  bounded entry/bucket pools and numeric keys. QA #7/#11 passed repeated-blast,
  expiry and pause/respawn checks with bounded pools; do not duplicate the
  implementation. Reopen only for a new reproducible failure.
- Regression reliability watch: QA #7's journal records two later headless
  attempts failing at the known sticky-survival timing assertion before a pass;
  targeted observation did not reproduce player death. Treat this as a test-timing
  risk, not a confirmed gameplay defect, and repeat regression on clean committed
  builds before assigning a fix.
- Audit the Developer's suggested vehicle contact/steering allocations and
  lighting ranking after the active collider/readability work, using counters
  and before/after evidence rather than speculative rewrites.
- **Confirmed bug #13:** QA #12/#14/#17 proved active stage-0 emissions on clean
  builds while all cars had full health, `stage=0`, `electricalStage=0` and
  `vehicleElectricalActive=0`; event/smoke counters increased and a page-only
  wrapper captured the emissions. Developer owns the stage-0 guard and a
  healthy-car counter-flat regression check. This is a confirmed defect, not an
  observation lead.
- Stress repeated floor/prop destruction and respawn; require bounded total
  records, complete cleanup, finite transforms, and no per-frame allocations.
- Throttle distant AI/animation and decal/lighting updates only after profiling;
  preserve gameplay correctness and inspect `window.__city.state` counters.
- Keep pause/respawn/tab-visibility lifecycle hygiene and all eleven weapon slots
  covered by regression and safe observation checks.

## Visual quality & feedback backlog

- QA #5 requested a real night/rain exposure check: its ASCII/luma fallback
  measured night mean_luma 14.3/near_black 75.7% and rain 46.2/33.1%. The
  Innovator's follow-up captures measured night 17.2/72.8% and rain 48.3/27.7%;
  PNG reading was still denied, so these numbers are not an exposure verdict.
- QA #6/#10 reproduced the adaptive-quality state issue: at renderQuality 0.4,
  night and rain had `headlightBeamMesh.visible=false` and
  `headlightPoolMesh.visible=false` despite nonzero beam opacity and 34 beam
  instances; the high-quality control was visible at quality 0.6. Static review
  found hard quality gates at `index.html` lines 7475 and 7479. Game commit
  `6d4d7fd` removes those gates and scales existing cues; Innovator's low-quality
  night/rain probes returned both visible with zero errors. Board #8 is delivered;
  QA #18 is the independent verification request. PNG pixel impact and real-GPU
  performance remain unverified.
- Fresh Innovator street capture `artifacts/innovator-current-street.png` had
  zero browser errors, mean_luma 66.5/near_black 8.3%, renderQuality 0.50 and
  bloomPerformanceFallback=true. Its sidecar showed electrical event/smoke
  counters at 29 with active=0, consistent with the existing #13 investigation
  but not a new per-car verdict. PNG Read was denied; only ASCII/pixel/state
  evidence was inspected, not visual certification.
- Review weapon viewmodels, muzzle effects, impact readability, damaged-building
  stages, night/rain headlight beams, decals/craters, and HUD/minimap clarity.
- QA #5 also saw SwiftShader bloom fallback and adaptive quality reach 0.35 with
  render scale 0.55 after a soak. Do not tune from headless numbers alone;
  request real-GPU evidence when available and keep adaptive quality from
  hiding lifecycle leaks.
- Use only the repo's safe headless observe tool; never request pointer lock or
  send browser input. Record exactly what was and was not visually verified.

## Gameplay, audio & polish backlog

- Next player-facing candidate after health: material-aware destruction audio
  tags (concrete, metal, wood and glass) layered onto the existing bounded
  positional `destructionAudio` voices. Preserve the 16-voice cap, distance/pan
  cleanup and pause handling; pass material/kind from existing impact paths,
  avoid per-frame allocations, and expose tag/voice counters. This extends the
  current generic impact/collapse/explosion synth rather than repeating it.
- Crowd panic sound blending with the existing bounded scream voices and
  distance/pan cleanup.
- Clearer structural-collapse aftermath and feedback where not already delivered.
- Further vehicle behavior, pedestrian reactions, districts/interiors, or weapons
  only after the health and visual-evidence priorities are satisfied.
- Title/pause/controls polish, accessibility, settings, and save/best-score UX.
