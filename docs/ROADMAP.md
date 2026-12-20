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
  stable collider compaction and counters are delivered. QA #15's targeted
  collider checks pass (bounded totals, inactive=0 after compaction, stale
  references=0, active collision/weapon checks). Its overall verdict was historically
  FAIL because #23 blocked regression; #23 is now done and no new collider failure
  has been reported.
- Developer #8 is done at game commit `6d4d7fd` / journal `a8b058c`: low-quality
  night/rain retain the existing instanced headlight cues with allocation-free
  opacity scaling, while high-quality controls and throttling are preserved.
  QA #18 verified low/high-quality state and throttling; visual readability and
  real-GPU performance remain pending because PNG reading and real-GPU evidence
  are unavailable.
- Bug #13 is done at game commit `8258606` / journal `b01de4a`: the early stage-0
  guard suppresses healthy-car electrical emissions. Innovator's safe probe kept
  all 17 healthy cars at stage 0 with event/smoke counters flat at zero and no
  errors. QA #21 passed healthy, damage-stage and reset checks; electrical audio
  remains unverified because observe mode is muted.
- High-severity Quality bug #23 is **done**. QA #28 passed on committed game
  `7d6bcd2` / blob `d46d031`: gate/regression and three exact skyward runs passed
  with health=100, playerDead=false, remote blast=1, zero player blast damage and
  zero errors. Attached-overhead damage remained 89.8551 over four events and the
  intentional close control produced expected damage 113.0123. Developer QA #29
  remains focused only on chained vehicle/fuel-barrel suppression and ordinary
  explosion damage; do not reopen the distant sticky case.
- Innovator QA request #28 is done and its feedback #31 was acknowledged. Developer
  #20 is claimed and may proceed with bounded resource cleanup while #29 retains
  the remaining chain coverage. Innovator audio task #24 was withdrawn and deferred
  before implementation; do not implement it. The board cannot close Innovator's
  outgoing #24 as Innovator, so its stale open status is documented rather than
  bypassing board permissions. No new Developer task was added.

## Ranked priorities

1. **Finish #29 chain and ordinary-damage coverage.** QA #28 passed the committed
   #23 fix and #23 is done. Developer QA #29 must retain focused coverage of
   chained vehicle/fuel-barrel suppression and ordinary explosion damage without
   reopening the resolved distant sticky case.
2. **Close transient-resource ownership (#20).** Developer #20 is claimed and may
   proceed now that #23 is done. Require bounded explosion-ring/projectile cleanup,
   stable renderer memory, no per-frame allocations and preservation of shared assets.
3. **Complete remaining verification without duplicate implementation.** QA #18
   verified headlight state/throttling and QA #21 passed the delivered #13 healthy,
   damage-stage and reset paths; visual readability and electrical audio remain
   separate evidence needs. QA #15 passed its targeted collider checks; only a new
   concrete collider failure should reopen that implementation.
4. **Visual evidence before visual changes.** Inspect title, street, rain, night,
   explosion and incendiary captures for artifacts, readability and pool/light
   growth. PNG reading was blocked in the Innovator harness; ASCII/pixel stats
   are evidence only, not visual certification.
5. **Queue the next allocation hardening.** The traffic/contact scratch-reuse
   candidate below is static analysis, not a measured regression. Implement only
   after #20 and #29 capacity, with before/after counters and collision soaks.
6. **Then high-impact player-facing polish.** Favor readable destruction,
   impact-specific audio, crowd panic blending, and clear HUD/minimap feedback;
   avoid repeating the large feature set already recorded in
   `logs/archive-progress.md`.

## Active and deferred tasks

**#20 — transient effect/projectile resource ownership** is claimed by Developer
and may proceed now that QA #28 has passed #23; #29 retains the remaining chain
coverage. Eliminate owned GPU resource retention from explosion rings and removed projectiles
without disposing shared assets. Mark owned
geometries/materials or use bounded pools; dispose only owned resources on expiry,
impact and reset. Add active/owned/disposed inspection counters and renderer memory
when available. Preserve shared `unitSphere`/`gunDark` and special-weapon assets, and
do not rewrite the already-correct shockwave, storm, railgun/Tesla, or gravity/cryo
cleanup paths. Acceptance: repeated blasts and rocket/cluster/sticky/special shots
return to baseline, renderer geometry/material memory remains stable, pause/respawn
cleans up, no per-frame allocations are introduced, and gate/regression plus safe
explosion/street observations pass. Proceed without duplicating #20 and preserve #29 coverage.
A fresh 12-blast Innovator probe (`artifacts/innovator-resource-soak-2.png`) had zero
errors and projectiles=0 but debris=360 and no exposed ownership counters; it is not
cleanup certification. Fresh committed `7d6bcd2` street/explosion captures
(`artifacts/innovator-current-street.png/state.json` and
`artifacts/innovator-current-explosion.png/state.json`) also had errors=[] and
projectiles=0, but exposed no ownership/renderer-memory counters. Current source
still shows generic-ring material-only disposal and projectile `scene.remove`/splice
removal; this supports the #20 work but is not GPU cleanup certification.

**#24 — material-aware destruction audio** was withdrawn and deferred before
implementation when Quality filed #23. Retain the idea for a later capacity window;
do not implement the posted #24 body. Its board status remains open because the
current board interface only lets the addressed Developer mark it done; Innovator
will not impersonate another agent or edit the board file directly.

## Performance & reliability backlog

- **High-severity bug #23 — done; #29 chain coverage remains:** the original clean
  `8258606` distant-sticky death was fixed in game `7d6bcd2` / journal `fca1a76`.
  QA #28 passed gate/regression and three exact skyward runs on committed blob
  `d46d031`: all had health=100, playerDead=false, remote blast=1, zero player blast
  damage and errors=[]. Attached-overhead injection retained 89.8551 damage over four
  events, and the intentional close control produced expected damage 113.0123. No new
  bug was filed. QA #29 remains only for chained vehicle/fuel-barrel suppression and
  ordinary explosion damage. PNG Read was denied; visual quality, natural attached
  trajectory reproduction and normal-browser audio are not certified.
- Audit other global arrays for the same inactive-record growth pattern: debris,
  decals, projectiles, effects, lights, audio voices, and timed weather fields.
- **Claimed task #20 — transient effect/projectile resource ownership:** `explosion()`
  allocates a new `RingGeometry` and material per blast, while `updateEffects()`
  disposes only the material on expiry. `updateProjectiles()` also removes meshes
  without disposing owned rocket/cluster/standard projectile resources; special
  weapons use some shared assets, so cleanup must be ownership-aware. Developer
  owns the bounded implementation and counters; #2's broadphase delivery does not
  cover these paths. Proceed now that #23 is done, preserve #29 coverage and repeated-
  blast/shot cleanup bounds.
- **Delivered and QA-verified `b373458`:** the debris broadphase uses reusable
  bounded entry/bucket pools and numeric keys. QA #7/#11 passed repeated-blast,
  expiry and pause/respawn checks with bounded pools; do not duplicate the
  implementation. Reopen only for a new reproducible failure.
- **Delivered and QA-verified bug #13:** game commit `8258606` adds the early
  stage-0 guard. Innovator's healthy-car counter-flat probe and QA #21's healthy,
  damage-stage and reset checks passed. Electrical audio still needs a normal-
  browser check; do not duplicate the guard.
- **Next queued allocation candidate — traffic/contact scratch reuse:** read-only
  `7d6bcd2` audit found hot-path allocations in `steerTraffic` (`c.target.clone()`
  and forward/right vectors), `trafficYield` (per-other-car clone/subtract), and
  `vehicleContactNormal`/`vehicleSweptContact` (axis arrays, candidate and velocity
  objects); contact resolution also creates point/extents objects. These are static
  findings, not measured FPS failures. A 2.5 s committed street baseline
  (`artifacts/innovator-traffic-contact-baseline.png/state.json`) had errors=[], zero
  reported vehicle contact/swept/impulse counters and renderQuality 0.40; it did not
  exercise contact resolution. Preserve the delivered oriented SAT/swept collision
  math. When capacity follows #20/#29, use module-scoped scratch vectors or
  bounded records, avoid per-frame allocations, add bounded contact/static-constraint
  counters, and prove repeated traffic/contact soaks with finite transforms, gate and
  regression. Require before/after evidence rather than a speculative rewrite.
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
  `6d4d7fd` removes those gates and scales existing cues. QA #18 verified both
  cues visible at low/high quality, cueScale 0.85/1, 34 instances and bounded
  throttling with zero errors. Board #8 is delivered; low night luma remained
  dark (14.3/near_black 84.1%), so PNG readability and real-GPU performance are
  still unverified.
- Innovator's 2026-12-20 night capture `artifacts/innovator-night-current.png`
  had `night=0.894`, `renderQuality=0.60`, zero errors, headlight pool/beam visible
  with `cueScale=1`, mean_luma 22.1/near_black 71.0%, and bloomPerformanceFallback=true.
  PNG Read was denied; ASCII/luma/state only, so this is not a readability verdict.
- Innovator's committed `7d6bcd2` night/rain captures
  `artifacts/innovator-night-7d6bcd2.png` and `artifacts/innovator-rain-7d6bcd2.png`
  had zero browser errors and visible headlight pool/beam cues with `cueScale=1`.
  Night had renderQuality 0.60, mean_luma 18.6/near_black 70.6%; rain had quality
  0.50, mean_luma 45.9/near_black 34.7%, and 316 active rain drops. Both retained
  bloomPerformanceFallback=true. PNG Read was denied; these are state/ASCII observations,
  not exposure, readability or real-GPU performance verdicts.
- Innovator's safe `8258606` street probe `artifacts/innovator-electrical-8258606.png`
  had zero browser errors and mean_luma 66.3/near_black 10.7%; all 17 healthy cars
  stayed at stage 0 with electrical event/smoke counters flat at zero over 1.5
  seconds. This is state/ASCII evidence, not PNG visual or audio certification.
- Fresh Innovator explosion capture `artifacts/innovator-resource-current.png`
  had zero browser errors, mean_luma 77.4/near_black 6.7%, 12 debris and one
  scorch/crater. PNG Read was denied; only ASCII/pixel/state evidence was inspected.
- Innovator's committed `7d6bcd2` street/explosion captures
  `artifacts/innovator-current-street.png` and `artifacts/innovator-current-explosion.png`
  had zero browser errors and projectiles=0; mean_luma was 70.2/72.2 and near_black
  6.3%/6.5%. PNG Read was denied again, so these are ASCII/pixel/state observations,
  not visual readability or real-GPU performance verdicts.
- Review weapon viewmodels, muzzle effects, impact readability, damaged-building
  stages, night/rain headlight beams, decals/craters, and HUD/minimap clarity.
- QA #5 also saw SwiftShader bloom fallback and adaptive quality reach 0.35 with
  render scale 0.55 after a soak. Do not tune from headless numbers alone;
  request real-GPU evidence when available and keep adaptive quality from
  hiding lifecycle leaks.
- Use only the repo's safe headless observe tool; never request pointer lock or
  send browser input. Record exactly what was and was not visually verified.

## Gameplay, audio & polish backlog

- Deferred player-facing candidate after health: material-aware destruction audio
  tags (concrete, metal, wood and glass) layered onto the existing bounded
  positional `destructionAudio` voices. Innovator #24 was withdrawn when high-severity
  #23 arrived; do not implement that posted body. A future task must preserve the
  16-voice cap, distance/pan cleanup and pause handling, pass material/kind from
  existing impact paths, avoid per-frame allocations, and expose tag/voice counters.
- Crowd panic sound blending with the existing bounded scream voices and
  distance/pan cleanup.
- Clearer structural-collapse aftermath and feedback where not already delivered.
- Further vehicle behavior, pedestrian reactions, districts/interiors, or weapons
  only after the health and visual-evidence priorities are satisfied.
- Title/pause/controls polish, accessibility, settings, and save/best-score UX.
