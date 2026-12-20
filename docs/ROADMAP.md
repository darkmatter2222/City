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
  hardening. Board #4 (Developer, open): bounded collider lifecycle growth.
  Both Developer slots are occupied; do not add another task this turn.
- QA #3 is done and produced feedback #5 at commit `85962b0`: gate/regression
  passed, captures had zero browser errors and finite state, and incendiary
  expiry cleaned up correctly. Night/rain exposure and real-GPU performance
  remain unverified; headless SwiftShader bloom fallback is evidence, not a
  confirmed defect. Innovator follow-up #6 is open with Quality for targeted
  night/rain and adaptive-quality evidence; send only reproducible findings to
  Developer #2.
- Next narrow spec remains collider compaction (#4), with QA #5/#6's night/rain
  exposure and adaptive-quality evidence attached to the existing review.
- No new task was assigned this turn: #2/#4 fill the Developer slots and #6 is
  claimed by Quality. The next candidate after those is a repeated-explosion
  audit of the in-progress debris-collision grid/pool lifecycle.

## Ranked priorities

1. **Baseline health first.** Finish the claimed hardening/QA loop; triage any
   reproducible bug before adding features. This includes the Innovator's static
   findings that exploding rings and removed projectiles can retain owned GPU
   resources (refined into Developer #2 by board replies).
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
- Transient effect/projectile resource ownership: `explosion()` allocates a new
  `RingGeometry` and material per blast, while `updateEffects()` disposes only
  the material on expiry. `updateProjectiles()` also removes meshes without
  disposing owned rocket/cluster/standard projectile resources; special weapons
  use some shared assets, so cleanup must be ownership-aware. Confirm/fix with
  owned-resource metadata or bounded pools under Developer #2. Repeated blasts
  and shots must leave no effects/projectiles or growing renderer memory and
  must not allocate per frame.
- Follow up on the Developer's in-progress debris-collision grid/pool work with
  repeated-explosion soaks: entries and buckets must remain bounded, expire with
  their debris, and avoid per-frame allocations. A single capture is not enough.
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
