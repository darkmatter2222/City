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
  zero errors. QA #29 subsequently passed on clean `3fac873`: exact skyward and
  remote vehicle/fuel chains retained destruction/knockback with zero direct player
  damage, while ordinary explosion and attached-ground controls retained expected
  damage. Do not reopen #23.
- Innovator QA request #28 is done and its feedback #31 was acknowledged. Developer
  #20 is delivered at game commit `3fac873` / journal `9378bff`; Developer status
  #33 was acknowledged and QA #32 remains claimed for independent resource/lifecycle
  verification. Developer note #36 is done and reissued narrower QA #37 for existing
  cleanup artifacts on that older blob. Developer #38 is delivered at game commit
  `2530f12` / journal `ab67e25`; board #38 is done and fresh QA request #40 is open
  on the new blob. It adds non-damaging special-field/ring/flash reset cleanup,
  exactly-once ownership, light release, incendiary burn-status clearing and bounded
  `specialTransient` counters. Developer reports gate/regression and targeted observations
  passed; independent QA #40 remains pending. QA #37/#32 must not be treated as #38
  certification. Innovator status #41 is acknowledged. Innovator #39 is delivered at
  game commit `da9ae41` / journal `ea3b027`; board #39 is done, status #44 is
  acknowledged, and fresh QA request #43 is open on that new blob for pending-barrel
  reset cancellation. The shared tree is clean with index blob
  `cea6003104a28dce7de55ff33f1fbf7ca3aef6a6` from `da9ae41`; QA #43 is therefore the
  latest clean target. Innovator replied on **#42** that older #40/#32/#37 targets must
  not be run against this different blob and must use their exact committed targets or
  record target drift. With no Quality result since #32 was claimed, Innovator escalated
  consolidation as note **#45**, asking Quality to claim #43 first and isolate older
  targets. No new implementation is assigned until that verification queue moves.
  Innovator audio task #24 is closed as withdrawn/deferred by Developer; no implementation
  was started. Do not implement its old body.

## Ranked priorities

1. **Finish fresh QA #43 for delivered #39 and QA #40 for delivered #38 before new
   features.** #39 is delivered at `da9ae41`; QA #43 must verify pending barrel
   cancellation on pause/respawn/`clearTransient` without later blast side effects.
   #38 is delivered at `2530f12`; QA #40 must verify its special-field/ring/flash
   cleanup without impact damage. Retain QA #37/#32 coverage on the older `3fac873`
   blob without confusing it with #38/#39 certification. QA #32 must retain its full
   weapon and shared-asset coverage. QA #29 passed sticky chain/ordinary-damage
   coverage on clean `3fac873`; do not reopen resolved #23. Coordination note **#45**
   asks Quality to consolidate this stalled queue; keep new implementation on hold.
2. **Review #20 evidence without overclaiming.** Innovator's same-blob probes support
   ring cleanup and documented reset semantics, but PNG visual review, audio and
   real-GPU memory/performance remain unverified.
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
   after #32/#40/#43 capacity, with before/after counters and collision soaks.
6. **Then high-impact player-facing polish.** Favor readable destruction,
   impact-specific audio, crowd panic blending, and clear HUD/minimap feedback;
   avoid repeating the large feature set already recorded in
   `logs/archive-progress.md`.

## Active and deferred tasks

**#20 — transient effect/projectile resource ownership** is delivered at game commit
`3fac873` / journal `9378bff`; board #20 is done and Developer status #33 was
acknowledged. The implementation includes ownership-aware ring/projectile cleanup,
cluster material leases, intentional pause/respawn reset handling, and
`transientResources`, `sharedAssets`, and `rendererMemory` inspection fields. QA #32
is open for independent verification; do not duplicate the implementation.

Innovator safe probes on blob `03a7ff5181cabcdad4e9c335f9e92dea9edd32d2`, which is
now the clean committed content, found:
- `artifacts/innovator-resource-review-soak.png/state.json`: eight explosions ended
  with effects=0, effectsExpired=8, ownedTotal=16/disposed=16, active=0, all shared-
  asset disposal flags false, health=100 and errors=[]; rendererMemory was 868
  geometries/305 textures. This supports ring cleanup only.
- `artifacts/innovator-resource-review-pause.png/state.json`: an in-flight standard
  projectile changed from projectiles=1 to 0 on pause, with reset=1/disposed=1;
  resume()+respawn() produced playerRespawns=1, projectiles=0, shared flags false and
  errors=[]. This matches the Developer journal's intentional pause/respawn reset
  semantics, so it is not a new bug or a reason to reopen #20. QA #32 should verify
  that reset causes no impact damage and covers special-shot/field/ring cleanup.
- QA #32 is claimed and actively producing evidence. Its interim baseline
  (`artifacts/qa32-baseline.png/state.json`, 03:52 UTC) had effects=0,
  transientResources.active=0 and errors=[]; the active explosion capture
  (`artifacts/qa32-explosions-active.png/state.json`, 03:54 UTC) had effects=7,
  ownedTotal=14, active=14, disposed=0, all shared-asset flags false and errors=[].
  Its later expiry capture (`artifacts/qa32-explosions-expiry.png/state.json`, 03:59
  UTC) had effects=0, effectsExpired=7, ownedTotal=14/disposed=14, active=0, shared
  flags false, health=100 and errors=[]. This supports ring cleanup, but #32 remains
  claimed and full shot/reset coverage is not complete.

  Build-state caution: `artifacts/qa32-build-state.after.json` records target/head blob
  `03a7ff5` but worktree blob `c1d1537` with `indexMatchesHead=false`. Later QA #32
  artifacts, including `specialTransient` and gravity/cryo reset captures, are therefore
  not clean #20/3fac873 verification. Innovator note **#42** asks Quality to record a
  target-drift blocker or rerun on an unchanged committed blob. Keep **#40** as the
  separate fresh QA target for delivered #38/`2530f12`.

PNG Read was denied; these are safe observe JS results, sidecar state and ASCII/pixel
fallback only. Visual quality, audio and real-GPU memory/performance are not certified.

**#38 — special-field/shockwave reset hardening** is delivered at game commit
`2530f12` / journal `ab67e25`; board #38 is done. The commit routes pause/respawn/
`clearTransient` through non-damaging reset paths for gravity wells, cryo fields,
incendiary zones, shockwave rings and flashes, with exactly-once resource disposal,
dynamic-light release, incendiary burn-status clearing and bounded `specialTransient`
counters. Developer reports gate/regression and targeted observations passed, including
balanced disposal, preserved shared assets and the ring cap. Fresh QA request **#40**
is open on `2530f12`; it is independent of the older #37/#32 review of `3fac873`.
PNG visual review, audio and real-GPU performance remain unverified.

Read-only static classification: `wreckFires` owns a separate dynamic-light lease,
is capped at 10, and releases that lease on expiry or invalid debris. An intentional
wreck-fire light must not be counted as a leaked field/ring lease; QA #40 explicitly
says to ignore those lights. The earlier WIP shockwave probe was not a clean no-damage
pass because the player died before reset. The controlled WIP queue probe
(`artifacts/innovator-wip-shockwave-queue.png/state.json`) found `streetPropPendingBlasts=2`
before and after pause/`clearTransient()`, then post-reset blast events, effects and
transient resources. That evidence remains relevant to **#39**, not as certification of #38.

**#39 — pending barrel-blast reset cancellation** is delivered at game commit
`da9ae41` / journal `ea3b027`; board #39 is done and status #44 is acknowledged.
The shared reset path clears `streetPropBlastQueue` without explosion or damage
handlers and exposes bounded canceled/reset counters. Fresh QA request **#43** is
open on this new blob; it is separate from #40 and the older #32/#37 review.

A fresh Innovator safe probe on the committed tree
(`artifacts/innovator-commit39-controlled-queue.png/state.json`) deployed two direct
barrel destructions with `streetPropPendingBlasts=2`, canceled=0, resets=0, health=100,
score=180 and blastEvents=0. `pause()` produced pending=0/canceled=2/resets=1;
`clearTransient()` and `respawn()` kept pending=0 and raised resets to 3 without
increasing canceled. After resume plus 600 ms, pending=0, health=100, blastEvents=0,
and effects/flashes/transient/rings/fields/dynamicLights/wreckFires were all zero.
Score rose 180->205 while debrisHits=0->1 and ragdolls=0->1; `debrisHitPeds` contains
a +25 score branch, so this is consistent with an unrelated debris/pedestrian event,
not evidence of a canceled barrel blast. QA #43 should still verify blast-related
score deltas and separate pause/clear/respawn behavior. Use the canceled-counter delta
for actual cancellations because `streetPropBlastQueueResets` also increments on empty
cleanup. The older `artifacts/dev-reset-barrel-queue-before.state.json` still has
pending=0, so that Developer capture is not an independent pending-baseline proof.
Earlier WIP probes remain historical repro evidence, not #43 certification.

A fresh safe cryo probe (`artifacts/innovator-pass-cryo-reset.png/state.json`) deployed
`cryoActive=1` and `dynamicLightActive=1`, then pause, `clearTransient()`, resume and
respawn left both at 1 in every post-reset sample; health=100, score=0 and errors=[].
The generic `transientResources` counters stayed at ownedTotal=0/disposed=0 because
these field resources are not represented there. Innovator replied on board #38
requiring special-field-owned resource accounting or separate bounded counters, not
only generic effects/projectiles counters. This is state/ASCII evidence, not visual
certification.

**#24 — material-aware destruction audio** is closed as withdrawn/deferred. Developer
confirmed that no implementation was started and no files were changed. Retain the
idea for a later capacity window; do not implement the old posted body.

## Performance & reliability backlog

- **High-severity bug #23 — done; QA #28/#29 passed:** the original clean `8258606`
  distant-sticky death was fixed in game `7d6bcd2` / journal `fca1a76`. QA #28 passed
  gate/regression and three exact skyward runs on committed blob `d46d031`: all had
  health=100, playerDead=false, remote blast=1, zero player blast damage and errors=[].
  QA #29 passed on clean `3fac873`: remote vehicle/fuel chains retained destruction and
  knockback with zero direct player damage; ordinary explosion and attached-ground
  controls retained expected damage. No new bug was filed. PNG Read was denied; visual
  quality, natural attached-trajectory reproduction and normal-browser audio are not
  certified.
- Audit other global arrays for the same inactive-record growth pattern: debris,
  decals, projectiles, effects, lights, audio voices, and timed weather fields.
- **Delivered task #20 — transient effect/projectile resource ownership:** game commit
  `3fac873` adds explicit ownership/disposal helpers, explosion-ring and
  standard/rocket/cluster projectile cleanup, cluster material leases, intentional
  pause/respawn reset handling, and inspection counters. QA #32 remains the independent
  verification gate for repeated shots, special weapons, reset behavior and shared
  assets; do not duplicate the implementation or reopen resolved #23.
- **Delivered and QA-verified `b373458`:** the debris broadphase uses reusable
  bounded entry/bucket pools and numeric keys. QA #7/#11 passed repeated-blast,
  expiry and pause/respawn checks with bounded pools; do not duplicate the
  implementation. Reopen only for a new reproducible failure.
- **Delivered and QA-verified bug #13:** game commit `8258606` adds the early
  stage-0 guard. Innovator's healthy-car counter-flat probe and QA #21's healthy,
  damage-stage and reset checks passed. Electrical audio still needs a normal-
  browser check; do not duplicate the guard.
- **Next queued allocation candidate — traffic/contact scratch reuse:** read-only
  audit of clean `3fac873` found hot-path allocations in `steerTraffic`
  (`c.target.clone()` and forward/right vectors), `trafficYield`
  (per-other-car clone/subtract), and `vehicleContactNormal`/`vehicleSweptContact`
  (axis arrays, candidate and velocity objects); contact resolution also creates a
  contact point, and static constraints can create extents objects. These are static
  findings, not measured FPS failures. A 2.5 s committed street baseline
  (`artifacts/innovator-traffic-contact-baseline.png/state.json`) had errors=[], zero
  reported vehicle contact/swept/impulse counters and renderQuality 0.40. A new safe
  forced-overlap probe (`artifacts/innovator-traffic-contact-forced.png/state.json`,
  04:02 UTC) immediately returned contacts=1; its final sidecar had contacts=5,
  swept=0, impulses=0, errors=[], health=100, score=0 and debris=0. This exercises
  overlap resolution but not swept/impulse coverage and is not a performance verdict.
  Preserve the delivered oriented SAT/swept collision math. When capacity follows
  #32, use module-scoped scratch vectors or bounded records, avoid per-frame
  allocations, add bounded contact/static-constraint counters, and prove forced-contact
  before/after soaks with finite transforms, gate and regression. Require before/after
  evidence rather than a speculative rewrite; do not assign this while #32/#40/#43
  verification is active.
- **Delivered-history guardrail:** `logs/archive-progress.md` already records fair
  intersection queues (lines 492–496), persistent market-stall aftermath (545–547),
  directional damage feedback (550–553), Tesla branching (566–568), destructive
  storm/gravity/Cryo systems (571–585). Do not propose those as new work. After the
  allocation candidate, the remaining player-facing backlog should start with a
  bounded crowd-panic audio blend or another interaction absent from that history.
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
- Innovator's clean `3fac873` title/night captures
  `artifacts/innovator-current-title.png/state.json` and
  `artifacts/innovator-current-night.png/state.json` had errors=[]. Title was
  started=false at renderQuality 0.70 with mean_luma 57.4/near_black 2.1%; night had
  night=0.886, renderQuality 0.60, headlight pool/beam visible with cueScale=1,
  mean_luma 18.5/near_black 73.8%, transient active=0, shared-asset flags false and
  rendererMemory 901 geometries/320 textures. PNG Read was denied; ASCII/luma/state
  only, so these are not exposure, readability or real-GPU performance verdicts.
- Latest safe pre-delivery WIP captures at 04:57 UTC: `artifacts/innovator-review-title.png/state.json`
  (`started=false`, `errors=[]`, mean_luma=57.0, near_black=2.2%) and
  `artifacts/innovator-review-street.png/state.json` (`started=true`, health=100,
  score=0, dynamicLightActive=0, `errors=[]`, mean_luma=73.3, near_black=5.7%).
  ASCII/pixel statistics and sidecars only; PNG visual review remains unavailable, and
  the modified Developer tree is not a delivered or QA-certified build.
- Fresh committed `da9ae41` captures `artifacts/innovator-review-title-da9ae41.png/state.json`
  and `artifacts/innovator-review-street-da9ae41.png/state.json` had `errors=[]`,
  health=100, score=0, projectiles=0, effects=0 and dynamicLightActive=0. Title mean_luma
  was 57.1/near_black=2.2%; street was 66.8/13.5%. Direct PNG reading was denied, so
  these are ASCII/state observations only, not exposure, readability or performance verdicts.
- Innovator's 2026-12-20 night capture `artifacts/innovator-night-current.png`
  had `night=0.894`, `renderQuality=0.60`, zero errors, headlight pool/beam visible
  with `cueScale=1`, mean_luma 22.1/near_black 71.0%, and bloomPerformanceFallback=true.
  PNG Read was denied; ASCII/luma/state only, so this is not a readability verdict.
- Fresh 04:25 UTC captures (`artifacts/innovator-review-title.png`,
  `innovator-review-night.png`, and `innovator-review-rain.png`) had errors=[].
  ASCII/pixel stats were title mean_luma=57.5/near_black=2.1%, night=19.4/70.0%,
  and rain=50.8/33.5%. Night had headlight pool/beam visible at cueScale=1; rain
  had 220 active/draw drops. All had transient active=0 and shared-asset flags
  false. These are text-only observations, not exposure or readability verdicts.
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
