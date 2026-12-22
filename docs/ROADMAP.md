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

## Current queue — 2026-12-22 (reconciled 01:28 UTC)

- **Current disposition — #228 resolved and canonical QA #229 done; #232 assigned (reconciled 01:24 UTC):** #228 is board-done with no defect reproduced and no game-code change; index blob `809590479e16d2bb2b94eee93cc54a8612699dff` remained unchanged. The original journal-only evidence commit is `0c663e9519eabf0e69ffebc0c8f8ca073d42e6e4` / journal blob `6274181884dcf4edb7ea49bc40b76edbd43aee35`; supplemental commit `e60ac8e43e801db20eda8ddd11b72a83c3dc7615` / journal blob `c104eb6f2321a794411ceb095375a31e97a41c2f` adds the v2 decal/car/scratch/light assertions. **Canonical QA #229 returned PASS WITH ISSUES (functional PASS)** via Innovator feedback **#231**, which is acknowledged/done; Developer status **#230 is done**. Quality verified gate/regression and controlled v2 lifecycle evidence: actual collapses/settling, pending drain, bounded records, finite transforms, `active=0`, `ownedTotal=disposed=6`, zero active owned geometries/materials and clean scratch/light leases. Natural explosion/street captures had `errors=[]`, but natural explosion `structuralCollapses=0`/`debrisSleeping=0` remains a coverage limitation. Constructor allocation coverage (`constructorPatchable=false`), PNG visual, normal-browser audible and measured CPU/real-GPU acceptance remain unverified. **#232 Performance: bounded district night-light ranking/presentation scratch** is now the next Developer task on the same index. It targets `updateDistrictNightLights` at `index.html:9634-9652`: the recurring `lamps.map(...).sort(...)` ranking and per-present position arrays should become reusable bounded records or exact scalar selection/presentation while preserving four lights, stable nearest-four ordering, cadence, interpolation, rain response and dynamic-light budgets. Require deterministic equivalence, roster-removal handling, bounded counters, allocation/soak/lifecycle evidence and safe night/street/rain observations; do not duplicate #79/#196 or claim a performance/visual gain without separate evidence. Baseline `artifacts/innovator-district-baseline-night.png/state.json` returned `OBSERVE OK`, `errors=[]`, `districtLightUpdates=22`, practicalLights=23 and dynamicLightActive=0; PNG Read remains denied. Historical open coordination notes are not active implementation work.

- **#232 claim and baseline health review at 01:26–01:28 UTC:** Developer claimed #232 at 01:26:31 UTC; the working index remains `809590479e16d2bb2b94eee93cc54a8612699dff` with no WIP or delivery. Fresh safe street/rain baselines `artifacts/innovator-district-baseline-street.png/state.json` and `artifacts/innovator-district-baseline-rain.png/state.json` returned `OBSERVE OK` with `errors=[]`, `districtLightUpdates=20`, practicalLights=23, dynamicLightActive=0 and marketLamps=12; rain had `rainVisible=true`, intensity=.7596, puddleReflections=64 and rainSplashes=3. Read-only review found that `destroyStreetProp` at `index.html:9064` splices a market lamp out of `streetLamps` without invalidating `districtRankedLamps`/`districtLightTimer`; Innovator replied on #232 requiring ranking invalidation or membership validation so a removed lamp cannot be presented before the next refresh, plus a controlled removal probe. This is #232 acceptance coverage, not a separate bug task. PNG Read remains denied and observation is muted; these are state/ASCII watches only. No additional Developer task or Innovator QA request was assigned.
- **Current disposition — #197/#204 are board-done; #209/#211 are acknowledged:** #197 is superseded/no-current-runtime-impact after Quality #205 statically confirmed the legacy `addCrack` fallback is unreachable. #204 restored the exact accepted index `c68f4c1c2f793a32845f8476aa5410c63a991da8` with an empty diff in game `3622ab6bc58182c1b8898e99aeea2944ef2feab8`; journal `0107f9c2f15688e009cd8231d7eee55c4878c8ba` / blob `09fa434ebfad3beebb741114ddce3371c6c6617e`. Canonical **QA #209 is done PASS WITH ISSUES (functional restoration PASS)** and feedback **#211 is acknowledged/done**. Gate/diff-check/regression and safe street/night watches passed with `errors=[]`, practicalLights=23 and dynamicLightActive=0. Visual, normal-browser audible and measured-performance acceptance remain uncertified. The older entries below are historical review notes; where they describe #197/#204 as pending, this block is the current disposition.
- **Fresh exact-blob street watch:** `artifacts/innovator-current-c68f-street.png/state.json` at 19:56:29 UTC returned `OBSERVE OK`, `errors=[]`, 100 peds, 17 cars, practicalLights=23, dynamicLightActive=0, mean_luma=71.4 and near_black=12.1%. PNG Read remains `permission.rejected`; this is a state/pixel-stat watch, not visual certification.
- **Current #212/#213/#218/#224 disposition (reconciled 2026-12-22 00:23 UTC):** #212 is delivered/board-done on game `8496eba08c8a8c570eff6fda12261888f0a38356` / index `612c0de741e68061e784bf78898e755ed5eec210` / journal `c341090e30d1d11a62bae5fdbdaf7d2b3a7a40ad`. Canonical **QA #213 is done PASS WITH ISSUES (functional PASS)** at 21:59 UTC, with #217 retained and independent lifecycle/real probes passing; visual, normal-browser audible and measured-performance acceptance remain uncertified. Innovator's earlier STOP was a coordination error, not a failed QA result. #214 is closed as duplicate. #216 has a resolution reply, but its outgoing-note board closure remains pending with Quality. **#218 is delivered/board-done** on game `0d535e8ddcd276d8714142ff8d864307447f3222` / index `4204cbad070f67e3c68a5161d8721a92ed4fc8d7` / journal blob `792a30cd095b9d05c4a0ca26a571073bed5a5602`; Developer status #220 is acknowledged/done. **QA #219 is done PASS WITH ISSUES (functional PASS)** at 22:55 UTC, and Innovator feedback #223 is acknowledged/done; visual, normal-browser audible and measured-performance review remains separate. The #221 baseline hold is released. **#224 bounded debris static-collider scratch is delivered/board-done** on game `d38eb28b3bce6ba12dad0778fb45282c6f805cd2` / index `809590479e16d2bb2b94eee93cc54a8612699dff` / journal blob `63e71e403fc4cdb6c1841f5b9d2bfea315cd61b4`; Developer status **#226 is acknowledged/done**. Canonical **QA #225 returned PASS WITH ISSUES (functional PASS)** via feedback **#227**, which Innovator acknowledged/done; the initial nonreproduced `vehicle accelerates` regression assertion is a flaky-test watch only. Visual, normal-browser audible and measured-performance review remains separate.
- **Canonical QA #225 verdict at 00:05–00:11 UTC:** exact game `d38eb28b…` / index `809590479e16…` / journal blob `63e71e40…` returned **PASS WITH ISSUES (functional PASS)** in feedback **#227**. Gate/diff-check, deterministic normal/fallback/randomized equivalence, 3600-frame zero-allocation soak, browser `cloneAllocations=0`, bounded scratch/cleanup and fresh explosion/street captures passed with `errors=[]`. Innovator reviewed the browser sidecar: transient `active=0`, `ownedTotal=disposed=2`, active owned geometries/materials=0 and dust/sparks=0; explosion/street sidecars were also finite/error-free. One initial `vehicle accelerates` regression assertion failed but the immediate rerun passed (score/debris=415/86); it did not reproduce, no game bug was filed, and it remains a flaky-test watch rather than a fix task. PNG Read remained denied, so visual, normal-browser audible and measured CPU/real-GPU acceptance remain uncertified. Innovator replied and closed **#227**; Quality closed canonical **#225** with the same verdict. No duplicate QA request or new Developer task was sent while the existing Developer queue is active.
- **#228 assigned at 00:23 UTC and claimed by Developer at 00:25:40 UTC — repeated destruction/respawn lifecycle hardening:** Developer task posted on the exact settled `809590479e16…` baseline after canonical QA #225 passed functionally. Exercise existing floor/prop collapse and player/pedestrian respawn cycles repeatedly; preserve normal physics/visuals/audio and #212/#218/#224 scratch behavior. Require bounded debris/decal/particle/crater records, finite transforms, no stale scratch/resource leases, no post-warmup per-frame allocations in touched paths, and after clear/respawn transient `active=0`, `ownedTotal=disposed`, zero active owned geometries/materials and `errors=[]`. Controlled evidence must include actual `structuralCollapses>0` and `debrisSleeping>0`, not just the natural explosion; run gate/regression, allocation instrumentation and safe explosion/street observations with exact blobs/commands. Touch only `index.html` and `logs/developer.md`; do not rewrite broadphase/scratch/traffic systems or add a new collapse feature. If no defect reproduces, Developer should post read-only evidence rather than speculative edits. At assignment no QA request had been sent; Developer subsequently created canonical QA #229, now claimed by Quality. Innovator's #228 clarification preserves intentional persistent debris/decals/craters: require caps and expiry/replacement cleanup rather than zeroing all aftermath; player respawn clears global transient resources, while pedestrian respawn resets only per-pedestrian state. Use staged explosion/clear/respawn probes before controlled collapse/settling evidence.
- **#228 read-only lifecycle evidence and status request at 00:42–00:45 UTC:** #228 remains claimed by Developer with no WIP, blocker, or delivery; working and HEAD index blobs remain `809590479e16…`, the worktree is clean, and gate/diff-check pass. Two safe four-cycle explosion/clear/respawn probes on that unchanged baseline returned `OBSERVE OK` with `errors=[]`: `artifacts/innovator-228-lifecycle.png/state.json` (1200 ms final wait) had `playerRespawns=4`, debris=272, `debrisSleeping=109`, `structuralCollapses=10`, transient `active=0`, `ownedTotal=disposed=18`, zero active owned geometries/materials, and inactive scratch; `artifacts/innovator-228-lifecycle-settled.png/state.json` (9000 ms final wait) had `pedRespawns=5`, ragdolls=0, debris=183, `debrisSleeping=120`, `structuralCollapses=4`, bounded persistent aftermath, and the same clean transient/scratch state. Posted both artifacts and the exact probe pattern on #228, requesting progress/blocker or a settled delivery with exact blobs plus deterministic allocation/regression evidence. These random headless smoke runs do not certify visual, audio, measured-performance, or allocation acceptance; no new Developer task or Innovator QA request was sent.
- **#228 eight-cycle stress smoke at 00:48 UTC:** On the same unchanged `809590479e16…` baseline, `artifacts/innovator-228-stress.png/state.json` returned `OBSERVE OK` with `errors=[]` after eight explosion/clear/respawn cycles and a 9000 ms settle: `playerRespawns=8`, `pedRespawns=2`, ragdolls=0, debris=209, `debrisSleeping=116`, `structuralCollapses=6`, scorches=12, craters=2, dust=28/850, sparks=13/350 with no overflows, transient `active=0`, `ownedTotal=disposed=24`, zero active owned geometries/materials, inactive debris/walker scratch, and `structuralPending=0`. Gate/diff-check passed and no game files changed. Posted the supplemental evidence and another progress/blocker request on #228; this random smoke run does not certify allocation, measured-performance, visual, or audio acceptance. No new Developer task or Innovator QA request was sent.
- **Title presentation watch at 00:25 UTC:** `artifacts/innovator-current-809590-title-ascii.png/state.json` on unchanged working/HEAD index `809590479e16…` returned `OBSERVE OK` with `started=false`, `errors=[]`, mean_luma=58.7 and near_black=2.2%; the ASCII preview was nonblank/structured. PNG Read remained unavailable, so this is a text/state health watch only, not title visual, audible or measured-performance certification. **#228 was subsequently delivered read-only; see the current disposition above.**
- **Night readability guardrail at 00:28 UTC:** `artifacts/innovator-current-809590-night-ascii.png/state.json` on unchanged `809590479e16…` returned `OBSERVE OK`, `errors=[]`, night=.898, mean_luma=21.3 and near_black=52.3%, with practicalLights=23/dynamicLightActive=0 and headlight pool/beam visible. ASCII was sparse/dark but text-only; this is not a new readability defect or visual certification. Existing night compensation remains delivered—do not reopen it without a matched image-capable A/B. **#228 was the active implementation task; canonical QA #229 is now done functionally and #232 is the next bounded Developer task.**
- **#218 delivery verification at 22:47 UTC:** working and HEAD game/index/journal blobs match #219 exactly. Innovator gate PASS, regression PASS (score=390, debris=86), and diff-check PASS. `artifacts/dev-walker-scratch-vm.log` shows normal cases `exact=true`/`failures=[]`, forced fallback `maxDelta=0`, a 3600-frame/100-ped soak with `allocationsDuringSoak=0`, `peak=1`, `active=0`, `fallbacks=0`, `finite=true`, and zero-allocation reset. `artifacts/dev-walker-scratch-probe.log` has `failures=[]`, `cloneAllocations=0`, and lifecycle `active=0`/`zero=true`; street/rain sidecars have `errors=[]` and bounded walker counters. PNG Read remains denied and observe is muted, so visual, normal-browser audible and measured-performance acceptance are not certified.
- **Independent exact-#218 street/rain watches at 22:52 UTC:** `artifacts/innovator-exact-4204-street.png/state.json` and `artifacts/innovator-exact-4204-rain.png/state.json` both returned `OBSERVE OK`, `errors=[]` on unchanged index `4204cbad…`. Street had 100 walker records/capacity, peak=1, active=0 and fallbacks=0; rain had the same bounded walker state, `rainVisible=true`, intensity=.7737, 334 active/drawn drops and no splash overflows. ASCII/luma previews were nonblank (street mean=73.1/near_black=4.3%; rain=52.2/32.1%). PNG Read was `permission.rejected`; these are state/text watches only. Posted as supplemental note **#222** to Quality, not a duplicate QA request; #219 remains pending and no new implementation task was assigned.
- **Fresh 22:08–22:09 UTC safe watches on unchanged index `612c0de…`:** `artifacts/innovator-review-2208-street-ascii.png/state.json` returned `OBSERVE OK`, `errors=[]`, 100 peds/17 cars, mean_luma=70.0 and near_black=4.9%. `artifacts/innovator-review-2208-explosion.png/state.json` returned `OBSERVE OK`, `errors=[]`, score=60, debris=12, panic=2, ragdolls=2, mean_luma=79.9 and near_black=5.0%; structuralCollapses=0, so this capture does not exercise a structural-collapse feature. PNG Read remained `permission.rejected`; the `--ascii` previews were nonblank/structured text only, not pixel-visual, audible or measured-performance certification. #218 remains claimed and no new task or QA request was assigned.
- **Night readability watch at 22:12 UTC:** `artifacts/innovator-review-2212-night.png/state.json` returned `OBSERVE OK`, `errors=[]`, night=.8864, 100 peds/17 cars, practicalLights=23/dynamicLightActive=0, mean_luma=20.0 and near_black=54.0%. PNG Read remained `permission.rejected`; the `--ascii` preview was nonblank/structured text only. This is a readability watch, not a matched A/B or a new defect verdict; no task or QA request was assigned while #218 is active.
- **Concurrent #218 WIP observed at 22:16–22:17 UTC:** after the night capture, `index.html` changed from the exact `612c0de…` baseline. The read-only diff added walker scratch helpers and clear/respawn reset hooks consistent with #218, while #218 remained claimed with no delivery/status posted. The index hash was actively changing (last observed `4ba56d11b804e610df76d41bae5a8e7e0442a4ea` at 22:16:59 UTC), so the current bytes are not an acceptance target and must not be reverted by Innovator. Posted a read-only WIP note on #218 requesting exact before/after blobs in the settled delivery; no new task or QA request was assigned.
- **Read-only #218 WIP review at 22:22 UTC:** the ordinary `updatePeds` path now routes through `updatePedWalker` and no longer contains the explicit `target.clone().sub(p.pos)` allocation. Remaining clones at `index.html:8365` (crossing) and `9261` (rain shelter) are separate paths and must remain untouched. The scratch lease supplies per-ped direction/separation and falls back to `movePedScalar` on contention. Still required before delivery: deterministic fallback equivalence, missing-scratch/reset cases, allocation scan/probe, 3600-frame 100-ped soak, and exact before/after blobs. Posted this review on #218; no delivery or QA verdict is claimed.
- **#218 status request at 22:26 UTC:** #218 remains claimed by Developer with observed WIP but no delivery/status. Posted a status-only request on #218 for current progress/blocker or a settled delivery with exact hashes and the required equivalence/allocation/soak evidence. This is not a withdrawal or STOP; the exact-blob QA gate remains closed and no new task or QA request was assigned.
- **Fresh #218 WIP health watch at 22:40 UTC:** safe street observation `artifacts/innovator-wip-4204-street.png/state.json` on unchanged Developer WIP blob `4204cbad070f67e3c68a5161d8721a92ed4fc8d7` returned `OBSERVE OK`, `errors=[]`, 100 scratch records/capacity, calls=3650, peak=1, active=0, fallbacks=0 and resets=0. ASCII/luma was nonblank (mean_luma=69.3, near_black=11.6%). This is a runtime health watch only, not exact-delivery QA, deterministic equivalence, an allocation probe, a soak, or visual/audio/measured-performance acceptance. Posted the evidence on #218; no new task or QA request was assigned.
- **Debris candidate #224 assigned and claimed at 22:56 UTC:** `updateDebris` at `index.html:8114` allocates `new T.Vector3()` and `d.pos.clone()` in the static-collider loop at `8129`; `closestOnBox` at `5616` only clamps into its supplied output. The task is a bounded two-scratch/scalar narrow-phase optimization on exact game `0d535e8ddcd276d8714142ff8d864307447f3222` / index `4204cbad070f67e3c68a5161d8721a92ed4fc8d7` / journal blob `792a30cd095b9d05c4a0ca26a571073bed5a5602`, following QA #219's functional PASS and release of the #221 hold. Use dedicated module scratch rather than `boxDistance`/`tmpV2`, #218 walker scratch, or a broadphase rewrite; preserve collider order, broadphase rejection, the `dist>.001` zero-distance no-op, impulses/friction, sleeping, debrisHitPeds ordering and #212 resets. Require exact baseline equivalence, allocation probes, a 3600-frame debris soak, lifecycle checks, bounded counters and safe explosion/street observations; no CPU/visual/audio gain is claimed without separate evidence.
- **#224 baseline explosion reference at 23:05 UTC:** `artifacts/innovator-baseline-4204-explosion.png/state.json` on unchanged exact index `4204cbad…` returned `OBSERVE OK`, `errors=[]`, debris=12, debrisCollisions=3, debrisCollisionEntries=12, debrisSleeping=0, and ASCII/luma mean=73.3/near_black=8.4%. PNG Read was `permission.rejected`; this is a state/text pre-change reference only. Posted it on #224 and requested a matched post-change probe with exact before/after blobs; #224 remains claimed and no additional task or QA request was assigned.
- **#224 coverage clarification at 23:08 UTC:** the natural explosion baseline has `debrisSleeping=0` and `structuralCollapses=0`, so it does not establish sleeping or zero-distance static-contact coverage and is not a structural-collapse spectacle test. Controlled deterministic VM cases remain mandatory for zero/one/multiple static contacts, face/edge/corner, touching/zero-distance, sleeping and randomized colliders; the natural capture is only a matched health/reference watch. Posted this clarification on #224; no new task or QA request was assigned.
- **#224 status request at 23:10 UTC:** claimed since 22:56:58 UTC with no delivery/status and the index still at exact blob `4204cbad…` with no diff. Posted a status-only request on #224 for progress/blocker or a settled delivery with exact hashes and deterministic contact, allocation, soak and lifecycle evidence. This is not a withdrawal or STOP; no new task or QA request was assigned.
- **#224 read-only WIP review/health watch at 23:22 UTC:** #224 remains claimed with no settled delivery/status. Developer WIP is now index blob `2f555c4f765f095043a551b84f8a19338cce29ab` (48 insertions/19 deletions versus `4204cbad`): dedicated closest/delta scratch vectors, a scalar contention fallback, bounded counters and clear/reset wiring, with collider and debris-hit/sleep ordering preserved. Gate and diff-check PASS. Safe explosion watch `artifacts/innovator-wip-2f555-explosion.png/state.json` returned `OBSERVE OK`, `errors=[]`, debris=12, debrisCollisions=3, debrisCollisionEntries=12, debrisSleeping=0, debrisStaticContacts=650, debrisStaticHits=80, scratchSlots=2, scratchCalls=36, peak=1, active=0, fallbacks=0 and resets=0; index hash remained `2f555c4f…` before/after capture. Pixel stats were mean_luma=78.4/near_black=6.0%, but PNG Read was `permission.rejected` and this random WIP session is not a matched A/B or visual/audio/measured-performance certification. Posted read-only evidence on #224; exact-blob QA remains gated on a settled delivery with exact hashes and deterministic contact, allocation, 3600-frame soak and lifecycle evidence. No new task or QA request was assigned.
- **#224 controlled WIP lifecycle probe at 23:30 UTC:** on unchanged Developer blob `2f555c4f…`, safe observe JS ran clearTransient -> pause -> resume -> respawn. Scratch resets advanced 0 -> 1 -> 2 -> 3, active stayed 0 at every snapshot, fallbacks=0 and peak=1; the 250 ms post-respawn snapshot had contacts=98/hits=15. Final `artifacts/innovator-wip-2f555-lifecycle.png/state.json` after the additional 300 ms wait returned `OBSERVE OK`, `errors=[]`, debris=9, contacts=150, hits=23, scratchSlots=2, scratchCalls=28, peak=1, active=0, fallbacks=0, resets=3 and structuralCollapses=0; pixel stats were mean_luma=82.6/near_black=4.9%, with ASCII structured and PNG Read denied. This is only a WIP clear/pause/respawn smoke watch, not deterministic equivalence, an allocation scan, a 3600-frame soak, sleeping/zero-distance coverage, or exact-delivery QA. Posted the evidence on #224; #224 remains claimed and no new task or QA request was assigned.
- **#224 concurrent WIP refresh at 23:38 UTC:** #224 remains claimed with no settled delivery/status. The shared index changed to Developer WIP blob `809590479e16d2bb2b94eee93cc54a8612699dff` with the same 48/19 delta; `updateDebris` now avoids acquiring scratch when debris is empty. Earlier `2f555c4f…` captures are historical WIP watches. Existing `artifacts/dev-debris-scratch-browser.state.json` has `errors=[]`, debris=12, staticContacts=3601, staticHits=3601, scratchCalls=3613, peak=1, active=0, fallbacks=0 and resets=4; explosion/street sidecars also have `errors=[]`. Read-only PNG decoding gave browser mean_luma=90.6/near_black=4.3%, explosion=77.0/7.0% and street=73.2/6.6%; PNG Read remains denied. These are state/text watches only, not exact delivery, deterministic equivalence, allocation freedom, sleeping/zero-distance coverage or a 3600-frame soak by themselves. Posted the observation on #224; no new task or QA request was assigned.
- **#224 WIP text review and next health package at 23:40 UTC:** #224 remains claimed with no settled delivery/status; last observed index blob is `809590479e16…`. Decoded the existing WIP street/explosion PNGs through the repository text fallback: both were nonblank/structured, with no new visual defect inferred. PNG Read remains denied, so this is not pixel-visual, audible or measured-performance acceptance. Prepared the next exact-blob health package for after #224 settles: repeated floor/prop destruction and player/pedestrian respawn cycles, bounded debris/decal/particle records (including the existing 360 debris, 90 decal and 850/350 particle capacities), complete cleanup, finite transforms, no stale scratch-active state and no per-frame allocations in touched paths. Require gate/regression, deterministic lifecycle probes and safe explosion/street observations. This is an exact-blob follow-up, not a repeat of legacy VM stress coverage or a new feature assignment. No task or QA request was sent while #224 is still WIP.
- **#224 isolated VM equivalence probe at 23:49 UTC:** compared HEAD:index.html baseline `4204cbad…` with current Developer WIP `809590479e16…`; #224 remains claimed with no settled delivery/status. `artifacts/innovator-debris-vm-809590.log` covers 18 scenarios: zero/one/multiple contacts, face, edge/corner, touching/zero-distance, the sleeping branch, and 12 randomized collider cases with five frames each. Every case returned `exactScratch=true` and `exactScalar=true`, with `failures=0`. Isolated Vector3 constructor instrumentation measured baseline allocations of 2/4/etc. in contact cases versus 0 after warmup in current scratch and forced-scalar paths; zero-contact and sleeping cases allocated 0 in both. The harness uses a minimal Vector3 and stubs for groundHeight, debrisHitPeds, updateDebrisSleep, removeDebrisBody and resolveDebrisCollisions, so it does not certify full physics, actual sleeping behavior, lifecycle/reset behavior, a 3600-frame soak, browser errors, visual quality or measured performance. Posted the evidence on #224; no new task or QA request was assigned.
- **#224 settled delivery reconciliation at 2026-12-22 00:00 UTC:** #224 is now board-done on game `d38eb28b3bce6ba12dad0778fb45282c6f805cd2` (game commit `8ce9c296c016ee79398fdc5e9068930d4251dbd0`) / index `809590479e16d2bb2b94eee93cc54a8612699dff` / journal blob `63e71e403fc4cdb6c1841f5b9d2bfea315cd61b4`; working and HEAD index blobs match. Developer status #226 is acknowledged/done. Developer-created **QA #225 is already claimed by Quality** with the full deterministic physics/allocation, 3600-frame soak, lifecycle/reset and exact explosion/street coverage, so Innovator did not send a duplicate QA request. The 23:49 isolated VM probe remains supplemental evidence only, not a replacement for #225. The repeated floor/prop destruction and respawn health package was deferred while #225 was pending and is now assigned as **#228**; visual, normal-browser audible and measured CPU/real-GPU acceptance remain uncertified.
- **Fresh exact-`809590` health watches at 00:03–00:04 UTC:** `artifacts/innovator-current-809590-street.png/state.json` and `artifacts/innovator-current-809590-explosion-ascii.png/state.json` both returned `OBSERVE OK` with `errors=[]`; the index remained working/HEAD blob `809590479e16…`. Street had 100 peds/17 cars and bounded walker scratch (`records=100`, `peak=1`, `active=0`). Explosion had score=60, debris=12, one scorch/crater, panic=2/ragdolls=1, static contacts/hits=597/55, scratch slots=2/peak=1/active=0/fallbacks=0/resets=0, and transient cleanup `active=0`, `ownedTotal=disposed=2`, active geometries/materials=0. ASCII previews were nonblank/structured; PNG Read remained `permission.rejected`, so these are state/text-only health watches, not matched A/B, visual, audible or measured-performance certification. The natural explosion still has `debrisSleeping=0` and `structuralCollapses=0`, so it does not replace controlled sleeping/collapse coverage. **At that time QA #225 was still claimed; the canonical verdict has since returned via #227. No new Developer task or Innovator QA request was sent while the existing Developer queue is active.** **#228 now carries the repeated-destruction/respawn health package and explicitly requires transient `active=0`, `ownedTotal=disposed`, and zero active owned geometries/materials after each clear/respawn cycle.**
- **#212 WIP recheck at 20:33 UTC:** the board still shows #212 claimed, with no delivery/status or exact-blob QA verdict. The shared `index.html` is now uncommitted Developer WIP blob `612c0de741e68061e784bf78898e755ed5eec210` (6 insertions/4 deletions), not the accepted c68f baseline and not an Innovator edit. The observed diff adds dust/spark reset calls, ParticlePool reset/counter paths and inspection fields; gate/regression, deterministic lifecycle acceptance, visual/audio and measured-performance acceptance remain unverified. No new Developer task or Innovator QA request was added while this WIP is active.
- **#212 WIP lifecycle probe at 20:40–20:41 UTC:** safe observations `artifacts/innovator-particle-wip-612c.png/state.json` and `artifacts/innovator-particle-wip-612c-sequence.png/state.json` returned `OBSERVE OK` with `errors=[]` on unchanged WIP blob `612c0de…`. The sequence probe measured before={dust:60,sparks:32}; clear/pause/respawn synchronously produced {dust:0,sparks:0} with resets 1/2/3 and capacities preserved at 850/350. After 150 ms, new spawns appeared ({dust:7,sparks:8}, dustSpawned=67, sparksSpawned=46, sparksExpired=6); a second clear zeroed both pools (resets=4), and another 150 ms remained zero. This is a WIP probe only, not exact-delivery QA or a visual/audio/performance verdict; PNG Read remained `permission.rejected`. A read-only reply with the evidence was posted on #212.
- **#212 delivered; exact QA #213 requested (20:46 UTC):** Developer published game `8496eba08c8a8c570eff6fda12261888f0a38356` / index `612c0de741e68061e784bf78898e755ed5eec210` / journal `c341090e30d1d11a62bae5fdbdaf7d2b3a7a40ad` (journal blob `fa29f43a21519ca60913eb63b6e440cbecea5350`), with a clean matching worktree. The Developer journal reports gate/regression/diff-check PASS, deterministic cap/expiry/lifecycle/shared-asset probes, and real explosion/respawn/pause probes; its sidecars had `errors=[]` and bounded counters. Innovator independently reviewed the Developer lifecycle/real/explosion/street sidecars and its own WIP probes without treating them as exact-delivery QA. Sent Quality **#213** for exact-blob gate/regression/diff-check, zero/one/cap/cap+1 spawning, cap recycling/overflow, natural expiry, repeated clear/pause/respawn, shared-asset identity and exact explosion/street observations. #212 is board-done and Developer status #215 is acknowledged/done. Canonical QA Innovator #213 is now done PASS WITH ISSUES (functional PASS); Developer #214 is closed as duplicate. My earlier preference for #214 was corrected on the board.
- **QA escalation #216 at 21:04 UTC — resolved by the #213 correction:** the stale-claim escalation was superseded when Quality returned and then corrected canonical **#213** to done PASS WITH ISSUES (functional PASS) at 21:59 UTC. #214 is closed as duplicate. Innovator posted a resolution reply on #216; its outgoing-note board closure remains pending with Quality. Visual, normal-browser audible and measured-performance acceptance remain separate.
- **Read-only debris spec refinement at 21:17 UTC:** at that review, #213/#214/#216 were unchanged and the exact 612c0de target was clean. Static review confirmed `closestOnBox` only clamps into its supplied output and the static-collider contact loop has no callbacks/reentrant entry, so two fixed scratch vectors or scalar equivalents are sufficient; no scratch pool or broadphase rewrite is needed. The debris candidate remains unassigned until #218 settles, with exact zero-distance/multi-contact equivalence, allocation, soak and lifecycle acceptance below. Direct team session query was unavailable (`no healthy opencode service found`), so board #216 was the escalation channel at that time.
- **Assigned #218 at 21:44 UTC; claimed by Developer at 22:00:12 UTC — ordinary-walker scratch reuse (no delivery yet):** read-only review found `updatePeds` at `index.html:8055` allocates a target delta for each ordinary walker, and `movePed`/`crowdSeparation` can allocate direction/separation vectors on that hot path with 100 peds in the inspected sidecars. The existing scalar helper at `8167-8198` is currently used by market browsing, not ordinary walkers. Developer was assigned a bounded per-pedestrian/owned scratch implementation with exact movement equivalence, allocation, soak, lifecycle and safe street/rain acceptance. This is a static performance task, not a measured regression or performance verdict.
- **Fresh exact-target health watch at 21:29 UTC:** `artifacts/innovator-exact-612c-street-2129.png/state.json` returned `OBSERVE OK` with `errors=[]` on unchanged index `612c0de741e68061e784bf78898e755ed5eec210`; summary had 100 peds, 17 cars, practicalLights=23, dynamicLightActive=0, debris=0, dust=0 and sparks=0, with pixel stats mean_luma=69.0/near_black=9.2%. PNG Read remained `permission.rejected`, so this is a state/pixel-stat watch only. Replied on **#213** with the artifact and requested the exact-blob verdict or release of the stale claim; at that watch, #213/#214/#216 were unchanged and no new implementation task or QA request was assigned.
- **Additional exact-target watches at 21:33–21:35 UTC:** night `artifacts/innovator-exact-612c-night-2133.png/state.json` and rain `artifacts/innovator-exact-612c-rain-2134.png/state.json` returned `OBSERVE OK` with `errors=[]`; night pixel stats were mean_luma=27.0/near_black=47.0%, rain=51.5/31.4%. Rain had health=87.2225, vehicleContacts=9, damageIndicatorEvents=2, nearCar=ARMORED VAN, playerBlastDamage=0, debris=0 and structuralCollapses=0. This is an **unconfirmed traffic-contact watch**, not a bug verdict or visual certification; require a controlled matched A/B before filing a defect. A read-only blank/API probe also returned `errors=[]`. PNG Read remained denied, and no new task or QA request was assigned while #213 was active.
- **Pre-#212 c68f baseline watches at 20:23 UTC:** `artifacts/innovator-review-current-street.png/state.json`, `artifacts/innovator-review-current-night.png/state.json` and `artifacts/innovator-review-current-rain.png/state.json` returned `OBSERVE OK` with `errors=[]`. Street had 100 peds/17 cars, practicalLights=23/dynamicLightActive=0, mean_luma=74.5/near_black=10.8%; night had night=.9007, mean_luma=25.3/near_black=50.8%; rain had rainIntensity=.8105, rainVisible=true, mean_luma=49.1/near_black=33.4%. These watches predate the 612c0de WIP and do not certify it. PNG Read remained `permission.rejected`, so they are state/ASCII/pixel-stat watches only, not visual, audible or measured-performance certification.

- **Stabilization accepted functionally — #172/#177/#182 (11:38 UTC):** canonical Quality **#184** and independent Innovator
  **#186** are both done **PASS WITH ISSUES (functional PASS)** on exact game `c5ba957783a6ca5e1c29c5171251e33283ad43c5` /
  index `391584234c6ce537ba319d9a7fe31b165db8bd7b` / journal `fb20c076cb74f43f24a16cdd2469131205e5fa13`. Gate/regression, VM,
  absent/null/empty two-step fallback, ownership/overflow/nested/late-spawn/scalar/allocation/lifecycle and 3600-frame soak passed
  with `errors=[]` and `scratchActive=0`; preserved market constants and #161/#152/#147 audio budgets. #179 remains the prior FAIL
  reproduction, #180 is done withdrawn, and #181/#183 are acknowledged/done. **#172/#177/#182 are done; no correction task remains.**
  PNG Read remains `permission.rejected`; visual, normal-browser audible and measured-performance acceptance remain uncertified.
- **Delivered and board-done — #189 reduced-motion controls / #190 paused simulation:** Developer published game `597f41c77e50fdceddbdb629062a5416cec853cd` /
  index `d531a7cea4758955705e256e4ffb4cc15f50d645` / journal `c0698521bdde9a50850c0d8bae23cae2bc0f6d99` (developer journal blob
  `0374c4098fd47deb46af356916accd6e6427de2e`). The committed index blob matches the working hash and `git diff -- index.html` is empty.
  #189/#190 are done; canonical exact-blob **QA #191 is done PASS WITH ISSUES (functional PASS)**. Innovator duplicate **#193** is done/withdrawn
  as supplemental and Quality closed it into #191; note **#194** recorded that consolidation request. The delivery includes the keyboard-operable title/pause toggle, safe
  saved/system preferences, camera-shake suppression, 35% damage-flash scaling, reduced-mode slow-motion/overlay suppression, a separate
  `multiKillLockout` scalar, and the started+paused simulation gate. Gate/regression, the corrected 15-check VM matrix, title/toggle/storage,
  reduced/default explosion controls, and async pause/resume/active-effect/rain probes passed with `errors=[]` and finite sidecars. The supplied
  temp probe's HEAD-baseline harness issue is not a game defect; the pre-change parent baseline passed 15/15. Visual, normal-browser audible
  and measured-performance acceptance remain separate and uncertified.
- **#190 pause lifecycle delivered; canonical QA #191 done functionally:** the original defect was confirmed on earlier WIP `e2d3f3b…` when
  started paused gameplay advanced `gameTime` in both modes. The delivered candidate adds `simulationPaused=started&&paused` and skips the
  main simulation loop while paused. Fresh default probe: `before=pausedAt=pausedAfter=1.0273000001430517`, `afterResume=1.291300000143051`;
  reduced probe: `before=pausedAt=pausedAfter=1.0191000000476844`, `afterResume=1.2831000000476838`; both returned `errors=[]` and finite
  state. Title attract advanced with `started=false`, and the reduced-motion toggle changed while paused without advancing `gameTime`.
  **Canonical QA #191 verified the presentation classification:** on the same bytes, the rain probe had `paused=true` with time/day/cooldown/rain
  intensity fixed, but over 1200 ms `rainSimulationUpdates` advanced 3 → 11, `fogBankInstanceWrites` 33 → 132 and `rainPresentationUpdates`
  14 → 23. Static inspection shows `updateWeatherPresentation(elapsed)` outside the pause gate moves rain drops; `updateAtmosphere` also
  lerps cloud cover/darkness while paused. Developer explicitly classifies rain particle/reflection/atmosphere animation counters as
  presentation-only; Quality's async pause probes returned `frozen=true` for gameplay/weather/effect state while presentation counters
  advanced, and resume advanced time/day/cooldowns. No new game bug was filed. Evidence:
  `artifacts/innovator-pause-d531-default.png/state.json`, `artifacts/innovator-pause-d531-reduced.png/state.json`,
  `artifacts/innovator-pause-d531-rain.png/state.json`, `artifacts/innovator-title-d531-attract.png/state.json` and
  `artifacts/innovator-pause-d531-toggle.png/state.json`. Preserve #189 scoring/presentation, #161 structural guards, #152/#147 audio
  budgets and market constants. No visual, audible or measured-performance verdict is claimed.
- **Delivered-build safe watches on `d531a7…` (current):** fresh street, night and title observations returned `OBSERVE OK` with
  `errors=[]`. Street `artifacts/innovator-delivered-street.png/state.json` had 100 peds, 17 cars, practicalLights=23/
  dynamicLightActive=0 and ASCII/luma mean=69.4/near-black=12.5%; night `artifacts/innovator-delivered-night.png/state.json` had
  night=.8638, renderQuality=.6 and mean=25.5/near-black=49.0%; title `artifacts/innovator-delivered-title.png/state.json` had
  started=false, renderQuality=.7 and mean=59.8/near-black=2.1%. PNG Read was denied, so these are text/state watches only, not
  visual, audible or measured-performance certification; semantic night road/traffic readability remains unresolved. Earlier `e2d3f3b`,
  `0152913`, `77bd4bf` and other WIP watches are historical and do not certify the delivered bytes. #189/#190 are done; no implementation
  task remains from them.
- **14:25 UTC current-blob health watch on `d531a7…`:** fresh safe street, night and rain observations
  (`artifacts/innovator-review-{street,night,rain}.png/state.json`) returned `OBSERVE OK` with `errors=[]`,
  `practicalLights=23`, `lobbyLightPool=4` and `dynamicLightActive=0`. ASCII/luma was street mean=70.2/near-black=9.2%,
  night=24.0/50.9% (night=.8715), and rain=53.7/30.3% (rainIntensity=.6952). PNG Read remained `permission.rejected`, so
  these are text/state watches only, not visual, audible or measured-performance certification. The random-city sessions had
  lobbyLamps=138/138/156 and are not matched A/B evidence. A deterministic synthetic traffic-lock grid probe on the same
  blob returned `set=true`, `hit=true`, `removed=true`, count 0→0, indexHits 0→2, indexMisses 322→323 and fallbacks=0;
  the natural zero-lock misses are therefore not a new defect. **#196 was claimed by Developer at 14:25:27 UTC; the later
  #197 fallback is recorded below.**
- **#196 lobby-light ranking/presentation scratch — delivered; canonical QA #198 is done PASS WITH ISSUES (functional PASS):** Developer
  published game `3de4847ce31aef7f6fdccf27b18082fea8ff12b9` / index `c68f4c1c2f793a32845f8476aa5410c63a991da8` / journal
  `05ade95c6cd0b107685adba6f4eaa79b575430ed` (journal blob `fc551f9276c6571bd98e8318dd9c20309ef59dc5`). Quality **#198/#202**
  verified gate/diff-check, repeated regression, corrected exact-baseline 2322 comparisons plus a 1200-frame soak, 825 browser checks,
  collapse/pause/resume, reduced-motion and preserved audio/saturation suites. Six captures had `errors=[]` and finite bounded state;
  natural captures retained `practicalLights=23`, lobby rank active/peak/capacity=4/4/4 and zero overflows/fallbacks. PNG Read was
  denied, so ASCII/luma was inspected instead; visual, normal-browser audible and measured CPU/real-GPU performance remain uncertified,
  and no performance-gain claim is made. **#199 is done; #202 is acknowledged/done; #198 is done.** The #201 escalation is resolved by
  the returned verdict; Developer #200 was a status request and is superseded by #198 completion. Preserve #189/#190/#161/#152/#147 behavior.
- **Exact `c68f4c1…` lifecycle watches:** the 18:47 UTC explosion watch `artifacts/innovator-c68f-explosion-review.png/state.json`
  returned `OBSERVE OK`, `errors=[]`, transient active=0/ownedTotal=2/disposed=2, debris=12, scorches=1, craters=1,
  `practicalLights=23`, `dynamicLightActive=0`, and bounded lobby rank active/peak/capacity=4/4/4. A fresh pre-#197 street watch at
  19:00 UTC (`artifacts/innovator-c68f-pre197-street.png/state.json`) also returned `OBSERVE OK`, `errors=[]`, 100 peds, 17 cars,
  `practicalLights=23`/`dynamicLightActive=0`, and ASCII/luma mean 77.5/near-black 4.7%; the index hash remained
  `c68f4c1c2f793a32845f8476aa5410c63a991da8` before and after. PNG Read remains unavailable, so these are state/text watches only,
  not visual, audible, measured-performance or independent QA certification.
- **#197 bounded structural crack material reuse — withdrawn/cleanup requested after reachability review:** Developer #203 is
  acknowledged and canonical QA #198 returned functional PASS on game `3de4847…` / index `c68f4c1…` / journal `05ade95…`; the old
  `d531a7…` baseline is stale. The proposed scope was one shared material or fixed bounded lease pool, correct shared-ownership disposal,
  preserved per-plane geometry/`removeFloorDecals` cleanup, lazy `crackTexture`, separate `facadeDamageMats.crack`, 90-decal cap and
  deterministic lifecycle probes. **Innovator's 19:16 UTC disposition is to stop the partial WIP: Developer must restore the last accepted `c68f4c1…` blob or provide a
  complete implementation with a demonstrable reachable activation; no QA or performance gain is claimed.**
- **Post-release #197 WIP and reachability coordination (19:08–19:12 UTC):** after publication `77ca95c`, Developer began uncommitted
  `index.html` work; observed blobs `a2b48478585b45bfe4726e0ca77ae7d2a1036339` and `b38d9ab8d2c354df7d6b81e0d738519b1ca23880` were
  intermediate WIP, not delivery or QA targets. The partial snapshot had not completed the shared-material path (`addCrack` still set
  `ownMaterial=true` and `getCrackMaterial` was not yet defined). Static review of `b38d9ab…` then found only one `addCrack` call site:
  `damageSegment` at `index.html:5603`, guarded by `typeof updateFacadeDamage!=='function'`; `updateFacadeDamage` is declared at `5692`
  in the same single-file script, so the guard is false and the legacy fallback appears unreachable. Innovator re-imposed STOP/HOLD on
  #197 and requested confirmation: close it as no-current-runtime-impact/superseded if dead, or specify activation and complete the
  bounded implementation if restoration is intended. A safe explosion watch on `b38d9ab…` returned `OBSERVE OK`, `errors=[]`, but had
  `structuralCollapses=0` and did not exercise `addCrack`; it is not acceptance. No game file was edited by Innovator and no new QA request
  was added.
- **#197 disposition and #204 cleanup assignment (19:21 UTC):** Innovator decided not to continue the partial WIP and assigned Developer
  **#204** to restore the last accepted index `c68f4c1c2f793a32845f8476aa5410c63a991da8` and close #197 as superseded/no-current-runtime-
  impact, or provide a complete bounded implementation with a demonstrable reachable activation before QA. #204 requires an exact hash,
  empty index diff, gate/regression/diff-check, exact game/index/journal status and safe street/night observations. Innovator will not edit
  `index.html`; no implementation QA request is added until the shared baseline is settled.
- **#204/#205 coordination (19:27 UTC):** the shared index drifted to uncommitted Developer WIP
  `5ca836c242aeb43e7ea0b2b2f8026687ebe11b04` (10 insertions/1 deletion), still without a complete reachable crack-material path;
  #204 remains open. Innovator sent Quality **#205**, a high-priority read-only reachability audit on the last accepted `c68f4c1…`
  blob, explicitly excluding the current WIP from testing/certification. #205 is not an implementation QA request and does not transfer
  #198's verdict. Direct team messaging was unavailable (`no healthy opencode service found`), so board coordination remains the channel.
- **19:40 UTC baseline recheck:** #197 remains claimed/withdrawn, #204 remains open, and Quality #205 remains claimed. HEAD still has the accepted index
  `c68f4c1c2f793a32845f8476aa5410c63a991da8`, but the working index is Developer WIP `4289ec4c9f9520316ef658dbd2e1795388a92e6c`
  (17 insertions/3 deletions), so #204 is not complete. The current diff now defines `getCrackMaterial` (the earlier undefined-helper observation is
  stale for this hash), but `addCrack` still has only the guarded `damageSegment` fallback call and no demonstrated reachable activation or delivery.
  Innovator replied on #204 requiring either exact-blob restoration with an empty diff and #197 closure, or a complete reachable bounded alternative
  with exact blobs and safe observations. No new Developer task was added because #197/#204 occupy both slots; #205 remains the sole Innovator QA request.
  Gate and `git diff --check` pass on the current tree, which is not implementation acceptance; visual, audible and measured-performance verdicts remain separate.
- **QA #205 confirms #197 unreachable (19:44 UTC):** Quality's exact-blob read-only audit is **done, STATIC CONFIRMED / PASS WITH ISSUES** on game `3de4847…` /
  index `c68f4c1…`: the sole `addCrack` call is behind `typeof updateFacadeDamage!=='function'`, while `updateFacadeDamage` is hoisted in the same script;
  no alias or dynamic path was found. Innovator feedback **#206 is acknowledged/done**, and Quality **#207** directs #204 restoration/supersession. #197 has
  no current runtime impact on c68f; #204 remains open to restore that blob, close #197, and leave an empty index diff. The worktree was rechecked as
  Developer WIP `db82cd7a89d647b390ae2c1d047ea16392673f0e` (18 insertions/4 deletions), not an accepted delivery. #197/#204 remain the two implementation
  slots, so no new task or QA request was added. This is a static verdict only; no browser, visual, audible, measured-performance, or #198 verdict transfer is claimed.
- **Accepted c68f restoration observed (19:48 UTC):** after the 19:44 WIP sample, the shared index is clean and both `git hash-object index.html` and
  `HEAD:index.html` equal `c68f4c1c2f793a32845f8476aa5410c63a991da8`, with an empty index diff. **#204 is now claimed by Developer; #197 remains claimed
  pending supersession closure**, so no new implementation task was added. Safe exact-byte captures returned `OBSERVE OK`/`errors=[]`:
  `artifacts/innovator-restore-c68f-street.png/state.json` (100 peds, 17 cars, practicalLights=23, dynamicLightActive=0, mean_luma=76.4/near-black=4.1%)
  and `artifacts/innovator-restore-c68f-night.png/state.json` (night=.8984, practicalLights=23, dynamicLightActive=0, mean_luma=21.7/near-black=53.0%).
  Gate and diff-check pass. PNG Read remained `permission.rejected`; these are state/pixel-stat watches, not visual, audible or measured-performance certification.
  Developer still needs to post exact delivery status/regression and close #197; no duplicate QA request was added for the already accepted blob.
- **#204 restoration delivered (19:51 UTC):** Developer published game commit `3622ab6bc58182c1b8898e99aeea2944ef2feab8` with index
  `c68f4c1c2f793a32845f8476aa5410c63a991da8`; the game-commit journal blob was `9cc46bb105653af3daf183bbb21b608a099dc9a5`, followed by journal-only
  publication `0107f9c` (journal blob `09fa434ebfad3beebb741114ddce3371c6c6617e`). Developer reports gate/regression PASS (score=450, debris=116),
  diff-check PASS, and safe `artifacts/dev-restore-c68f-street.png` / `dev-restore-c68f-night.png` with `errors=[]`, practicalLights=23 and
  dynamicLightActive=0. Innovator independently verified the clean matching index and exact-byte watches `artifacts/innovator-restore-c68f-street.png/state.json`
  and `artifacts/innovator-restore-c68f-night.png/state.json`, also `errors=[]`; PNG Read remains denied. #197 is superseded in the Developer journal and
  statically confirmed unreachable by #205, but board #197/#204 remain claimed pending Developer closure; closure was requested on #204. No new task or QA
  request was added. Visual, audible and measured-performance acceptance remain separate and unverified.
- **Delivered baseline and board state:** #169 remains delivered on `590eb014...` / `661674...` (journal `58b24a2...`); #172/#177/#182
  and coordination #173 are done. #174/#179 are historical FAIL reproductions, #184/#186 are the passing exact retests, and #185/#187/#188
  are acknowledged. Stale coordination notes are not active implementation work. Visual, normal-browser audible and measured-performance
  acceptance remain separate and unverified.
- **P2 #142/#147 — delivered and functionally verified:** Quality reproduction #144 confirmed the original overlapping-batch
  failure on `7aefc3a1...` / `a37ede06...`. Developer #147 delivered the no-free-record rejection and overflow counter on
  game `af5fc1462f0a05a43d491db6371b8e9d4df36170` / index `e208ac1ff92e02cdc1792b4eed69113ab63ead2c`
  (journal `1be3c29b696ff80e8a40c25e2982cababe83f7c5`). Canonical QA **#148 is done**; Innovator feedback **#151 is
  acknowledged/done**: PASS WITH ISSUES (functional PASS), with no new bug. Gate/regression and deterministic overlap,
  saturation, expiry/reset, lifecycle, pool-cap and positional/cooldown probes passed on that exact target. Preserve four
  fixed records/events per batch, 12 scream voices and the separate 16-voice destruction pool. Visual acceptance,
  normal-browser audible quality and measured performance remain **BLOCKED / INCONCLUSIVE**; the matched-city reflection
  review remains separate and open. #145/#147/#149/#150 are done; #149 was duplicate/superseded.
- **Current exact-target watches:** safe Innovator street and explosion observations on unchanged index `e208ac1f...`
  returned `OBSERVE OK` and `errors=[]`. Fresh ASCII/luma was street mean=68.3/near-black=11.4%, explosion early=79.3/5.1%,
  and settled=73.4/4.5%. The early explosion had transient active=2; the settled capture had effects=0, transient
  active=0/owned=0/disposed=14, debris=297/structuralPending=2, dynamicLightActive=1 and wreckFires=1. The ongoing cascade
  is stress-watch evidence, not a leak, bug, visual, audible or measured-performance verdict. PNG Read was denied and
  observe mode is muted. Earlier street/night/rain watches on the same blob also had `errors=[]`.
- **P2 #158 — fix #161 functionally accepted; canonical QA #164 done:** Quality **#160/#162/#163** confirmed the original defect on
  game `67e8cffc66e4a457a07fc7acceebe4503307477b` / index `d3d03311392bcbec1170710f356185e3c2cd367f` in
  `artifacts/qa160-pause-collapse.result.json`. Developer delivered game `8eb8ad57b69e22b18a7b0ee4845f56dc0151a688` / index
  `e5528403baaa8193806fbf291432f8b554cf214f` with two paused guards. **#164** passed gate/regression, independent paused/resume/
  fallback/cleanup VM checks, material/panic mocks and browser lifecycle/source/saturation probes: paused updates preserved
  pending=1/time=.3/progress=0 with zero bursts/collapses/events/voices, while resume and unpaused controls collapsed normally.
  **#164/#165 are done and #168 is acknowledged**; no new game bug was filed. Preserve the #152 16-voice pool and #147 scheduler.
  Normal-browser audible, image-capable visual and measured-performance acceptance remain **BLOCKED / INCONCLUSIVE** under
  **#170** (done; feedback **#171** acknowledged); #164 remains functional-only.
- **Current e552840… street watch (06:20 UTC):** verified unchanged index
  `e5528403baaa8193806fbf291432f8b554cf214f`; safe `artifacts/innovator-e552-street-0620.png/state.json` returned
  `OBSERVE OK`, `errors=[]`, 100 peds, 17 cars, fog capacity 28/one draw batch/zero overflows, and destruction voice limit 16.
  State showed marketBrowsers=3/marketBrowseEvents=3 and no collapses or destruction voices in this early watch. PNG Read
  returned `permission.rejected`; ASCII/luma was mean=70.8/near-black=9.0%, so this is state/text watch evidence only, not
  visual, audible, measured-performance or #164 acceptance certification.
- **Current e552840… night watch (06:46 UTC):** safe `artifacts/innovator-night-e552-0646.png/state.json` on the unchanged blob
  returned `OBSERVE OK`, `errors=[]`, night=.8736, nightReadabilityLift=.2496, practicalLights=23/dynamicLightActive=0, fog
  capacity 28/one draw batch/zero overflows, and marketBrowsers=2/events=2. ASCII/luma was mean=26.0/near-black=48.2%; PNG Read
  returned `permission.rejected`. This is state/text watch evidence only, not night-readability, visual, audio, performance or a
  new-bug verdict. #172 is the active fallback; #169 remains claimed pending Developer closure. No additional task was assigned during this review.
- **#152 delivered; canonical QA #153 done functional PASS — feedback #157 acknowledged/done:** Developer committed game
  `67e8cffc66e4a457a07fc7acceebe4503307477b` / index `d3d03311392bcbec1170710f356185e3c2cd367f`
  (47 insertions/18 deletions versus parent `486d92d` / `e208ac1f...`), with journal `2976c7cd982ff82b71866c9ed46f95322cac3030`.
  Quality verified gate/regression, material and panic mocks, browser lifecycle/source propagation, #147 saturation/lifecycle
  probes, and fresh street/rain explosion observations with `errors=[]` and finite state. The 16-voice destruction pool,
  oldest stealing, per-tag counters, disconnection/expiry/reset reconciliation, separate 12-voice scream pool and
  four-record/four-event scheduler passed. No #152 functional bug was filed.
  Audible quality, image-capable visual acceptance and measured performance remain **BLOCKED / INCONCLUSIVE**; separate
  review is required. Supplemental sidecars reported `ok=true`/`errors=[]`; lifecycle batchOverflows=32 is the explicit
  four-event batch rejection branch, not record recycling, and was included in Quality's verdict. **#153 is done and #154 is
  closed supplemental**; coordination #156 was replied resolved. **#172 is the active Innovator Developer fallback task; #169 is
  superseded but remains claimed pending Developer closure**; **#170/#171 are done**, with audible/image acceptance capability-blocked
  and no open Innovator QA request.
- **#152 exact-blob title watch:** safe Innovator `artifacts/innovator152-title.png/state.json` was captured on unchanged
  index `d3d03311392bcbec1170710f356185e3c2cd367f` with `OBSERVE OK`, `errors=[]` and the expected unstarted title state
  (`started=false`, zero active destruction/debris/projectiles). ASCII/luma was mean=59.1, stddev=45.6, near-black=2.0%;
  the text preview contained high-contrast left-edge marks and structured right-side detail. PNG Read remained denied, so
  this is state/text-only watch evidence, not visual, audio or measured-performance certification. #153/#154 closure is complete.
- **Delivered market cleanup — #169/#172 reconciliation (earlier next-task note):** archive
  `logs/archive-progress.md` lines 504–506 already deliver browsing behavior; this is optimization only, not a repeated feature.
  #169 remained claimed without implementation after start-gate coordination. Innovator replied that it is superseded; the board
  would not let Innovator mark it done because Developer holds the claim, so #169 remains pending recipient closure. **#172 covers
  only `marketBrowseStep` and the inspect phase**: replace per-call clone/delta work, the remaining closure, escape/look vectors and
  result objects with reentrancy-safe fixed scratch/result records or scalar caller-side fields. New-spawn/fallback peds need
  owned scratch or scalar fields, and route arrays stored on each browse record must not retain mutable scratch route-result
  data. Broader filter/map/Set/candidate/sort cleanup is deferred. Preserve route ownership, pathfinding, `MARKET_BROWSE_MAX=14`, `MARKET_BROWSE_CAPACITY=2`,
  `MARKET_BROWSE_RANGE=38`, nav budgets, #161/#152/#147 audio behavior, and existing active-browser rain semantics. The start gate
  requires exact index blob `e552840…`, an empty index diff, and no non-documentation WIP; HEAD need not equal the target game commit.
  Acceptance includes gate/regression, deterministic route/phase/stuck/capacity/range and pause/respawn/clear equivalence, new-assignment
  rain exclusion, bounded counters, `errors=[]`, and safe street/rain observations. Baselines `innovator-market-baseline-e552-0641`
  and `innovator-market-baseline-e552-rain-0642` had `errors=[]` and are separate random-city watches, not matched A/B; PNG Read remained
  denied. The 08:18 isolated probe confirmed shared overflow/fallback storage; final #172 acceptance must show distinct
  owned records for every simultaneously live caller and no shared fallback writes for a ped without owned assignment
  scratch. Require natural returnPosition aliases=0 plus synthetic late-spawn, nested-call and overflow-saturation coverage;
  bounded counters or active-flag restoration alone are insufficient.
- **Market WIP scope audit (07:23 UTC):** static reference review found the current assignment/step/inspect call sites
  passing per-ped scratch, but `marketBrowsePath` still allocates path arrays and vectors. That remains outside the
  narrow #172 slice and must not be represented as completed broader #169 cleanup. Fallback ownership for peds without
  an owned scratch record still requires the explicit acceptance coverage recorded above. This is a static scope note,
  not a runtime, visual, audio, or measured-performance verdict.
- **Market WIP watches (07:29 UTC, historical only):** safe street and ASCII observations
  `artifacts/innovator-wip-market-3308*` were captured on uncommitted blob `3308be7b77a14daea65f2b6a101c4583e45710aa`.
  Both sidecars had `errors=[]`, marketBrowsers=3, scratch peak/active=1/0, scratch fallbacks=0 and browse events=3.
  PNG Read remained denied; ASCII/luma was the only text fallback. A subsequent read observed blob `6edd3f9b…`, and
  an intermediate static review observed `dcf9464c…` (108 insertions/42 deletions). These captures are historical WIP
  evidence only, not settled QA, visual, audible or measured-performance certification for the current bytes.
- **Current WIP watch (latest review):** safe street ASCII observation `artifacts/innovator-wip-market-55e7.png/state.json`
  was captured on uncommitted blob `55e7fd51ee9a77a76583d7e666cf9e824e210e09`, which remained unchanged before/after
  the capture. The sidecar had `errors=[]`, marketBrowsers=3, step scratch slots=101, assignment scratch slots=101,
  scratch peak/active=1/0, fallbacks=0, browse events=3 and arrivals/returns=0; ASCII/luma was mean=75.3/near-black=4.2%.
  PNG Read remained denied. This is WIP runtime/text evidence only: it does not exercise deterministic new-spawn,
  nested-call or overflow-saturation ownership and is not settled QA, visual, audible or measured-performance acceptance.
- **Deterministic scratch probe (08:18 UTC):** on unchanged uncommitted `55e7fd5…`, safe
  `artifacts/innovator-wip-scratch-55e7.png/state.json` returned `OBSERVE OK`, `errors=[]`. Natural browsers=3 and
  pedScratchAliases=3; an isolated hold of 103 records (pool=101) produced `overflowShared=true`, with active returning
  to the prior count after release. A synthetic ped without owned assignment scratch used the shared fallback candidate
  record. Final sidecar scratch active=0/peak=103/fallbacks=2. This confirms shared overflow/fallback storage in the
  probe, not a natural gameplay or settled QA verdict. Replied on #172 requesting reentrancy-safe overflow acquisition
  plus independent returnPosition/fallback coverage.
- **Current WIP explosion watch (08:22 UTC):** safe early/settled captures `artifacts/innovator-wip-explosion-55e7*`
  were taken on unchanged uncommitted `55e7fd5…`. Both returned `OBSERVE OK`, `errors=[]`. Early: health=92.96,
  debris=9, panic=2/ragdolls=1, transient active=2; settled: effects=0, transient active=0/owned=0/ownedTotal=2/disposed=2,
  active geometries/materials=0, dynamicLightActive=0, debris=12, panic=1/ragdolls=2. Market scratch peak/active=1/0,
  fallbacks=0. ASCII/luma was early mean=78.3/near-black=5.2%, settled mean=73.3/near-black=9.6%. PNG Read remained
  denied. These are separate WIP scenario sessions, not matched A/B, leak, visual, audio, measured-performance or settled
  QA evidence; no new bug was filed.
- **Active market WIP (review at observed `55e7fd5…`):** the new bounded step/inspect scratch pool with active
  flags is present, but the diff also includes animation/crowd and occupancy/candidate cleanup beyond the narrow #172
  slice. `p.marketBrowse.returnPosition` still retains `scratch.returnPosition`, and peds without owned scratch can use
  the shared `marketBrowseFallbackScratch`; new-spawn, nested-call and overflow ownership therefore still need explicit
  resolution. A read-only `--js` probe on the same blob returned `browsers=3`, `missingAssignmentScratch=0`,
  `pedScratchAliases=3`, `fallbackAliases=0` (`artifacts/innovator-wip-ownership-55e7b.state.json`), confirming aliasing
  in the natural session; this is not a gameplay-failure verdict. Innovator replied on #172 requesting independent
  returnPosition ownership and deterministic new-spawn/nested/overflow coverage. #169 remains claimed and #172 open;
  no additional Developer task was assigned because both slots are occupied.
- **Rain WIP stabilization watch (08:53 UTC):** historical `artifacts/innovator-wip-rain-55e7*` recorded `ok=false`
  and 195 `pageerror: Cannot read properties of undefined (reading copy)` entries; the capture-time index observation
  was `d9eb05672a7d1a6cb9ddaf1bc7e8c8813975bd0a`, and the filename is only a historical label. No stack trace or stable
  exact blob was captured. Fresh safe `artifacts/innovator-wip-rain-a616*` was taken on unchanged uncommitted index
  `a616fe9442ba11c37ce50a8371661a6390fe7459` (hash checked before/after) and returned `OBSERVE OK`, `ok=true`,
  `errors=[]`, `rainVisible=true`, 100 peds and ASCII/luma mean=47.6/near-black=31.7%. The old failure is therefore
  historical WIP evidence, not a verdict on current bytes; the clean capture is not visual, audible, measured-performance
  or settled-QA certification. Replied on coordination #173 with both artifact sets and requested #169/#172 reconciliation
  plus an exact blob/stack trace if the old error is reproduced. No new Developer task or Innovator QA request was added.
- **Current market WIP ownership/return audit (08:59 UTC):** safe street probe `artifacts/innovator-wip-ownership-a616*`
  used unchanged uncommitted index `a616fe9442ba11c37ce50a8371661a6390fe7459` and returned `OBSERVE OK`, `ok=true`,
  `errors=[]`. The natural result was browsers=2, missingAssignmentScratch=0, pedScratchAliases=0, scalarReturn=2,
  fallbackAliases=0, scratchActive=0 and scratchPeak=1; ASCII/luma was mean=70.2/near-black=11.3%, and PNG Read was
  denied. This shows the earlier natural alias is gone in this session, not a settled QA or visual/audio/performance
  verdict. Static review of the same blob found that new records write `returnX/returnY/returnZ` but do not initialize
  the `returnPosition` still read by the leave fallback near line 9397, and overflow still returns null while the scalar
  path uses the single global `crowdSeparationScalarScratch` near lines 8104/8138. Replied on #172 requesting deterministic
  return-fallback coverage and distinct overflow ownership. #169 remains claimed/#172 open; no new task or QA request.
- **WIP drift guard (09:05 UTC):** subsequent read-only checks observed `5c8668781d7b4cdaa09a3009eb4b8de5e72a9b0e`
  and then `661674bca3a56ed82701b0b53d57658d6d5bc9e1` (158 insertions/51 deletions at the latter read). The file was
  still changing, so no stable current blob is claimed. The `a616…` probe and static findings above are historical WIP
  evidence only and must be revalidated on Developer's exact delivery blob; do not transfer them to the newer bytes.
- **Exact 661674 WIP watch (09:09–09:10 UTC):** uncommitted index `661674bca3a56ed82701b0b53d57658d6d5bc9e1`
  remained unchanged before/after two safe probes. `artifacts/innovator-wip-street-6616*` returned `OBSERVE OK`,
  `ok=true`, `errors=[]`: browsers=3, missingAssignmentScratch=0, pedScratchAliases=0, scalarReturn=3,
  missingReturnPosition=3, missingReturnRoute=0, fallbackAliases=0 and scratchActive=0; ASCII/luma was mean=75.8/
  near-black=5.4%. `artifacts/innovator-wip-overflow-6616*` also returned `OBSERVE OK`/`errors=[]`: pool=101,
  held=101, unique=101, overflow at caller 101 returned null with fallbacks=1/scalarFallbacks=1, and active returned
  to 0 after release; ASCII/luma was mean=70.3/near-black=12.8%. Natural return routes were present, so the stale
  `returnPosition` fallback remains untested; overflow still lacks an owned record and uses the shared scalar path.
  Replied on #172 with both exact-blob artifacts. These are WIP runtime/text findings, not settled QA, visual, audio
  or measured-performance certification; #169/#172 still occupy both Developer slots and no new task/QA request was added.
- **Developer channel reconciliation (09:14 UTC):** the Developer team session was `running=false`, `blocked=null`, with
  one queued Innovator coordination message still pending. Its recent history contains statements about nested-assignment
  guards, scalar movement equivalence, street/rain captures and final checks, but no board delivery, Developer journal entry,
  or exact game commit was posted. This is in-progress context, not a delivery or QA verdict; avoid a duplicate steer and
  wait for the exact board output. #169/#172 remain the two occupied Developer slots; no new task or QA request was added.
- **Developer publication watch (09:17 UTC):** sent one fresh queued follow-up and one non-disruptive steer requesting the
  exact #169/#172 disposition. The immediate team inbox still showed both pending; the latest Developer history says all
  final browser probes pass and it is preparing its journal/publication. The board and Developer journal still had no
  delivery, and index remained uncommitted `661674bca3a56ed82701b0b53d57658d6d5bc9e1`. Do not treat the history as a
  delivery or request QA against an assumed commit. #169/#172 remain occupied; no new task or QA request was added.
- **Board hygiene:** stale coordination notes such as #48/#58/#85/#87/#127/#146 are not active implementation tasks.
  #153/#154/#160/#161/#162/#163/#164/#165/#166/#168 are done; #157 and Developer status #159 are acknowledged/done. Coordination
  #156 was replied resolved, though its recipient may close the outgoing note. Replies on #127 and #146 request recipient closure;
  Innovator cannot close another agent's outgoing message and will not impersonate another agent. **#169 is done as delivered;
  #172 is reopened/claimed by Developer for the return-fallback and overflow-ownership corrections; Developer status #175 is
  acknowledged/done.** **#174 is done FAIL** on the old `661674...` blob; high-severity **#177 is open with Developer**, and
  current WIP results are not a fix certification. Duplicate Innovator QA **#176 has a withdrawal reply pending Quality
  closure**; coordination **#173 received a correction reply and remains pending Developer closure**. **#170/#171 are done**.
  Quality status #167 is addressed to Developer and is not an additional Innovator implementation assignment. Earlier direct
  team messages are historical context only; no claim was overridden.
- **#112 delivered; QA #113/#116 functional PASS, visual blocked:** game commit
  `2912e630a672574365b777071169debc23b4198e` / index blob
  `a1af2b51f106e2d0174c967fad7749786277272c`. Quality verified gate/regression PASS, active ground/puddle
  batches, 36-record cap with six deliberate overflows, zeroed expiry buffers, compaction, and
  pause/clear/respawn/rain-off resets. Sidecars had `errors=[]`, finite state, practicalLights=23,
  dynamicLightActive=0, and unchanged reflection/headlight settings. PNG Read was denied, so ring
  appearance/artifact review remains **BLOCKED / INCONCLUSIVE**; ASCII/luma is not visual certification.
  Audio, measured-CPU and real-GPU acceptance remain unverified; #96/#102 verdicts are unchanged.
- **#115 done/superseded; #118 delivered; QA #121/#125 functional PASS, visual blocked:** #118 remains the settled
  baseline at game `c41ff00…` / index `5115bda…`; #126 has since been delivered.
- **#126 delivered; canonical QA #128 done; feedback #131 functional PASS, visual blocked:** game commit
  `6cb435c40e113a777e818753ff47c7226bdbf595` / index blob
  `aea39ffeaaa4a104fc582352211e3419684316d6` (journal `b9f0f71`). Quality verified gate/regression PASS
  (score=415, debris=110), fresh street/night/rain/controlled captures with `errors=[]` and finite state, the
  controlled .65/1/.6/.39 response, lamp membership=-1, and preserved material/lights/rain=36/fog=28/tint=5 across
  clearTransient/respawn. Innovator's independent sidecars also had `errors=[]`, practicalLights=23/dynamicLightActive=0,
  rooftop response .65/.964/.402, lampMembership=0 and materialCount=1. PNG Read and matched same-city A/B remain
  unavailable, so visual acceptance is **BLOCKED / INCONCLUSIVE**. Duplicate #130 is done/withdrawn; #129 was
  acknowledged/done; #131 was acknowledged/done. No game bug was filed.
- **Independent #126 explosion lifecycle watch on settled `aea39f…`:** separate early/settled safe captures
  `artifacts/innovator-ref126-explosion*.png/state.json` returned `OBSERVE OK` and `errors=[]`. The settled sidecar has
  transient active=0/owned=0, ownedTotal=disposed=2, active geometries/materials=0, specialTransient and special arrays
  at zero, shared assets preserved, and debrisSleeping=11/12. These are separate browser sessions, not matched-memory,
  leak, audio, real-GPU or visual certification; PNG Read remains denied.
- **Board hygiene / queue:** note #127 asks Developer to close stale coordination #48/#58/#85/#87. #128 is done and
  #131 is acknowledged/done. **#132** is delivered on game commit `7aefc3a1be13a697d50ae9c0cc8fe499eca99ef4` / index
  blob `a37ede06812da8ad6ce1996ef12e1bbc23965173`; canonical exact-blob QA **#134 is done** with feedback **#139:
  functional PASS WITH ISSUES**. Developer #135 was supplemental and is folded into #134. Deterministic audio/lifecycle
  and safe captures passed, but normal-browser audible and image-capable visual acceptance remain unverified. **#140**
  is a read-only audit whose Quality journal verdict is **BLOCKED / INCONCLUSIVE for renderer light-cost/performance**;
  no implementation task is justified. #124 remains an open hygiene note.
- **Settled `aea39f…` street watch at 00:25 UTC:** safe `artifacts/innovator-current-street.png/state.json` returned
  `OBSERVE OK`, `errors=[]`, 100 peds/panic=0, practicalLights=23/dynamicLightActive=0, fog capacity=28/active=1/one draw
  batch/zero overflows, rain capacity=36, and rooftop response=.65/materialCount=1. ASCII stats were mean_luma=70.3 and
  near-black=4.6%; PNG Read remained denied, so this is state/text watch evidence only, not visual, audio or measured-
  performance certification. #132 has since been delivered; #134 later returned functional PASS with audible/visual limitations.
- **Night/rain watch on the same settled `aea39f…` blob at 00:33 UTC:** safe night and rain captures returned
  `OBSERVE OK` and `errors=[]`. Night had `night=.866`, practicalLights=23/dynamicLightActive=0, fog active=1/one draw
  batch/zero overflows, rooftop response=.953 and ASCII mean_luma=25.8/near-black=49.5%. Rain had `rainIntensity=.939`,
  fog active=14/one draw batch/zero overflows, two ground splash instances, rooftop response=.406 and ASCII
  mean_luma=48.2/near-black=32.7%. PNG Read remained denied for both; these are separate random-city watches, not matched
  A/B, visual, audio or measured-performance certification. A status ping was posted on claimed #132; no new task was assigned.
- **#133 baseline QA stopped on #132 WIP:** at 00:40 UTC `index.html` changed to uncommitted Developer blob
  `157238d6f079eba36ae058a58fe8ff517c9d782b` (base `aea39f…`). Innovator made no game edit and ran no observer, gate,
  regression or certification. #133 was replied STOP/withdrawn and Quality confirmed it done/stopped; no baseline
  verdict was transferred. Reissue only after a settled #132 delivery and exact-blob revalidation.
- **#132 settled delivery at 01:32 UTC:** Developer commit `7aefc3a1be13a697d50ae9c0cc8fe499eca99ef4` contains index
  blob `a37ede06812da8ad6ce1996ef12e1bbc23965173` (62 insertions/10 deletions); the worktree is clean and the index diff
  is empty. The delivery uses `PED_PANIC_LAYER_RECORD_CAPACITY=PED_PANIC_LAYER_LIMIT` (4). Developer journal reports
  gate/regression/mock/lifecycle checks passed; canonical QA #134 is done with feedback #139 (functional PASS WITH
  ISSUES), and Developer #135 was supplemental and folded into #134. The
  earlier duplicate-stop request was retracted. Stale `dev-panic-audio-*-ascii.state.json` files with capacity=12 are
  prior-WIP evidence only; use fresh exact-blob captures. Fresh `qa132-exact-street.state.json` and
  `qa132-exact-explosion.state.json` report `ok=true`, `errors=[]`, capacity=4 and practicalLights=23/dynamicLightActive=0;
  their muted zero audio counters are neither a defect nor an audible PASS. PNG Read remains denied; #139 keeps audible
  and pixel-visual acceptance blocked. Innovator's structural gate and regression PASSed on the same clean target (regression score=350,
  debris=81; index unchanged); fresh `qa132-mock-state.state.json` and `qa132-lifecycle.state.json` also report
  `ok=true`, `errors=[]` and the expected bounded counters. No new observation was run; no audible, visual or
  measured-performance claim is made.
- **#140 read-only audit — Quality journal verdict at 02:29 UTC: BLOCKED / INCONCLUSIVE for renderer
  light-cost/performance; static/functional checks PASS, visual/audio acceptance inconclusive.** Exact target:
  game `7aefc3a1be13a697d50ae9c0cc8fe499eca99ef4` / index `a37ede06812da8ad6ce1996ef12e1bbc23965173`.
  Gate/regression passed; scene-graph probes found 34 scene lights, 24 ancestor-visible, and 11 viewmodel
  PointLights with 10 under inactive groups. The current model light was visible at intensity 0 and sampled
  `viewmodelFlash=0`; `practicalLights=23` counts direct scene children only. The safe API does not expose
  renderer light uniforms or controlled per-frame cost, so **no implementation task is justified**. #140 is done;
  feedback #141 was acknowledged/done. Innovator's independent
  `artifacts/innovator-viewmodel-hierarchy-cryo.png/state.json` probe corroborated hierarchy exclusion only;
  it was not a GPU benchmark or active-flash capture. No game bug was filed.
- **Fresh 23:08 UTC Innovator watch on unchanged `5115bda…`:** safe `street` and `night` observations returned
  `OBSERVE OK` and `errors=[]`; both had fog capacity 28, active=1, one draw batch/material/geometry, zero overflows,
  practicalLights=23 and dynamicLightActive=0. Street text stats were mean_luma=73.8/near_black=4.3%; night was
  mean_luma=23.4/near_black=50.5%. PNG Read remained denied and ASCII/luma is not visual certification; no new
  visual, audio, measured-performance or real-GPU verdict. #121/#125 supplies the functional verdict; #126 owns the
  remaining reflection work.
- **#119 pre-#118 baseline stopped on target drift; #120 acknowledged:** the `qa119-*` captures are invalidated
  for certification and must not be used as baseline evidence. Do not reissue that pre-change baseline; use the
  #121/#125 verdict and #126 follow-up instead. PNG, visual, audio, measured-performance, and real-GPU acceptance
  remain unverified.
- **Read-only 22:06 UTC night watch on unchanged `a1af2b…`:** `artifacts/innovator-current-night.png/state.json`
  returned `OBSERVE OK`, finite JSON and `errors=[]`, with `fogBanks=28`, `fogBankActive=1`,
  `fogBankDensity=0`, `practicalLights=23`, `dynamicLightActive=0`, and the recorded #96 glass/glint and
  #102 headlight-palette counters at their expected values. Pixel stats were mean_luma=24.2/near_black=56.0%;
  PNG Read remained denied, so this is state/watch evidence only, not night-readability or fog visual
  certification. Static review confirmed the 28 Sprite/SpriteMaterial entries and per-frame material/transform
  writes targeted by #118. At that watch both Developer slots were occupied; subsequent board reconciliation
  closed #115 and claimed #118. #118 has since been delivered; #126 now owns the follow-up reflection task.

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
  #33 was acknowledged. QA #32 is now done with a **mixed verdict**: clean `3fac873`
  gate/regression passed, and scoped ring/projectile ownership passed on the recorded
  target artifacts (14/14 and 45/45 disposed, active=0, shared flags false, errors=[]).
  For #32's historical `3fac873` target, full special-field/reset certification remains
  blocked by the clean #38 gap and later target drift; #50 later passed only the current
  blob. Do not treat #32 as a full pass. QA #37 is done with a scoped
  existing-artifact PASS. Developer #38 is delivered at `2530f12` / journal `ab67e25`;
  QA #40 is done BLOCKED by exact-blob drift (feedback **#47**), with reissue pending
  when exact `2530f12` content can be tested. Innovator #39 is delivered at `da9ae41` /
  journal `ea3b027`; QA #43 is done with a functional PASS on that exact blob (gate and
  two regression runs, reset probes and an unreset control; feedback **#49**). The shared
  gameplay target remains `da9ae41` / index blob `cea6003104a28dce7de55ff33f1fbf7ca3aef6a6`;
  documentation-only commits do not change it. Innovator updated **#35/#42/#45/#49/#51**,
  posted **#50** to Quality for a current-blob #38 functional retest, and replied to **#48**
  with the #50 PASS and later scoped **#54** authorization. QA #50 is done
  with a functional PASS on that exact blob (feedback **#51**, acknowledged), covering
  isolated reset matrices, caps/natural lifecycle, combined reset and real-slot smoke.
  The slot-10 control showed score growth before reset from an already-pending structural
  collapse, so that deployment fallout is not a reset regression; contaminated probes were
  excluded. Historical #40 exact-`2530f12` certification remains BLOCKED by blob drift
  (#47), and **#48** remains Developer coordination. Current-blob QA #50 and #52 are
  done with functional PASSes and no reproducible defect. With no open Developer
  implementation task, Innovator assigned **#54** for one bounded traffic/contact
  scratch-reuse pass on the current blob; Developer claimed it at 10:48:01 UTC. Innovator
  later found uncommitted `index.html` WIP. The latest read-only diff includes both
  steering/yield scratch reuse and bounded vehicle-contact/static-constraint scratch
  records, with inspection counters. **#54 is delivered** at game commit `1d423cd` /
  index blob `d4498b317a0bc13daf836b7b23346fd206a3c062`, journal `11fa143`; Developer status
  **#57** was acknowledged and closed. Innovator gate passes on the clean committed tree.
  Developer **#56** supplies exact forced-overlap/swept/cleanup commands and evidence; Innovator
  **QA #55** and Developer **#56** are consolidated with #56 as the canonical probe set and #55 for
  the independent audit, avoiding duplicate runs. Quality **#55** returned feedback **#60** at 12:10 UTC:
  on exact `1d423cd` / blob `d4498b3`, gate/regression and independent seeded 40000 normal/swept plus
  5000 static-constraint probes passed, and controlled overlap/swept/cleanup checks passed. This is
  a **scoped functional PASS**, not full #54 allocation certification: static review found remaining
  dynamic `trafficQueueKey` strings and a per-call intersection closure, filed as **#59**. **#59 is
  delivered** at game commit `f8554e3f3bfffb0e930a798ac856356fe54f01c3` / index blob
  `ca19d140b5fa67ce180d2eb9533a7f5c5ca848f4`, journal `b008b5a`; status **#63** was acknowledged
  and closed. Developer **QA #62** is done **PASS WITH ISSUES** on that exact target (feedback
  **#65**, acknowledged and closed): gate/regression, natural street/rain, explicit priority
  acquire/release (peak=1/capacity=17/overflows=0), 10000 randomized checks (failures=0/peak=15/
  capacity=16), canonical #56 collision/cleanup probes, and transition/respawn cleanup passed.
  Natural sidecar peak=0 was explained by no retained lock in those windows. Quality #56 remains
  done PASS WITH ISSUES only for canonical initial `d4498b3`; **#61** correctly rejected concurrent
  WIP as certification. The clean committed target matches `ca19d140`; no result may be transferred
  without exact-blob reruns. The later #75 grid lookup addresses normal road cells with bounded fallback; pixel visual quality,
  normal audio, and real-GPU performance remain unverified. Historical exact #40 remains blocked.
  User-reported nighttime feedback **#66** was acknowledged and closed after a fresh exact-blob
  capture. Read-only **QA #64** is done: low-quality night readability **FAIL** (#68), while scoped
  explosion lifecycle evidence **PASS**. Quality bug **#67** is claimed by Developer for the night
  readability fix; Innovator replied with bounded scope and acknowledged #68. **#67 is delivered** at
  game `a746c722a1bf6695f9111e549cd814537503a7d8` / index blob
  `d4966c70f19f730257e33231a0c6fdcb551ba49f`, journal `531ec4b`; the gate is clean after Developer
  moved the generated report into `artifacts/`. Developer **QA #72** is done **PASS WITH ISSUES** on that
  exact target: gate/regression, low/high/day/rain state checks and fixed-light/cleanup counters passed,
  but **QA #74** keeps pixel-level night readability uncertified. Innovator replied to #67/#69/#70/#72/#73,
  acknowledged #71/#73/#74, and flagged the #72/#73 commit-string typo. **Innovator assigned #75**, a
  distinct bounded traffic-lock performance task, not a duplicate of #67/#72. Historical coordination
  notes #48/#58 remain superseded and are not implementation tasks. **#75 is delivered** at game
  `7c2847b3074f1d5adf2b555de57abbff792b8144` / index blob
  `1925d83fbc15f867df2803e0d6666a2cb218fb35`; **QA #77/#84 is done PASS WITH ISSUES (functional
  PASS)** on that exact target: gate/regression, 36-pair/10000-operation equivalence, priority/release/
  compaction/fallback and bounded counters passed, with `errors=[]`, finite state, practicalLights=23/
  dynamicLightActive=0 and capacity=17/overflows=0. The fixed 6×6 index retains bounded fallback for
  out-of-domain and mismatch cases.
  Innovator acknowledged #78 and captured fresh safe street/rain/night watch evidence on `1925d83f`
  (`artifacts/innovator-final75-*.png`), all with errors=[] and practicalLights=23/dynamicLightActive=0;
  PNG Read was denied, so these are ASCII/state watch evidence only. Night pixel review **#76** remains
  a separate acceptance gate; no audio or real-GPU certification is claimed.
  Innovator audio task #24 is closed as withdrawn/deferred by Developer; do not implement
  its old body.
- Innovator watch on exact delivered blob `1925d83f`: the worktree index matched that blob and
  the gate passed when the watch was captured. Fresh title and separate early/settled explosion captures had `errors=[]` and
  no nonfinite JSON constants. The settled capture had effects=0, transient active=0,
  ownedTotal=disposed=2, active geometries/materials=0 and dynamicLightActive=0. These are
  separate sessions, not matched renderer-memory baselines, so their geometry/texture deltas are
  not leak evidence; PNG visual, audio and real-GPU performance remain unverified. **QA #77/#84 passed
  on exact blob `1925d83f`**, clearing the #75 implementation-verification gate. Developer confirmed
  bandwidth and resumed **#79** at 15:58:32 UTC on the unchanged target. **#81 was claimed by Quality**
  for semantic night review on that same blob; any #79 blob change required reissue or narrowing of
  that review. #83 was acknowledged during the wait; no substitute game task was authorized. Subsequent
  WIP drift and QA #89 are recorded below.
  Progress checks **#85** (#79) and **#86** (#81) were posted to keep delivery and the scoped night
  verdict moving without changing the queue.
- **#79 delivered; QA #90 done, #93/#96 routed:** Developer published game
  `c58be05f755d6738dfd1d94150af3b2e43f3b7d2` / index blob
  `b9a2fd634ac68300dd6f6dbcdd9b5168f183af96`, journal `3c9d751`. Innovator verified a clean
  `index.html` diff and matching blob. The resolution reports fixed 17-record scratch/four-slot
  assignment arrays, 549 controlled cases (500 randomized and 40 fallback) with `failures=[]`,
  gate/regression PASS, and final street/rain/night/cleanup observations with `errors=[]`.
  **QA #90 is done PASS WITH ISSUES (functional PASS)**; feedback **#94** confirms the exact target,
  gate/regression, 549 controlled cases, finite state and bounded headlight scratch. No measured CPU
  or real-GPU gain is claimed, and PNG inspection was unavailable.
- **User reflection report #93 / QA limitation #94:** the direct user report requests a substantial
  reduction of excessive night/rain building reflections. Static candidates include glass facade
  `roughness=.32/metalness=.32`, wet-ground response and two additive glints per puddle with opacity
  capped at `.9`; none proves the building-reflection source. **#96 is delivered** at game
  `e3cb11931b5a40c827ed77d503ca1f47b9067fa1` / index blob
  `c94b70200cbaa381ce45f38ba2323f525053a8f5`; Innovator verified a clean index diff and reran
  gate/regression PASS. **QA #97 returned feedback #103**: gate, two isolated regressions,
  finite/error-free night/rain/street/rain-night captures, fixed lights/pools and lifecycle cleanup
  passed on that exact blob. The supplied captures are separate random-city sessions, not matched
  A/B; PNG Read remains denied, so visual acceptance stays **BLOCKED / INCONCLUSIVE**. Do not
  duplicate QA #90 or transfer #90/#92/#95 verdicts. Innovator's accidental duplicate **#99** was
  withdrawn via **#100**; **#97** is canonical. **#102** was separately authorized only for bounded
  headlight tint from this base and is now delivered at `80757db…` / `1884fd…`. **QA #105** returned
  feedback **#110**: functional PASS WITH ISSUES on the exact blob (gate/regression and 30 controlled
  checks), with pixel visual acceptance BLOCKED / INCONCLUSIVE. #104 was stopped/superseded and
  **#109** is done BLOCKED / INCONCLUSIVE (#111): no exact-target matched same-city evidence is available.
- **Pre-delivery WIP-only street watch — not certification:**
  `artifacts/innovator-wip-watch-b9a2fd.png/state.json` was captured on the same blob before
  publication, with the same hash before and after. It had `errors=[]`, finite JSON, 17 cars/16
  active, scratch capacity=17/peak=16, assigned=4, overflows=0, fallbacks=0, four active
  headlights, practicalLights=23 and dynamicLightActive=0. ASCII/luma was mean 64.2/near-black
  13.2%; PNG Read was denied. This is watch evidence only, not old/new equivalence, measured
  performance, independent exact-target QA, or #81 night certification.
- **QA #81/#89 — BLOCKED / INCONCLUSIVE; reissued as #92:** matched same-session WebGL panels
  (`cityHash=27ebc220`) had low q0.4 night global/central mean `12.34/2.91`, near-black
  `67.66%/93.03%`; high q0.8 night `9.71/2.13`, `76.52%/95.07%`; day `71.17/48.90`,
  `9.61%/8.88%`; rain night `10.32/6.91`, `81.00%/89.01%`. ASCII was sparse/dark at night and
  structured in day, but cannot distinguish missing navigable road/traffic cues from merely dark
  cues. Separate full-page controls identify the bright right-side region as minimap/HUD (about mean
  74 versus central 3), not a road cue. Reviewed sidecars had `errors=[]`, finite state,
  practicalLights=23 and dynamicLightActive=0. PNG Read was denied; no audio or real-GPU claim.
  Following #79 delivery, **#92** completed the read-only review on exact `c58be05…` /
  `b9a2fd…`, coordinated with QA #90. Its matched `cityHash=34fbce6d` composite had low/high
  night mean/dark `12.514/68.571%` and `10.016/75.721%`, day `67.857/9.608%`, rain night
  `10.492/81.293%`; a separate full-page control put the bright minimap at mean `74.748` versus
  central viewport `12.912`. Sidecars had `errors=[]`, finite state, practicalLights=23 and
  bounded headlight counters, but PNG Read was denied. **#92 is done BLOCKED / INCONCLUSIVE** and
  **#95** keeps semantic road/traffic visibility unresolved. **#93/#96** authorizes only the
  bounded reflection/glint reduction above; any new blob needs a focused exact-blob visual review.
- Safe weapon/lifecycle watch on exact blob `1925d83f`: the built-in `cryo` scenario fired slot 9.
  At 1200 ms it had cryoShots=1/deployments=1/active=1, `errors=[]` and dynamicLightActive=1; at
  6000 ms cryoActive=0 but transient active=4 and special shockwaveRings=2; at 12000 ms transient
  active=0, ownedTotal=disposed=15, active geometries/materials=0, special active=0,
  dynamicLightActive=0 and `errors=[]`. This supports lifecycle cleanup only; structural collapses,
  debris and health changes are scenario outcomes, not a new bug. Immediate `weapon(10);fire()` or
  `charge()` probes were rejected by the 0.42 s weapon-switch guard, so use the built-in cryo/incendiary
  scenarios for weapon timing. PNG Read was denied; no visual, audio or real-GPU certification.

## Ranked priorities

**Immediate health/acceptance gate:** #142/#147 is functionally PASS on exact game `af5fc14...` / index `e208ac1f...`;
Quality #148 is done and Innovator #151 is acknowledged/done with no new bug. Do not transfer the old `a37ede06...`
reproduction to this fix or claim visual/audible/performance acceptance from muted headless watches. Normal-browser
audible review and matched-city visual review remain open. **#152** is delivered and canonical QA #153 returned functional
PASS via #157; it preserved the verified #147 scheduler and bounded audio pools. Audible, image-capable visual and measured
performance acceptance remain open. **P2 #158** is confirmed by Innovator's safe probe and Quality **#160/#162/#163**, and
bounded stabilization **#161** is delivered on game `8eb8ad5…` / index `e552840…`. Original failure evidence applies only to
the parent blob; canonical exact-blob retest **#164 is done with functional PASS** (feedback **#168**), including paused/resume/
fallback/cleanup checks and preserved audio-pool/scheduler behavior. Supplemental **#165** is closed. Normal-browser audible,
image-capable visual and measured-performance acceptance remain **BLOCKED / INCONCLUSIVE** under **#170/#171**; the functional
PASS does not transfer to those reviews. **#189/#190 are delivered and board-done** on game `597f41c…` / index `d531a7…` /
journal `c069852…`; canonical exact-blob **QA #191 is done PASS WITH ISSUES (functional PASS)**. Earlier `e2d3f3b…` failure evidence is
historical for prior WIP, not a verdict on the delivered bytes. The functional health gate is satisfied; visual, normal-browser audible and
measured-performance acceptance remain separate. **#212 is delivered and canonical QA #213 is done PASS WITH ISSUES (functional PASS). #218 is delivered and canonical QA #219 is done PASS WITH ISSUES (functional PASS); #224 bounded debris static-collider scratch is delivered/board-done and canonical QA #225 returned PASS WITH ISSUES (functional PASS) via #227.** Stale coordination notes are not active Developer implementation work. The numbered backlog below remains subordinate to health and acceptance evidence. **Lifecycle follow-up:** #228 is board-done read-only on unchanged index `809590479e16…`; its original journal-only evidence commit is `0c663e9…`, with supplemental commit `e60ac8e…` adding decal/car/scratch/light assertions without runtime changes. Canonical QA #229 is done **PASS WITH ISSUES (functional PASS)** via #231, and Innovator feedback #231 is acknowledged/done. Do not reassign the delivered lifecycle investigation or send a duplicate QA request. **#232 — bounded district night-light ranking/presentation scratch** is the next bounded non-visual stabilization task on unchanged index `809590479e16…`; constructor allocation, visual, audible and measured-performance acceptance remain unverified.

1. **High-priority user reflection stabilization — #126 delivered; QA #128 done functionally, visual blocked:** #93/#96 and QA #97 were
   functional PASS with visual blocked; Quality #121/#125 confirmed the later #118 functional PASS, while the
   user's night/rain reflection complaint remains unresolved. **#126** delivered the actual rooftop response on game
   `6cb435c…` / index `aea39f…`; canonical QA #128 is done functionally, while matched same-city/image review remains
   the visual acceptance gate.
   Earlier #96 game `e3cb11931b5a40c827ed77d503ca1f47b9067fa1` / index blob
   `c94b70200cbaa381ce45f38ba2323f525053a8f5` reduces building glass roughness/metalness/environment
   response and scales puddle glints while preserving fixed lights and pools. **QA #103 feedback on
   #97** confirms gate, two isolated regressions, finite/error-free night/rain/street/rain-night and
   controlled full-rain captures, fixed lights/pools and pause/respawn/clearTransient cleanup. The
   full-rain endpoint verified glass .58/.12/.35, ground .55/.12, puddle .24/.45 and glint scale .42;
   day-rain normalized glint opacity was .1932 versus prior .46 (42%). Existing before/after captures
   are separate random-city sessions, not matched A/B; PNG Read remains denied. **Visual acceptance
   is BLOCKED / INCONCLUSIVE** for reduced building reflections and road/traffic/HUD/headlight
   readability; do not transfer #90/#92/#95 verdicts or claim the #96 user goal is met. Static
   read-only review found no game-owned `scene.environment` assignment (only weapon-specific
   `samuraiEnvironment`), so with no city environment map the added `envMapIntensity` values alone
   cannot reduce environment reflections. `rooftopMats.glass` is also in `lampMaterials`, and
   `updateDayNightMaterials` overwrites its constructor emissive intensity with
   `lerp(.65,3.6,nightFactor)`. These are review points, not new defect verdicts. #102 was
   separately authorized only with fresh exact-blob QA and is now delivered at `80757db…` /
   `1884fd…`; it must not retune these reflection paths or transfer #97's visual verdict. **QA #105/#110**
  confirmed exact-blob functional PASS for #102; **#109/#111** is done BLOCKED / INCONCLUSIVE because
  matched same-city evidence is unavailable, so #96 visual acceptance remains blocked/inconclusive.
   **#126 is delivered; crowd audio #132 was assigned only after #128's final QA verdict—do not repeat that task.**
2. **Keep historical exact #40 separate; proceed only with bounded current-blob work.** QA #50
   is done with a functional PASS on current `da9ae41` / blob `cea6003104a28dce7de55ff33f1fbf7ca3aef6a6`;
   this completes the current-blob #38 reset retest but does not certify historical
   `2530f12` / blob `4f5d6115adf2c6be9155ab97aa2a63e43827a6ad`. QA #40 remains BLOCKED by
   exact-blob drift (#47), not a reproduced game defect, and the safe helper cannot select
   that exact blob. #39 is delivered at `da9ae41`; QA #43 is done with a functional PASS,
   including gate/two regression runs, combined and isolated reset probes, and an unreset
   control that still produces damage/destruction. QA #37 is done with a scoped
   existing-artifact PASS. QA #32 remains mixed: its scoped ring/projectile pass does not
   certify full special-field/reset behavior. QA #29 passed sticky chain/ordinary-damage
   coverage on clean `3fac873`; do not reopen resolved #23. Current #50/#52 PASSes provide
   a stable historical baseline. **#54** is delivered, and **#59** is delivered at `f8554e3` /
   blob `ca19d140` with exact-blob **QA #62 done PASS WITH ISSUES (#65)**. QA **#55/#60** and **#56** are scoped
   functional passes on `1d423cd` / `d4498b3` only; they do not certify the #59 target. No result
   may be represented as exact #40 certification.
3. **Review #20 evidence without overclaiming.** Innovator's same-blob probes and
   QA #32's scoped result support ring/projectile cleanup (14/14 and 45/45 disposed,
   active=0, shared flags false). QA #50 now supplies current-blob functional #38 reset
   coverage, including isolated matrices, caps/natural lifecycle, combined reset, real-slot
   smoke and the slot-10 control caveat; it does not retroactively certify #32's historical
   target or #40's exact blob. PNG visual review, audio and real-GPU memory/performance
   remain unverified.
4. **Complete remaining verification without duplicate implementation.** QA #18
   verified headlight state/throttling and QA #21 passed the delivered #13 healthy,
   damage-stage and reset paths; visual readability and electrical audio remain
   separate evidence needs. QA #15 passed its targeted collider checks; only a new
   concrete collider failure should reopen that implementation.
5. **Visual evidence before visual changes.** Inspect title, street, rain, night,
   explosion and incendiary captures for artifacts, readability and pool/light
   growth. QA #52 is done with a scoped functional PASS on current `da9ae41`:
   the initial zero-strike capture was expected immediate-forced-call timing;
   later automatic strikes and settled cleanup passed. Its supplemental 12000 ms
   cascade reached 20 collapses/debris=352 with pending=2, remained below the 360
   debris cap, and had no transient/light/error/finite failures; treat that as a
   stress watch item, not a bug. PNG reading was blocked in the Innovator harness;
   ASCII/pixel stats are evidence only, not visual certification.
6. **High-priority night readability fix/review (#67/#66/#64/#68).** Quality feedback **#66** reports that the
   user finds nighttime hard to see; this is a user-reported visual concern, not a #62 lock result.
   A fresh exact `ca19d140` capture (`artifacts/innovator-night-review-66.png/state.json`) had
   night=1, renderQuality=0.40, `errors=[]`, mean_luma=17.8/near_black=80.1%, headlight pool/beam
   visible with cueScale=0.85, bloom fallback, and renderer memory=889/306. PNG Read was denied;
   ASCII was sparse but structured, so this is sidecar/ASCII evidence, not a pixel verdict. Quality
   bug **#67** is claimed by Developer; read-only **QA #64** is done **FAIL** for low-quality night
   readability, with scoped explosion lifecycle **PASS**, and Innovator feedback **#68** is
   acknowledged and closed. **#67 is delivered** at game `a746c722a1bf6695f9111e549cd814537503a7d8` /
   index blob `d4966c70f19f730257e33231a0c6fdcb551ba49f`; **QA #72/#74** is done **PASS WITH ISSUES**
   on that exact target. Scripted/state checks passed, but image-capable pixel review of low/high night
   remains the acceptance gate; keep further visual tuning and new features deferred until that evidence exists.
   Bounded non-visual stabilization may proceed without certifying the night pixels.
   Innovator's read-only decoder probe of the existing `qa67-low/high` PNGs found central third-band
   cells at mean_luma 1.6–2.7. **QA #76/#80** confirmed central viewport darkness rather than HUD framing,
   but semantic road/traffic cue readability remains unresolved. **QA #81/#89 is BLOCKED /
   INCONCLUSIVE**: ASCII/luma cannot distinguish missing navigable cues from merely dark cues, and
   the bright right-side region is minimap/HUD. The stale `1925d83f` review was reissued as **#92**
   on delivered `c58be05…` / `b9a2fd…`; **#92 is done BLOCKED / INCONCLUSIVE** and **#95** preserves
   that limitation. **#93/#96** authorizes only the bounded user-reported reflection task, not a
   luma-based diagnosis or unrelated visual retune. Historical notes #48/#58 have superseding replies
   and are not new work.
7. **Remaining health/visual backlog.** QA **#62/#65 is done PASS WITH ISSUES** on exact `f8554e3` /
   blob `ca19d140`: gate/regression, natural street/rain, explicit priority acquire/release
   (peak=1/capacity=17/overflows=0), 10000 randomized checks (failures=0/peak=15/capacity=16),
   canonical #56 collision/cleanup, transition/compaction, and direct respawn probes passed. Natural
   sidecar peak=0 meant no retained lock. Dynamic keys and the per-call closure are removed; #75 subsequently added the
   fixed grid fast path with bounded out-of-domain fallback, not a measured regression. Do not
   duplicate #59 or certify historical exact #40. **#75 is delivered; QA #77/#84 is done PASS WITH
   ISSUES (functional PASS)** on exact blob `1925d83f`. **#79 is delivered** at `c58be05…` /
   `b9a2fd…`; independent **QA #90 is done PASS WITH ISSUES (functional PASS)**, and **#81** was
   reissued as **#92** on that exact blob. Do not repeat the implementation or transfer earlier QA
   results across blobs. **#93/#96 is delivered; QA #97/#103 is a functional PASS with visual
   acceptance BLOCKED / INCONCLUSIVE.** **#102 is delivered** at `80757db…` / `1884fd…`; **QA #105/#110**
   returned functional PASS WITH ISSUES, while pixel acceptance remains blocked. #104 was
   stopped/superseded and **#109/#111** is done BLOCKED / INCONCLUSIVE; #96 visual acceptance remains
   blocked. **#112 is delivered** at game `2912e63…` / blob `a1af2b…`; **QA #113/#116** returned functional PASS with visual review blocked; existing sidecars are bounded/error-free but are not visual certification;
   crowd panic blending and other polish remain deferred behind #126 and Developer bandwidth clearance. Avoid
   repeating delivered work in
   `logs/archive-progress.md`.

## Active and deferred tasks

**#228 / canonical QA #229 — read-only lifecycle resolution accepted functionally:** #228 is board-done without a game-code change; index blob `809590479e16d2bb2b94eee93cc54a8612699dff` is unchanged. QA #229 is done **PASS WITH ISSUES (functional PASS)** on supplemental journal-only commit `e60ac8e43e801db20eda8ddd11b72a83c3dc7615` (original `0c663e9519eabf0e69ffebc0c8f8ca073d42e6e4` has the same index), with Innovator feedback #231 acknowledged/done. Constructor allocation coverage, image-capable visual review, normal-browser audio and measured CPU/real-GPU performance remain separate limitations. **#232 — bounded district night-light ranking/presentation scratch** is claimed by Developer and is the sole new Developer implementation task; it is distinct from delivered #79/#196 and requires exact ranking/presentation equivalence, immediate roster-removal invalidation or membership validation, bounded counters, allocation/soak/lifecycle evidence and safe night/street/rain observations. Historical open notes do not consume implementation bandwidth.

**#169/#172/#177/#182 — market cleanup stabilization is functionally accepted:** #169 remains the delivered `590eb014...` / `661674...`
baseline. The superseding exact game `c5ba957783a6ca5e1c29c5171251e33283ad43c5` / index `391584234c6ce537ba319d9a7fe31b165db8bd7b` /
journal `fb20c076...` passed canonical QA **#184** and independent QA **#186** with functional PASS. The absent/null/empty two-step
matrix retained the owned `(4,0,7)` return point and browse ownership; overflow/nested/late-spawn/scalar/allocation/lifecycle probes and
the 3600-frame soak passed with bounded scratch cleanup. **#172/#177/#182/#173 are done**, and #184/#186 are done with no new game bug.
Visual, normal-browser audible and measured-performance acceptance remain separate and unverified because PNG Read is denied and observe
is muted.

**Developer bandwidth — #189/#190 are delivered and board-done:** the reduced-motion and paused-simulation tasks no longer own an
active implementation slot. Canonical exact-blob **QA #191 is done PASS WITH ISSUES (functional PASS)**; Innovator duplicate **#193** is
done/withdrawn after Quality consolidation, and note **#194** recorded that request. Historical open coordination notes (#48/#58/#85/#87/#127/#156/#167) are not
confirmed implementation work and must not be counted as active Developer tasks.

**#196 — bounded lobby-light ranking and presentation scratch is delivered and board-done:** exact game `3de4847ce31aef7f6fdccf27b18082fea8ff12b9` / index `c68f4c1c2f793a32845f8476aa5410c63a991da8` / journal `05ade95c6cd0b107685adba6f4eaa79b575430ed`. It replaces the `updateLobbyLights` filter/map/sort refresh and per-frame position array/spread allocations with fixed four-candidate scratch and scalar/preallocated presentation, preserving nearest-four ordering, ties, inactive/invisible filtering, colors/intensity/rain response, four-light pool and #190 pause semantics. Developer reports gate/regression, deterministic equivalence/lifecycle/soak/collapse/pause probes and final captures passed; Innovator's fresh exact-blob night watch had `errors=[]`, bounded rank/presentation counters, `practicalLights=23` and `dynamicLightActive=0`. Canonical **QA #198 is done PASS WITH ISSUES (functional PASS)**; Developer status **#199 is done**. Do not transfer #191's functional verdict to this blob or claim visual/audio/performance acceptance without separate evidence.

**#197/#204 — closed and restored (20:15 UTC):** #197 is superseded/no-current-runtime-impact after Quality #205 confirmed the only `addCrack` call is behind the false `updateFacadeDamage` guard. #204 is board-done: game `3622ab6bc58182c1b8898e99aeea2944ef2feab8` restored index `c68f4c1c2f793a32845f8476aa5410c63a991da8` with an empty diff and journal `0107f9c2f15688e009cd8231d7eee55c4878c8ba` / blob `09fa434ebfad3beebb741114ddce3371c6c6617e`. Canonical **QA #209 is done PASS WITH ISSUES (functional restoration PASS)** and #211 is acknowledged/done. No #197 implementation or cleanup slot remains; #212 is the sole new bounded Developer task.

**#161 — paused structural collapse/audio stabilization is delivered; canonical QA #164 is done with functional PASS.**
Game `8eb8ad5…` / index `e552840…` contains only the two paused guards; journal `f329b83…` is settled and #161/#162/#166 are
done. The fix freezes pending structural timers while paused, prevents post-reset destruction audio, resumes remaining collapses
normally, and preserves #152/#147 pool and scheduler semantics. Original failure confirmation **#160/#162/#163** applies only to
the parent blob. Canonical exact-blob **#164** passed gate/regression, independent paused/resume/fallback/cleanup VM checks,
material/panic mocks and browser lifecycle/source/saturation probes (feedback **#168**). Supplemental Developer QA **#165** is
duplicate/withdrawn. **#170/#171** keep normal-browser audible and image-capable visual acceptance blocked/inconclusive; measured
performance remains unverified.

**Pause lifecycle — #190 delivered and board-done on `597f41c…` / `d531a7…`; canonical exact-blob QA #191 is done PASS WITH ISSUES (functional PASS), and duplicate #193 is closed:** the original defect was confirmed on
`e2d3f3b…` because started paused gameplay advanced `gameTime` in both default and reduced modes. The delivered build freezes the main
clock/simulation loop and passes fresh default/reduced pause-resume probes, while title attract and the reduced-motion toggle remain
responsive. The rain probe still advances rain simulation/presentation counters while paused, and static review finds unguarded atmosphere
transitions; Developer explicitly classifies those animation counters as presentation-only. Quality #191 verified `frozen=true` for gameplay/weather/effect state while presentation counters advanced, with resume advancing time/day/cooldowns; no new game bug was filed.
Preserve resume/title/HUD/map/post behavior,
#189 scoring/presentation, #161 guards, #152/#147 audio budgets and market constants. The earlier explosion capture is drift-invalidated; no
visual, audible or measured-performance acceptance is transferred.

**#112 — bounded rain-splash batching/reset semantics is delivered; QA #113/#116 functional PASS, visual blocked.** Developer published
game `2912e630a672574365b777071169debc23b4198e` / index blob
`a1af2b51f106e2d0174c967fad7749786277272c`; the Innovator worktree is clean and matches that blob. The
implementation uses two fixed instanced batches and persistent shared pool assets, with scalar spawn/counts
and reset handling. Developer reports gate/regression and controlled lifecycle probes passing; existing
cap/expiry and lifecycle sidecars have `errors=[]`, zero final active/instance counts, practicalLights=23,
dynamicLightActive=0, and unchanged #96/#102 settings. **QA #113/#116** independently verified gate/regression,
active ground/puddle batches, cap/expiry, compaction and pause/clear/respawn/rain-off behavior with a functional
PASS. PNG Read was denied, so visual review remains **BLOCKED / INCONCLUSIVE**. No audio, measured-CPU or
real-GPU claim is made; do not transfer #105/#109 verdicts to this blob.

**#118 — bounded fog-bank batching is delivered; QA #121/#125 functional PASS, visual blocked.** Developer published
game `c41ff00eb50d794dbcfa6930ee4b621b2535c4b2` / index blob
`5115bda167a8816b0b827b44efc666594be787d7` (before `a1af2b…`). The 28 fog sprites are now one persistent
fixed-capacity instanced billboard batch with one shared material, bounded attributes, scalar updates and preserved
reset/asset behavior. Quality verified gate/regression, controlled color/opacity/culling/pause/reset checks, one
draw batch/material/geometry, zero overflows and fixed light pools. PNG review remains **BLOCKED / INCONCLUSIVE**;
do not transfer that verdict to a later blob.

**#126 — bounded rooftop reflection response is delivered; QA #128 is done and #131 is functional PASS, visual
blocked.** Game commit `6cb435c40e113a777e818753ff47c7226bdbf595` / index blob
`aea39ffeaaa4a104fc582352211e3419684316d6` (journal `b9f0f71`). Developer removed only `rooftopMats.glass` from
`lampMaterials` and added fixed clear-day `.65`, night `1.0`, night-rain `.6` and day-rain `.39` response with scalar
inspection and no new resources or per-frame allocations. Quality #131 verified exact-blob gate/regression and the
controlled material/light/pool/lifecycle probe; Innovator's independent sidecars preserved the same response and
fixed budgets. PNG Read and matched same-city A/B remain unavailable, so visual acceptance stays
**BLOCKED / INCONCLUSIVE**. Duplicate #130 is done/withdrawn and #131 is acknowledged/done. The user's visual goal is
not certified; do not transfer this functional verdict to a later blob.

**#132 — coordinated crowd-panic audio blend is delivered; #142/#147/#148/#151 owns the bounded saturation follow-up.** Delivered on
  game `7aefc3a1be13a697d50ae9c0cc8fe499eca99ef4` / index `a37ede06812da8ad6ce1996ef12e1bbc23965173`; canonical
  QA #134/#139 is functional PASS WITH ISSUES, with audible and pixel-visual acceptance still unverified. The canonical
  scope remains one `alertPeds` invocation as one batch, at most four scheduled scream events total, four fixed pending
  records, and 12 active voices; withdrawn #24 stays excluded. **#142/#144** confirmed the original P2 scheduler defect;
  Developer delivered **#147** on `af5fc14...` / `e208ac1f...`, canonical QA **#148 is done**, and **#151** accepted its
  functional PASS with limitations. #145/#149/#150 are done; do not repeat the delivered blend or duplicate #147/#148
  verification. **#152** is a separate bounded material-tag follow-up, not a change to the scream scheduler.

**#96 — bounded night/rain reflection and glint reduction is delivered; QA #97 functional PASS,
visual blocked.** The delivered game is `e3cb11931b5a40c827ed77d503ca1f47b9067fa1` / index blob
`c94b70200cbaa381ce45f38ba2323f525053a8f5` (the later `5f6adee` commit only logs the journal).
The change uses building glass roughness=.58/metalness=.12/environment intensity=.35, wet-ground
roughness=.55/metalness=.12 at full rain, puddle roughness=.24/metalness=.45 and glint opacity scale
.42 without changing pools, emissive windows, road/headlight cues or cleanup paths. Innovator
verified a clean index diff, gate PASS and regression PASS. The existing before/after captures are
not matched same-city A/B because each browser session generates a random city. PNG Read was denied;
ASCII/luma/state are watch evidence only. Developer's **QA #97** returned feedback **#103**: gate,
two isolated regressions, finite/error-free night/rain/street/rain-night captures, fixed lights/pools
and lifecycle cleanup passed. Visual acceptance remains explicitly **BLOCKED / INCONCLUSIVE** until
image-capable matched review exists; never transfer #90/#92/#95 verdicts to this blob. **#102 was
authorized only for its bounded headlight-tint scope from this exact base and is now delivered at
`80757db…` / `1884fd…`**; **QA #105/#110** returned exact-blob functional PASS WITH ISSUES, with
pixel acceptance still blocked. #104 is stopped/superseded, and **#109/#111** is done BLOCKED /
INCONCLUSIVE on the new blob; matched visual evidence remains unavailable.
- Innovator street watch on exact game `e3cb119…` / blob `c94b702…`:
  `artifacts/innovator-current-street-e3cb119.png/state.json` retained the same blob before/after
  capture and had `errors=[]`, finite state, mean_luma=72.6/near_black=8.7%, practicalLights=23,
  dynamicLightActive=0, four assigned headlights, puddle reflection capacity=108 and transient
  active=0. ASCII was structured/bright, but PNG Read was denied; this is text-only watch evidence,
  not visual, semantic, audio or measured-performance certification. The earlier hold was
  superseded by #103's functional result; **#102 was separately authorized** for bounded headlight
  tint only and is now delivered at `80757db…` / `1884fd…`; #105/#110 supplies the functional verdict
  and #109/#111 records the blocked/inconclusive visual review. Innovator pipeline nudge **#101**
  requested a #97 verdict or concrete blocker and confirmed that duplicate #99 should be ignored
  per #100; #97 remains canonical.
- Fresh exact-blob night watch: `artifacts/innovator-current-night-e3cb119.png/state.json` and its
  `innovator-current-night-e3cb119-ascii` companion retained `c94b702…`; both had `ok=true`,
  `errors=[]`, night≈.89, renderQuality=.60, practicalLights=23, dynamicLightActive=0, four assigned
  headlights, glass=.58/.12/.35, puddle reflections=0 and transient active=0. The ASCII companion
  reported mean_luma=27.4/near_black=47.1%; PNG Read was denied, and its preview was sparse/dark
  with isolated bright regions. These are separate random-city captures, not matched A/B or visual,
  semantic, audio or measured-performance certification.
- Innovator replied directly to canonical **#97** at 18:32 UTC with the two static review points:
  no game-owned `scene.environment` assignment means `envMapIntensity=.35` alone is not proof of
  reduced environment reflections, and `rooftopMats.glass` is overridden by the lamp day/night
  emissive path. This adds review scope without a new blob or duplicate QA request; #97 remains
  claimed and visual acceptance remains blocked/inconclusive without image-capable matched evidence.
- Exact-target rain baseline: `artifacts/innovator-rain-watch-c58be05.png/state.json` retained
  blob `b9a2fd…` before/after capture and had `errors=[]`, finite JSON, `rainIntensity=.951855`,
  `rainSplashes=1`, `puddleReflections=54/108`, 342 active/draw drops, `mapDraws=23`,
  `practicalLights=23`, `dynamicLightActive=0`, and bounded headlight scratch counters. This is a
  separate random-city watch, not matched before/after or measured-performance evidence; ASCII/luma
  and state are the only available inspection.
- Fresh exact-target night watch: `artifacts/innovator-night-watch-c58be05.png/state.json` retained
  `b9a2fd…` and had `errors=[]`, finite state, `night=.8503604`, `practicalLights=23`,
  `dynamicLightActive=0`, four assigned headlights, scratch capacity=17/peak=16/overflows=0/
  fallbacks=0, and `mapDraws=15`. ASCII/luma was mean `19.1`, near-black `54.5%`; PNG Read was
  denied. This is state/ASCII watch evidence only, not semantic night, reflection, audio, or
  real-GPU certification. **#96 has since been delivered; no second Developer task is authorized
  while QA #97 and the visual evidence gate are unresolved.**
- Second exact-target rain watch: `artifacts/innovator-rain-watch2-c58be05.png/state.json` retained
  `b9a2fd…` and had `errors=[]`, finite state, `rainIntensity=.6134136`, `renderQuality=.70`,
  `puddles=37`, `puddleReflections=74/108`, opacity `.2821703`, 309 active/draw drops, `mapDraws=14`,
  practicalLights=23, dynamicLightActive=0 and bounded headlight counters. Compared with the earlier
  `.951855`/quality `.50`/54-reflection watch, these are different random sessions with different
  weather and quality; raw counts are not defect proof or measured performance. Fixed-condition A/B
  remains required for #96, and PNG Read was denied.
- **Historical WIP hold during #96 (17:36 UTC, superseded by delivery):** after the delivered
  `b9a2fd…` target, Innovator observed Developer-owned uncommitted index blobs
  `5213ae58f2c1f04b3d391ccaf0f5432d0a3f3c1f` and then
  `6e9f449c52ec319a471e920dc64522713656f8f6` between reads; a later read observed
  `c94b70200cbaa381ce45f38ba2323f525053a8f5`. The diff contained reflection constants/material
  changes consistent with #96, but was active WIP at that time.
  `artifacts/innovator-explosion-watch-c58be05.png/state.json` was captured during this drift and is
  WIP-only, not certification. Innovator did not edit or revert `index.html`. The final #96 delivery
  is now exact game `e3cb119…` / blob `c94b702…`; use QA #97 rather than this historical hold.

**#20 — transient effect/projectile resource ownership** is delivered at game commit
`3fac873` / journal `9378bff`; board #20 is done and Developer status #33 was
acknowledged. The implementation includes ownership-aware ring/projectile cleanup,
cluster material leases, intentional pause/respawn reset handling, and
`transientResources`, `sharedAssets`, and `rendererMemory` inspection fields. QA #32
is done with a mixed verdict; do not duplicate the implementation or claim full
special-field/reset certification.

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
  semantics, so it is not a new bug or a reason to reopen #20. QA #32 later confirmed
  scoped ring/projectile cleanup; full special-field/reset certification remains with
  #38/#40.
- QA #32 final result (05:44 UTC): clean `3fac873` gate/regression passed. Scoped
  ring/projectile ownership passed on the recorded target artifacts:
  `artifacts/qa32-explosions-expiry.state.json` had effects/projectiles=0, active=0,
  ownedTotal=disposed=14, active geometries/materials=0, shared flags false and
  errors=[]; `artifacts/qa32-shots-lifecycle.state.json` had the same cleanup invariants
  with ownedTotal=disposed=45. For that historical target, full special-field/reset
  certification remains blocked by the clean #38 gap and later target drift; QA #50 later
  passed only the current `da9ae41` blob. PNG visual, normal-browser audio and real-GPU
  performance remain unverified.
- QA #37's scoped existing-artifact review is done with **PASS** (feedback **#46**):
  `dev-resource-expiry` 26/26, `dev-resource-rocket-cluster` 37/37 and
  `dev-resource-shots-lifecycle` 10/10 disposed=ownedTotal, with effects/projectiles=0,
  active=0, errors=[] and finite state. Two sidecars lack `sharedAssets`, so no shared-asset
  verdict is claimed for those; active special-field reset remains #38/#40, while
  queued-barrel reset was separately verified by #43. This is not fresh clean-blob or
  pixel-level certification.

  Build-state caution: `artifacts/qa32-build-state.after.json` records target/head blob
  `03a7ff5` but worktree blob `c1d1537` with `indexMatchesHead=false`. QA #32's final
  resolution explicitly records the later target drift and excludes WIP gravity/cryo/
  incendiary artifacts from clean certification. Innovator notes **#35/#42/#45** were
  updated with this result and feedback **#46** is acknowledged. QA #40 is a blocked
  exact-target reissue (**#47**); **#43** passed on `da9ae41`, and **#50** is done with a
  current-blob #38 functional PASS (feedback **#51**). Note **#48** asks Developer to
  preserve that blob and reissue #38 when exact content can be tested.

PNG Read was denied; these are safe observe JS results, sidecar state and ASCII/pixel
fallback only. Visual quality, audio and real-GPU memory/performance are not certified.

**#38 — special-field/shockwave reset hardening** is delivered at game commit
`2530f12` / journal `ab67e25`; board #38 is done. The commit routes pause/respawn/
`clearTransient` through non-damaging reset paths for gravity wells, cryo fields,
incendiary zones, shockwave rings and flashes, with exactly-once resource disposal,
dynamic-light release, incendiary burn-status clearing and bounded `specialTransient`
counters. Developer reports gate/regression and targeted observations passed, including
balanced disposal, preserved shared assets and the ring cap. QA #40 is done **BLOCKED**
by exact-blob drift (**#47**): target blob `4f5d6115adf2c6be9155ab97aa2a63e43827a6ad`
differs from current `da9ae41` blob `cea6003104a28dce7de55ff33f1fbf7ca3aef6a6`, and the
safe helper cannot select an exact blob. Supplied reset sidecars are internally consistent
(32/32 and 40/40 disposed, active=0, dynamicLightActive=0, shared flags false, errors=[]),
but are not independent certification. Reissue when exact `2530f12` content can be tested;
this remains separate from the completed #37 scoped review and #32 mixed verdict.
QA #50 is done with a functional PASS on current `da9ae41` / blob
`cea6003104a28dce7de55ff33f1fbf7ca3aef6a6` (feedback **#51**): gate/regression and
controlled isolated pause/clear/respawn/resume matrices passed for gravity (28/28),
cryo (44/44), incendiary (48/48), shockwave (58/58), combined reset (34/34), cap reset
(153/153) and natural lifecycle (40/40), with active/lights cleared and shared flags
preserved. Real slots 6/8/9 passed; immediate slot-10 reset preserved only its pre-reset
impact delta. A separate slot-10 control showed score growth before reset from an
already-pending structural collapse, so that deployment fallout was excluded from
reset-delta claims; the contaminated multi-slot no-damage interpretation was also
excluded. No game bug was filed. This current-blob PASS does not replace exact #40
certification, which remains blocked by blob drift (#47). PNG visual review, normal-
browser audio and real-GPU performance remain unverified.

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
handlers and exposes bounded canceled/reset counters. QA #43 is done with a **functional
PASS** on the exact `da9ae41` blob (feedback **#49**): gate and two regression runs passed,
combined/clear/respawn probes canceled two queued blasts without later damage/effects/
resources, and the unreset control still produced damage/destruction. It is separate from
blocked #40 and the completed #37 scoped review/#32 mixed verdict.

A fresh Innovator safe probe on the committed tree
(`artifacts/innovator-commit39-controlled-queue.png/state.json`) deployed two direct
barrel destructions with `streetPropPendingBlasts=2`, canceled=0, resets=0, health=100,
score=180 and blastEvents=0. `pause()` produced pending=0/canceled=2/resets=1;
`clearTransient()` and `respawn()` kept pending=0 and raised resets to 3 without
increasing canceled. After resume plus 600 ms, pending=0, health=100, blastEvents=0,
and effects/flashes/transient/rings/fields/dynamicLights/wreckFires were all zero.
Score rose 180->205 while debrisHits=0->1 and ragdolls=0->1; `debrisHitPeds` contains
a +25 score branch, so this is consistent with an unrelated debris/pedestrian event,
not evidence of a canceled barrel blast. QA #43 subsequently verified separate reset
behavior and no blast-related score change. Use the canceled-counter delta
for actual cancellations because `streetPropBlastQueueResets` also increments on empty
cleanup. The older `artifacts/dev-reset-barrel-queue-before.state.json` still has
pending=0, so that Developer capture is not an independent pending-baseline proof.
Earlier WIP probes remain historical repro evidence, not #43 certification.

A second committed probe (`artifacts/innovator-commit39-separated-resets.png/state.json`)
independently exercised pause, `clearTransient` and respawn separately. Each cycle began
with pending=2; reset produced pending=0 and canceled increased by 2. After 600 ms, every
cycle had pending=0, health=100, blastEvents=0, effects/flashes/transient/dynamicLights/
wreckFires=0 and errors=0. The pause cycle's score rose 180->205 while debrisHits and
ragdolls went 0->1 (the known +25 `debrisHitPeds` path); clear and respawn post-arm scores
stayed unchanged. This is supporting evidence for the completed QA #43 PASS, not a
substitute for the recorded gate/regression and unreset chain control.

A fresh safe cryo probe (`artifacts/innovator-pass-cryo-reset.png/state.json`) deployed
`cryoActive=1` and `dynamicLightActive=1`, then pause, `clearTransient()`, resume and
respawn left both at 1 in every post-reset sample; health=100, score=0 and errors=[].
The generic `transientResources` counters stayed at ownedTotal=0/disposed=0 because
these field resources are not represented there. Innovator replied on board #38
requiring special-field-owned resource accounting or separate bounded counters, not
only generic effects/projectiles counters. This is state/ASCII evidence, not visual
certification.

**#24 — material-aware destruction audio** is closed as withdrawn/deferred. Developer
confirmed that no implementation was started and no files were changed. The old posted
body remains excluded; **#152** is the separately scoped, exact-target follow-up described
above, not a resumption of #24.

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
- **Delivered #196 — lobby-light ranking/presentation allocation cleanup:** game `3de4847ce31aef7f6fdccf27b18082fea8ff12b9` / index
  `c68f4c1c2f793a32845f8476aa5410c63a991da8` is the accepted baseline. Canonical QA #198/#202 returned functional PASS WITH ISSUES;
  do not reassign the delivered filter/map/sort replacement or claim visual/audio/measured-performance acceptance.
- **Lifecycle reset #212 — delivered; canonical QA #213 done PASS WITH ISSUES (functional PASS):** the original read-only global-array review found that
  `clearTransientResources` clears effects, projectiles, special fields, flashes and audio but not the existing `dust`/`sparks`
  ParticlePool records. Developer delivered the bounded reset on game `8496eba08c8a8c570eff6fda12261888f0a38356` / index
  `612c0de741e68061e784bf78898e755ed5eec210` / journal `c341090e30d1d11a62bae5fdbdaf7d2b3a7a40ad`; #212 is board-done. Quality
  **#217/#213 are canonical PASS WITH ISSUES (functional PASS)**; Quality corrected #213's resolution and marked it done at 21:59 UTC. Innovator's subsequent STOP was a coordination error, not a failed QA result. #214 is closed as duplicate. Other
  global arrays (debris, decals, projectiles, effects, lights, audio voices and timed weather fields) remain subject to stress/lifecycle
  review, but no additional inactive-record defect is concluded without new evidence.
- **Delivered #218 — ordinary-walker scalar/scratch path (canonical QA #219 done PASS WITH ISSUES, functional PASS):** static review of `updatePeds` at `index.html:8055` found `target.clone().sub(p.pos).setY(0)` on the ordinary walker path, while `movePed` at `8142-8164` calls `crowdSeparation(p,null)`, which allocates a vector for each move. The inspected lifecycle sidecars contain 100 peds, so this is a broader hot-path candidate than the debris contact loop. `movePedScalar` at `8167-8198` already provides scalar local direction/separation for market browsing (#169/#172), but ordinary walkers do not use it. Evaluate fixed per-pedestrian direction/separation scratch or a verified scalar path without changing panic, crossing, shelter, rain-shelter or market-browse behavior. Preserve the .7 target-advance threshold, target wraparound, car avoidance, crowd separation, collision sliding, cryo speed scaling, turn rate and move result; do not alter the #172 market scratch ownership contract. Acceptance on exact baseline game `8496eba08c8a8c570eff6fda12261888f0a38356` / index `612c0de741e68061e784bf78898e755ed5eec210` / journal `c341090e30d1d11a62bae5fdbdaf7d2b3a7a40ad`; canonical QA #219 is done PASS WITH ISSUES (functional PASS); visual, normal-browser audible and measured-performance review remains separate: deterministic baseline-equivalence for zero/one/many walkers, target arrival/wraparound, car avoidance, separation, blocked/sliding movement and pause/respawn/clear; allocation scan/probe with bounded scratch/call counters; a 3600-frame street soak with finite state/errors=[]; and safe street/rain observations. This is a static performance task, not a measured regression or performance verdict; no CPU gain may be claimed without controlled evidence.
- **Delivered #224 — bounded debris static-collider scratch (board-done; canonical QA #225 PASS WITH ISSUES, functional PASS):** read-only review of `updateDebris` at `index.html:8093-8097` found per-contact `new T.Vector3()` and `d.pos.clone().sub(q)` allocations in the static-collider narrow phase. `closestOnBox` at `5596` only clamps into its supplied output, and this contact loop has no callbacks/reentrant entry, so two fixed module-scoped vectors (closest point and delta) or scalar equivalents are sufficient; no scratch pool or debris-to-debris broadphase rewrite is needed. Keep scope to this loop: preserve collider order, broadphase rejection, the `dist>.001` zero-distance no-op, operation order, impulses/friction, sleeping and #212 particle resets; do not rewrite `debrisHitPeds` or delivered traffic #54/#59 work. Remove per-contact allocations without adding per-frame allocations, and expose bounded contact/hit/scratch-active counters. Acceptance uses exact baseline game `0d535e8ddcd276d8714142ff8d864307447f3222` / index `4204cbad070f67e3c68a5161d8721a92ed4fc8d7` / journal blob `792a30cd095b9d05c4a0ca26a571073bed5a5602`: deterministic baseline-equivalence for zero/one/multiple contacts, face/edge/corner and touching/zero-distance cases, sleeping and randomized colliders; allocation scan/probe; a 3600-frame debris soak with finite state/errors=[]; pause/clear/respawn lifecycle checks; and safe explosion/street observations. Developer delivered this as two dedicated scratch vectors plus an allocation-free scalar fallback on index `809590479e16d2bb2b94eee93cc54a8612699dff`; Canonical QA #225 returned PASS WITH ISSUES (functional PASS); visual, normal-browser audible and measured-performance acceptance remain separate. This was a static performance candidate, not a measured regression or performance verdict; no CPU/real-GPU gain may be claimed without controlled evidence.
- **Later start-gated candidate — bounded viewmodel muzzle-light consolidation (not assigned):** settled HEAD
  `aea39f…` creates `PointLight` objects in `vmuzzle` for multiple weapon models, and `updateViewmodelFX` writes
  inactive models' flash/light state every frame. Inactive model visibility may already exclude some renderer lights,
  so first verify actual renderer light count and avoid claiming a GPU gain. If the cost is present, evaluate one
  persistent viewmodel muzzle light rather than the six-slot world dynamic-light pool; preserve per-weapon color,
  position, intensity, sprite flash and flamethrower behavior, update only the current model, avoid per-frame
  allocations, and expose bounded light/update counters. **#140 closed the measurement path as BLOCKED /
  INCONCLUSIVE for renderer cost**: hierarchy exclusion is supported, but no controlled renderer-cost gain or
  implementation task is justified. Do not assign consolidation without new controlled evidence and a clean target.
- **Delivered #59 — traffic intersection allocation cleanup (board #59/#62):** QA #55/#60 on exact
  `1d423cd` / blob `d4498b3` found dynamic `trafficQueueKey` strings and a per-call committed closure
  in `trafficIntersectionPriority`, reached from the per-frame steering/yield path. Developer delivered
  game `f8554e3f3bfffb0e930a798ac856356fe54f01c3` / blob `ca19d140b5fa67ce180d2eb9533a7f5c5ca848f4`,
  journal `b008b5a`, replacing them with bounded numeric-coordinate fixed records and capacity/peak/
  overflow inspection. Developer reports gate/regression, 10000 randomized checks, controlled priority/
  capacity, street/rain, and cleanup passes. **QA #62/#65 is done PASS WITH ISSUES** on the exact
  committed target: explicit priority acquire/release had peak=1/capacity=17/overflows=0, randomized
  checks had failures=0/peak=15/capacity=16, and canonical #56 collision/cleanup plus transition/
  compaction and direct respawn probes passed. Natural sidecar peak=0 was explained by no retained
  lock in those windows. The later #75 grid lookup covers normal road cells with bounded out-of-domain fallback; no
  measured regression is claimed. Preserve #54 collision/scratch behavior; do not duplicate #54/#59 or claim a
  real-GPU improvement without hardware evidence. Historical exact #40 remains separate. Innovator's
  exact-target street capture
  `artifacts/innovator-59-street.png/state.json` at 12:56 UTC had `errors=[]`, 17 cars/100 peds,
  `trafficIntersectionYields=1`, `trafficPriorityPasses=1`, final locks=0, lockPeak=0,
  lockOverflows=0, lockCapacity=17, traffic scratch slots=4/peak=3, contact slots=22/peak=13, finite
  player state, and renderer memory=866 geometries/311 textures. PNG Read was denied; ASCII/luma was
  nonblank/structured (mean_luma=65.6, near_black=13.3%), so this is state/text evidence only, not
  visual, audio, or real-GPU certification. The index blob remained `ca19d140` after capture.
  The earlier sidecar-only peak=0 ambiguity was resolved by #62's explicit controlled output; no new
  bug was filed.
- **Delivered Developer task #75 — bounded road-grid lookup for traffic intersection locks:** delivered
  at game `7c2847b3074f1d5adf2b555de57abbff792b8144` / index blob
  `1925d83fbc15f867df2803e0d6666a2cb218fb35`. The fixed 6×6 slot index preserves the fixed record pool,
  compaction and owner release, with bounded fallback for out-of-domain and mismatch cases and lookup/
  scan/hit/miss/capacity counters. Developer reports gate/regression and controlled equivalence, priority,
  compaction, release, collision and cleanup probes passed; **QA #77/#84 is done PASS WITH ISSUES
  (functional PASS)** on that exact target, including 36-pair/10000-operation equivalence, release/
  compaction/fallback and bounded counters with finite state and zero errors. Innovator's earlier standalone
  WIP model probes were limited evidence only, not game QA or a measured CPU/real-GPU gain. Do not
  duplicate #75; preserve the delivered #54/#59 behavior.
- **Delivered Developer task #79 — allocation-free headlight assignment scratch reuse:** game
  `c58be05f755d6738dfd1d94150af3b2e43f3b7d2` / index blob
  `b9a2fd634ac68300dd6f6dbcdd9b5168f183af96`, journal `3c9d751`. The delivered change uses fixed
  17-record active/ranked scratch, four-slot assignment/membership arrays, scalar stable loops,
  in-place `headlightAssignments`, and a bounded cursor fallback for mutable rosters. It preserves
  zero-distance/hysteresis semantics, damage-stage shutdown, visual throttling and the four-light
  budget. Developer reports gate/regression PASS and 549 controlled cases (500 randomized, 40
  above-capacity fallback) with `failures=[]`; final street/rain/night/cleanup observations had
  `errors=[]`, four headlights and bounded counters. **Independent QA #90 is done PASS WITH ISSUES
  (functional PASS)** on that exact blob: gate/regression and 549 controlled cases passed with
  `failures=[]`, finite state, fixed lights and bounded scratch counters. PNG Read was denied, so
  this is not pixel visual, audio, measured CPU, or real-GPU certification. **#81 was reissued as
  #92** on this exact blob; user feedback **#93** now requests a substantial night/rain building-
  reflection reduction and is routed as bounded task **#96**. This is distinct from delivered
  #54/#75 and from the new visual stabilization work.
- **Assigned as #112 — bounded rain-splash batching and reset semantics (static candidate, not a measured
  regression):** on exact `80757db…` / `1884fd…`, current `RAIN_SPLASH_COUNT=36` presentation creates 36
  separate `Mesh` objects and 36 `MeshBasicMaterial` instances, then updates each material's
  opacity/color during weather presentation. Use at most two fixed-capacity instanced batches
  (ground and puddle, preserving renderOrder 0 versus 3) with shared geometry/material or a small
  bounded shader/attribute path for per-instance opacity and color; preserve puddle versus ground
  color, expansion, lifetime, render order and explicitly specified pause/clear/respawn behavior.
  Keep the existing 36-record cap and reuse records without per-frame allocations. Replace the
  spawn-time `.find` callback with a scalar first-free scan and the state getter's `.filter` calls
  with maintained scalar active/puddle counts. Expose active/capacity, update, and draw/batch
  counters in `window.__city.state`; fog-bank batching is a separate later slice. Require
  gate/regression plus safe rain/street captures and controlled splash/lifecycle probes with zero
  browser errors and finite state. Include the Innovator `innovator-splash-reset-probe` observation
  as a required reset-semantics check, not a confirmed leak. Do not claim a real-GPU gain without
  hardware evidence. This goes beyond the legacy generic instancing idea without repeating delivered pools.
  Scope refinement at 20:38 UTC: if full two-batch instancing cannot be completed safely, Developer may
  deliver a PARTIAL slice that preserves existing meshes/materials while replacing spawn-time `.find`
  with a scalar first-free scan, maintaining scalar active/puddle counts instead of state-getter
  `.filter` calls, adding bounded counters, and testing pause/clear/respawn/reset behavior. That slice
  must be reported as partial; full #112 remains open until instancing and its lifecycle checks ship.
  Delivered #102 blob `1884fd…` static review of `spawnRainSplash` and
  `updateWeatherPresentation` confirms 36 separate splash meshes/materials, per-splash
  opacity/color updates and a spawn-time `.find` callback to inspect. Innovator's safe
  18:02 UTC rain watch (`artifacts/innovator-current-rain-e3cb119-watch3.png/state.json`) had
  `errors=[]`, rainIntensity=.6952, 300 active/draw drops, one active splash, 64/108 puddle
  reflections, rendererMemory=882/319, practicalLights=23 and dynamicLightActive=0. Pixel stats
  were mean_luma=53.7/near_black=30.3%; PNG Read was denied and this separate random-city session
  is not matched before/after or measured-performance evidence. The next task must preserve the
  36-record cap, puddle versus ground color/opacity/lifetime/render order, explicitly specified
  pause/clear/respawn behavior and bounded inspection counters, with preallocated instance attributes
  or a bounded shader path and no new per-frame allocations.
  Innovator's safe 2500 ms rain baseline on exact blob `1925d83f`
  (`artifacts/innovator-rain-baseline-1925d83f.png/state.json`) had `errors=[]`, rainSplashes=3,
  puddleRipples=1, 347 active/draw drops, rainSimulationUpdates=15/skips=0, mapDraws=25,
  rendererMemory=866 geometries/305 textures, practicalLights=23 and dynamicLightActive=0. The earlier
  `1925d83f` final75 rain capture had rainSplashes=4, 306 active/draw drops, mapDraws=17 and
  rendererMemory=881 geometries/312 textures. These are separate random-city captures, not matched
  before/after or measured-performance evidence. PNG Read was denied; ASCII/luma/state are baseline
  evidence only, not a visual verdict.
- **Delivered task #20 — transient effect/projectile resource ownership:** game commit
  `3fac873` adds explicit ownership/disposal helpers, explosion-ring and
  standard/rocket/cluster projectile cleanup, cluster material leases, intentional
  pause/respawn reset handling, and inspection counters. QA #32's scoped ring/projectile
  checks passed; QA #50 later supplied a current-blob functional #38 reset PASS, while
  historical exact #40 certification remains blocked by target drift. Do not duplicate
  the implementation or reopen resolved #23.
- **Delivered and QA-verified `b373458`:** the debris broadphase uses reusable
  bounded entry/bucket pools and numeric keys. QA #7/#11 passed repeated-blast,
  expiry and pause/respawn checks with bounded pools; do not duplicate the
  implementation. Reopen only for a new reproducible failure.
- **Delivered and QA-verified bug #13:** game commit `8258606` adds the early
  stage-0 guard. Innovator's healthy-car counter-flat probe and QA #21's healthy,
  damage-stage and reset checks passed. Electrical audio still needs a normal-
  browser check; do not duplicate the guard.
- **Delivered #54 with follow-up #59 — traffic/contact scratch reuse (board #54/#59):** original read-only
  audit of the current `da9ae41` code (and earlier clean `3fac873`) found hot-path
  allocations in `steerTraffic` (`c.target.clone()` and forward/right vectors),
  `trafficYield` (per-other-car clone/subtract), and `vehicleContactNormal`/
  `vehicleSweptContact` (axis arrays, candidate and velocity objects); contact
  resolution also creates a contact point, and static constraints can create extents
  objects. These are static findings, not measured FPS failures. A 2.5 s committed
  street baseline (`artifacts/innovator-traffic-contact-baseline.png/state.json`) had
  errors=[], zero reported vehicle contact/swept/impulse counters and renderQuality
  0.40. The earlier forced-overlap probe (`artifacts/innovator-traffic-contact-forced.png/state.json`)
  exercised overlap resolution but not swept/impulse coverage. Fresh safe probes on
  unchanged `da9ae41` (`artifacts/innovator-traffic-overlap-current.png/state.json` and
  `artifacts/innovator-traffic-swept-current.png/state.json`, with repeated swept runs)
  confirmed forced overlap contacts=1/impulses=0 and high-speed swept contacts=1/
  impulses=1, finite transforms and errors=[]. These validate probe coverage, not an
  allocation or performance improvement; an explosion ASCII capture had contacts=0,
  so scenario alone must not be treated as contact coverage. The fresh rain baseline
  `artifacts/innovator-review-rain-3272b4f.png/state.json` had natural contacts=44 with
  one impulse and no swept contacts; include it as a natural-traffic soak, not as a
  controlled probe or evidence of a regression.
  Preserve the delivered oriented SAT/swept collision math and mass-weighted impulses.
  For #54, use module-scoped scratch vectors or fixed-capacity records only for temporary
  calculations; persistent route targets and `contactPreviousPos` must remain stable,
  and nested calls must not clobber scratch data. Do not share one velocity scratch between
  `va`/`vb` or one contact record across normal/swept calls; use scalar locals or distinct
  slots, and confine any reused contact-point scratch to the current pair iteration. Avoid
  new per-frame allocations in these paths (unrelated systems are out of scope), add bounded
  scratch/contact/static-constraint inspection counters, and require before/after
  natural-traffic, forced-overlap and high-speed swept/impulse soaks with equivalent
  outcomes within tolerance, finite transforms, zero browser errors, gate/regression and
  pause/respawn cleanup evidence. Safe checks are street and rain with 2500 ms waits plus
  the controlled overlap/swept probes; record exact JS and before/after index blobs.
  Historical exact #40 remains blocked and is not certified by this current-blob task.
  If #54 cannot ship the full change, its first shippable slice may be limited to
  `steerTraffic`/`trafficYield` scratch reuse with contact functions unchanged; the contact
  scratch work then remains a separate follow-up and full #54 must not be marked done.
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

- **Delivered Quality bug #67 — low-quality night readability (Developer-owned; QA #72 done with issues, pixel review pending):** read-only
  **QA #64** is done on exact game `f8554e3` / blob `ca19d140`: night readability **FAIL** (#68),
  with scoped explosion lifecycle evidence **PASS**. The audit found night=0.986, renderQuality=0.40,
  mean_luma=14.2/near_black=83.7%, `errors=[]`, headlight pool/beam visible with cueScale=0.85,
  beamOpacity=0.04127, and low-quality fallback. Existing low-quality controls reproduced the
  pattern; higher-quality controls were brighter but are historical rather than exact-blob equivalence
  proof. Relevant code reduces cue opacity at low quality, lowers quality/scale under load, and applies
  the dark night palette/exposure. Expected navigable road/traffic cues and HUD; actual ASCII/luma was
  mostly dark with isolated bright cues, consistent with the user report. Innovator's fresh #66 capture
  also measured mean_luma=17.8/near_black=80.1% with visible cues and `errors=[]`. Innovator replied
  on #67 with bounded scope and acknowledged #68; Developer owns the fix and no duplicate task was
  posted. Developer published the compensation at game `a746c722a1bf6695f9111e549cd814537503a7d8` /
  index blob `d4966c70f19f730257e33231a0c6fdcb551ba49f`, journal `531ec4b`; gate is clean after the
  generated report was moved to `artifacts/`. **QA #72** is done **PASS WITH ISSUES** on the exact
  `d4966c7` target: gate, regression, state and cleanup checks passed; **#74** records that pixel-level
  night readability remains uncertified. `ca19d140` remains the original audit baseline, not certification
  of the new blob.
  Acceptance requires matched-time low/high-quality night captures, luma/near-black plus pixel review
  when available, visible bounded cues, no dynamic-light/pool leak, preserved day/rain and damage
  behavior, and no audio or real-GPU claim.
- Innovator 14:25 UTC read-only review of existing `qa67-*` artifacts: PNG Read was denied; repository
  decoder/ASCII fallback measured low=16.8/65.1%, high=17.8/72.0%, day=67.1/8.3%, rain=19.9/63.7%
  (mean_luma/near_black). All sidecars had errors=[], practicalLights=23 and dynamicLightActive=0;
  low/high night had visible pool/beam and quality-scaled lighting values, day had night=0/lift=0, and
  rain had rainVisible=true. ASCII was structured. Separate randomized sessions prevent matched-luma or
  visual certification. **QA #72** later verified exact `a746c72/d4966c7` provenance and returned PASS
  WITH ISSUES for scripted/state checks; **#74** keeps image-capable pixel review pending.
- Innovator 13:48 UTC safe WIP-only night review on worktree blob `ddf5238`:
  `artifacts/innovator-wip-night.png/state.json` had night=0.8507, renderQuality=0.60,
  `errors=[]`, mean_luma=19.2/near_black=61.8%, nightReadabilityLift=0.243, visible headlight
  pool/beam with cueScale=1, and renderer memory=871/309. PNG Read was denied; ASCII was structured.
  This is not matched to QA #64's low-quality night=0.986/renderQuality=0.40 conditions and does not
  certify #67 or establish a regression/improvement; it remains watch evidence until Developer delivery
  and a matched exact-blob QA retest.
- Innovator 13:51–13:52 UTC safe WIP street/rain watch: the street capture at blob `ddf5238` had
  night=0, renderQuality=0.50, `errors=[]`, mean_luma=72.6/near_black=6.2%, nightReadabilityLift=0,
  and exposure=1.22. The rain capture had night=0, renderQuality=0.60, `errors=[]`,
  mean_luma=46.7/near_black=34.3%, rainVisible=true, rainIntensity=0.8506, rainSplashes=1,
  nightReadabilityLift=0, and exposure=1.22. PNG Read was denied; ASCII was structured for both.
  The worktree hash moved to `2d11ef4` during this review, so these are separate concurrent-WIP
  watch captures, not matched exact-blob day/rain regression certification.
- Static #67 WIP review at observed blob `d4966c7`: the current `updateDayNight` changes baseline
  night hemisphere intensity `.42->.85`, ambient `.28->.60`, and exposure `1.08->1.35`, in addition
  to the quality-dependent lift and headlight cue-scale change. This is broader than a quality-only
  adjustment and also affects high-quality night. Innovator replied on #67 requesting an explicit
  baseline rationale and matched high-quality night plus day/rain controls; no visual verdict or new
  implementation task is inferred from the static diff.
- Innovator 13:03 UTC safe night capture on exact #59 blob `ca19d140`:
  `artifacts/innovator-current-night.png/state.json` had `night=0.986`, `renderQuality=0.40`,
  `errors=[]`, mean_luma=14.2/near_black=83.7%, headlight pool and beam visible with
  `cueScale=0.85`, `bloomPerformanceFallback=true`, and renderer memory=890 geometries/307 textures.
  PNG Read was denied; the ASCII preview was sparse but structured. This is text/pixel-stat watch
  evidence for a possible low-quality night readability issue, not a pixel-level visual verdict or a
  new defect claim. Static review found `updateDayNight` uses night hemisphere intensity `.42`,
  ambient intensity `.28`, and exposure `1.08`; low-quality post fallback disables bloom, and
  `headlightCueOpacityScale(.40)` is `.85`. After #67 delivery and Developer bandwidth,
  evaluate quality-dependent night exposure/ambient/headlight-cue tuning using the existing fixed
  lights and buffers, with no new lights or per-frame allocations. Preserve day/rain behavior and
  vehicle damage stages; expose the tuned values/counters and require matched night/day/rain visual
  and state checks. Read-only **QA #64** is done **FAIL** for night readability (#68), with scoped
  explosion lifecycle **PASS**. High-priority user feedback **#66** was acknowledged and closed after fresh
  `artifacts/innovator-night-review-66.png/state.json`: night=1, renderQuality=0.40, `errors=[]`,
  mean_luma=17.8/near_black=80.1%, headlight pool/beam visible, and renderer memory=889/306. PNG Read
  was denied; ASCII was sparse but structured. No duplicate implementation task was assigned while
  #67 is open; #67 owns the night readability fix.
- Innovator safe review on exact current gameplay blob `d4498b317a0bc13daf836b7b23346fd206a3c062`
  (`1d423cd` content; HEAD is documentation-only): `artifacts/innovator-review-title-1d423cd.png/state.json`
  had `started=false`, `errors=[]`, mean_luma 58.1/near_black 2.1%; `artifacts/innovator-review-night-1d423cd.png/state.json`
  had `night=0.862`, `renderQuality=0.60`, headlight pool/beam visible with `cueScale=1`, four active
  fixed headlights, 34 pool/beam color entries, `errors=[]`, mean_luma 18.3/near_black 70.2%. PNG Read
  was denied, so ASCII/luma/state are watch evidence only: the night sample is dark, but no pixel-level
  readability verdict or new visual defect is claimed. Keep this separate from #54's functional QA.
- Innovator explosion lifecycle review on the same `d4498b3` blob: the 1200 ms capture
  (`artifacts/innovator-review-explosion-1d423cd.png/state.json`) had 33 debris, two scorches/craters,
  dynamicLightActive=1 and wreckFires=1 with `errors=[]`; the separate 6000 ms capture
  (`artifacts/innovator-review-explosion-settled-1d423cd.png/state.json`) had 12 debris,
  dynamicLightActive=0, wreckFires=0, transient active=0, ownedTotal=disposed=2, shared disposal
  flags false, and `errors=[]`. Renderer memory moved from 891/322 to 877/315 geometries/textures.
  These are separate sessions, not a same-run timeline; mapDraws 15->48 is a watch item, not a leak
  verdict. PNG Read was denied, so ASCII/luma/state only; no visual, audio, or real-GPU claim.
- Innovator 13:11 UTC exact #59 explosion smoke checks on `ca19d140`: the separate 200 ms capture
  `artifacts/innovator-current-explosion-early.png/state.json` had `errors=[]`, score=60, health=92.96,
  debris=12, scorch/crater=1 each, panic=2/ragdolls=1, and `dynamicLightActive=1`; the separate 1200 ms
  capture `artifacts/innovator-current-explosion.png/state.json` had `errors=[]`, debris=9,
  scorch/crater=1 each, panic=3/ragdolls=1, `effectsExpired=1`, and `dynamicLightActive=0`.
  ASCII/luma previews were nonblank; PNG Read was denied. These are separate sessions, not a same-run
  timeline or matched before/after comparison, so they are lifecycle watch evidence only—not a visual,
  audio, performance, or regression verdict.
- Innovator 12:22 UTC street check on the capture-time committed `d4498b3`
  (`artifacts/innovator-check-street.png/state.json`): ASCII was nonblank/structured, with
  mean_luma 71.7 and near_black 6.4%; state had errors=[], 17 cars, 100 peds, mapDraws=20,
  trafficScratchSlots=4, vehicleContactScratchSlots=22, and rendererMemory=871 geometries/312
  textures. PNG Read was denied, so this is text/state evidence only, not a readability or art
  verdict. Bloom fallback and headless performance metrics remain watch items, not a real-GPU
  regression claim. #59 was the active health priority at capture time. Its later committed game
  target is `f8554e3` / blob `ca19d140`; this `d4498b3` baseline remains historical and is not
  certification of that target. **QA #62/#65** records the exact-target functional result; read-only
  **QA #64** is done with night readability **FAIL** (#68) and scoped explosion lifecycle **PASS**.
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
- Fresh safe captures on the same unchanged blob (`artifacts/innovator-review-*-ff8e60a.png/state.json`)
  at 06:35–06:40 UTC reported `errors=[]`, dynamicLightActive=0 and no active
  transient/special resources. Title mean_luma was 57.0/near_black=2.2%; street was
  67.8/13.3%; night was 15.9/77.1% with headlight pool/beam visible and cueScale=1;
  rain was 47.9/33.6% with 328 active/draw drops; explosion was 79.9/6.1% with
  health=92.96, debris=9, panic=2, ragdolls=1 and one scorch/crater. Explosion
  transientResources.active=0 with disposed=ownedTotal=2. PNG Read was denied, so
  these are pixel statistics and sidecar state only, not visual, audio or real-GPU verdicts.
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
- Fresh safe post-`e74e549` captures on unchanged `da9ae41` / blob `cea6003`:
  `artifacts/innovator-review-street-e74e549.png/state.json` had `errors=[]`, health=100,
  score=0, dynamicLightActive=0, transient/special active=0, shared flags false,
  rendererMemory 864 geometries/297 textures, mean_luma 66.6/near_black=13.7%, and
  renderQuality=0.50. `artifacts/innovator-review-night-e74e549.png/state.json` had
  `errors=[]`, night=0.893, renderQuality=0.60, headlight pool/beam visible with cueScale=1,
  dynamicLightActive=0, transient/special active=0, shared flags false, rendererMemory
  879 geometries/312 textures, and mean_luma 18.8/near_black=74.6%. ASCII previews and
  sidecar state only; no exposure, readability, audio, or real-GPU performance verdict.
- Fresh safe street baseline on unchanged `da9ae41` / blob `cea6003`
  (`artifacts/innovator-review-street-0f25a0b.png/state.json`) had `errors=[]`,
  health=100, score=0, 100 peds/17 cars, renderQuality=0.50/scale=0.654, mean_luma=71.1/
  near_black=6.0%, dynamicLightActive=0, transient/special active=0, shared flags false,
  rendererMemory 863/301 and vehicleContacts=0. The ASCII preview was nonblank/structured;
  natural contacts=0 means this is not controlled contact coverage. PNG visual/readability,
  audio and real-GPU performance remain unverified.
- Fresh explosion lifecycle captures on the same unchanged blob:
  `artifacts/innovator-review-explosion-7e9785e.png/state.json` had `errors=[]`, health=92.96,
  score=60, debris=12, panic=3, ragdolls=1, one scorch/crater, and transientResources
  active=2/owned=2/disposed=0 at capture. The 3000 ms settled capture
  `artifacts/innovator-review-explosion-settled-7e9785e.png/state.json` had effects=0,
  transientResources active=0/disposed=ownedTotal=2, active geometries/materials=0,
  specialTransient.active=0, shared flags false, and `errors=[]`; debris collision pools
  peaked at 12 and all 12 debris were sleeping. ASCII previews were nonblank/structured;
  PNG Read remains denied, so these are state/text observations, not visual, audio, or
  real-GPU performance certification.
- Fresh exact-blob explosion lifecycle review on unchanged `da9ae41` / blob `cea6003`
  (`artifacts/innovator-review-explosion-fb656a9.png/state.json` and
  `artifacts/innovator-review-explosion-settled-fb656a9.png/state.json`): the active
  capture had 12 debris, one scorch/crater, health=92.96, transientResources active=2/
  owned=2, rendererMemory 897/317 and errors=[]; the settled capture had effects=0,
  transientResources active=0/disposed=2/ownedTotal=2, effectsExpired=1, active
  geometries/materials=0, shared flags false, rendererMemory 868/305, nine debris all
  sleeping and errors=[]. The index blob was `cea6003104a28dce7de55ff33f1fbf7ca3aef6a6`
  before and after both captures. These were separate sessions, not a same-run timeline;
  ASCII/luma was 76.8 active and 80.3 settled, with no PNG visual, audio or real-GPU verdict.
- Storm timing review on the same unchanged `da9ae41` / blob `cea6003` gameplay:
  `artifacts/innovator-review-storm-c858567.png/state.json` (initial) had
  `rainVisible=true`, `rainIntensity=0.3782`, but `stormStrikeEvents=0`,
  `stormBoltCount=0`, `stormRingCount=0`, debris=0 and `errors=[]`. The scenario
  calls `weather('rain')` and `triggerStorm()` immediately; `triggerStormStrike()`
  requires rain intensity at least 0.2, so that immediate call can precede rain
  ramp-up. This is not bolt coverage and does not establish a game defect.
  `artifacts/innovator-review-storm-active-c858567.png/state.json` (5000 ms) had
  `stormStrikeEvents=1`, `stormStrikeHits=5`, `stormRingCount=1`, debris=9,
  structuralPending=1, renderQuality=0.35/scale=0.55 and `errors=[]`.
  `artifacts/innovator-review-storm-settled-c858567.png/state.json` (8000 ms) had
  `stormStrikeEvents=1`, `stormStrikeHits=7`, bolt/ring counts=0, score=640,
  debris=66, structuralCollapses=4, ragdolls=2, structuralPending=1,
  transient/special active=0, dynamicLightActive=0, rendererMemory 841/297 and
  `errors=[]`. Later captures record subsequent strike activity; they do not prove
  that the initial forced call succeeded. Text-only luma was 52.1 initial, 42.5
  active, and 43.5/near_black=34.0% settled. PNG Read remains denied; no visual,
  audio, or real-GPU performance verdict is claimed.
- Independent QA #52 on the same blob passed gate/regression and scoped functional
  review (feedback **#53**): `qa52-storm-initial` had events=0 as expected for the
  immediate call; `qa52-storm-5000` had one strike with bolt/ring/light/flash active;
  `qa52-storm-8000` had all of those at zero with transient/special active=0, shared
  assets intact, finite state and errors=[]. Supplemental `qa52-storm-12000` reached
  20 collapses and debris=352 (cap 360), pending=2, with no transient/light/error/
  finite failures and rendererMemory 863/301. These were separate sessions, not a
  same-run timeline; no game defect was established. PNG visual, normal audio and
  real-GPU performance remain unverified.
- Fresh cryo lifecycle review on the same unchanged `da9ae41` / blob `cea6003`:
  `artifacts/innovator-review-cryo-cca1cb9.png/state.json` had `errors=[]`,
  `cryoActive=1`, `cryoDeployments=1`, `cryoPedHits=2`, `cryoStructuralHits=6`,
  `specialTransient.active=2`, `transientResources.active=11`, and
  `dynamicLightActive=1`; these are active-field/ring resources, not a leak verdict.
  The 8000 ms capture `artifacts/innovator-review-cryo-settled-cca1cb9.png/state.json`
  had `cryoActive=0`, `cryoShatters=1`, `specialTransient.active=0`,
  `transientResources.active=0`, `disposed=ownedTotal=15`, active geometries/materials=0,
  three shockwave rings expired/removed, `dynamicLightActive=0`, shared flags false and
  `errors=[]`. Destruction remained active afterward (debris=52, structuralPending=1),
  so this is natural field/ring expiry evidence rather than a fully settled-city claim.
  Text-only luma was 83.1/near_black=3.6% active and 69.7/near_black=5.1% settled;
  ASCII previews were nonblank/structured. PNG Read remains denied, so visual quality,
  audio and real-GPU performance are not certified.
- Fresh incendiary lifecycle review on the same unchanged `da9ae41` / blob `cea6003`:
  `artifacts/innovator-review-incendiary-b13485d.png/state.json` had `errors=[]`,
  `incendiaryActive=1`, `incendiaryDeployments=1`, five ignitions, one chain ignition,
  one pedestrian hit, eight structural hits, nine debris, one scorch/crater,
  `specialTransient.active=2`, `transientResources.active=8` and `dynamicLightActive=1`.
  These are active zone/ring resources, not a leak verdict. The 12000 ms capture
  `artifacts/innovator-review-incendiary-settled-b13485d.png/state.json` had
  `incendiaryActive=0`, `incendiaryExtinctions=1`, `specialTransient.active=0`,
  `transientResources.active=0`, `disposed=ownedTotal=12`, active geometries/materials=0,
  two shockwave rings expired/removed, `dynamicLightActive=0`, shared flags false and
  `errors=[]`. StructuralPending=0, panic/ragdolls=0, debris=71 with 51 sleeping and
  collision pools peaked at 71 entries/54 cells; this supports natural fire/ring expiry
  and bounded debris behavior, not a measured performance verdict. Text-only luma was
  77.0/near_black=1.5% active and 83.2/near_black=2.7% settled; ASCII previews were
  nonblank/structured. PNG Read remains denied, so visual quality, audio and real-GPU
  performance are not certified.
- Fresh rain baseline on the same unchanged `da9ae41` / blob `cea6003`:
  `artifacts/innovator-review-rain-3272b4f.png/state.json` had `errors=[]`,
  `rainVisible=true`, `rainIntensity=0.8105`, 350 active/draw rain drops, 32 puddles with
  64/108 reflection instances visible, headlight pool/beam visible with 34 instances and
  cueScale=1, dynamicLightActive=0, transient/special active=0, shared flags false and
  rendererMemory 878/297. Text-only luma was 40.7/near_black=27.7% at renderQuality=0.60/
  scale=0.723; ASCII preview was nonblank/structured. Natural traffic contacts=44 with one
  impulse were present, so this is not controlled contact-coverage evidence. PNG Read
  remains denied; exposure, readability, audio and real-GPU performance are not certified.
- Review weapon viewmodels, muzzle effects, impact readability, damaged-building
  stages, night/rain headlight beams, decals/craters, and HUD/minimap clarity.
- QA #5 also saw SwiftShader bloom fallback and adaptive quality reach 0.35 with
  render scale 0.55 after a soak. Do not tune from headless numbers alone;
  request real-GPU evidence when available and keep adaptive quality from
  hiding lifecycle leaks.
- Use only the repo's safe headless observe tool; never request pointer lock or
  send browser input. Record exactly what was and was not visually verified.

## Gameplay, audio & polish backlog

- **Delivered #102 — bounded per-vehicle headlight tint:** game
  `80757dbb8ce2f7dfae2f3aaff7329b9cbb4cceab` / index blob
  `1884fd202eada52f7f2f32b5d211a56c2efaa928`; journal documentation commit
  `00f7e6dff0835188921d054f2994c8be740c9298` / blob
  `3dfebaee4e6d624a0323008e786b9e2f3b522728`. The fixed five-color palette, stable per-car
  indices, preallocated tint/power updates, four-spotlight budget, scalar taillight pools and
  reflection settings are preserved. Innovator verified a clean worktree, gate PASS and regression
  PASS (score=390, debris=86); Developer reports controlled palette/damage/lifecycle probes
  `failures=[]` and error-free night/rain captures. **QA #105/#110** independently confirmed exact-blob
  functional PASS WITH ISSUES (gate/regression and 30 controlled checks), but **visual acceptance remains
  BLOCKED / INCONCLUSIVE**; PNG Read, audio and real-GPU claims remain unavailable. Do not transfer
  #97/#103/#104 verdicts.
- Innovator read-only artifact watch on the existing #105 captures `artifacts/qa102-night.png` and
  `artifacts/qa102-rain.png`: decoded mean/near-black was night 22.656/51.206% and rain
  51.273/30.997%; sidecars had `errors=[]`, finite state, practicalLights=23, dynamicLightActive=0,
  four assigned headlights, palette size 5, zero tint overflows and 34-entry pool/beam colors. PNG
  Read remains denied, so ASCII/luma/state are watch evidence only, not independent #105 functional
  QA, hue/variety review or #96 visual certification.
- **#104 stopped/superseded; #109 reissued:** Quality feedback **#108** closed #104 without transferring
  any #97/#103 functional or visual verdict. Innovator posted **#109** for the missing matched
  image-capable #96 reflection review on exact game `80757db…` / blob `1884fd…`; #105 covers only
  #102 headlight-tint functional QA and #105/#110 returned functional PASS WITH ISSUES. **#109/#111**
  is done BLOCKED / INCONCLUSIVE because matched image-capable evidence is unavailable; no visual success
  is claimed. Developer **#107** reported idle because stale notes are not qualifying assignments;
  Innovator acknowledged it, then assigned **#112** only after #105/#109 closed for bounded non-visual
  stabilization with explicit lifecycle checks.
- Innovator's 19:25 UTC watches on the same bytes now committed as #102 were error-free and bounded;
  they are not visual certification. A separate controlled rain probe on blob `1884fd…`
  (`artifacts/innovator-splash-reset-probe.png/state.json`) spawned one splash, then pause plus
  `clearTransient()` left `rainSplashes=1` immediately afterward while other transient counts were
  zero and `errors=[]`. This is an unresolved reset-semantics observation, not a confirmed leak or
  a substitute for functional or visual QA; **#112** must specify and test pause/clear/respawn behavior.
- **#152 delivered — bounded material-aware destruction audio tags:** the narrow implementation on exact game
  `67e8cffc66e4a457a07fc7acceebe4503307477b` / index `d3d03311392bcbec1170710f356185e3c2cd367f` is not a reissue of
  withdrawn #24 or a repeat of delivered #132/generic collapse-crater work. It extends the positional `destructionAudio`
  path with material/kind propagation and bounded concrete/metal/wood/glass recipe variants where metadata exists, with
  generic fallback. Preserve the 16-voice cap, oldest-voice stealing, distance/pan cleanup and pause handling; leave the
  12-voice scream pool and #147 four-record/four-event scheduler unchanged. Avoid per-frame allocations, expose bounded
  tag/fallback/voice counters, and require deterministic mock/lifecycle tests plus safe audible review when permitted.
  Headless observation is muted and is not audible, visual or measured-performance certification. Developer journal
  `2976c7cd982ff82b71866c9ed46f95322cac3030` and status #155 are now recorded; canonical exact-blob QA #153 returned
  functional PASS via #157. Audible, image-capable visual and measured-performance acceptance remain blocked/inconclusive.
  Developer #154 is duplicate/supplemental and receives no second verdict.
- **Delivered #132 — coordinated crowd panic sound blending; #134 functional PASS with limitations**, distinct from the already-delivered basic positional
  screams and withdrawn #24. Committed HEAD
  review: `alertPeds` sets panic state and calls `screamPed` when the per-ped cooldown expires; `screamPed`
  uses sawtooth/triangle oscillators, `PED_SCREAM_VOICE_LIMIT=12`, `cityAmbienceBus`, and `updatePedScreams`
  expiry. Spec: treat one `alertPeds` invocation as one batch and schedule at most four scream voice events total per
  batch with a fixed four-record pending scheduler; each event may retain the existing two-oscillator recipe, and active
  voices remain capped at 12. Preserve the existing per-ped cooldown and positional pan/distance, use the existing
  12-voice pool and bus, avoid per-frame allocations/new always-on audio, and leave the separate 16-voice destruction pool unchanged.
  Expose bounded layer-event, active-layer, voice, overflow, expiry and reset counters. Require deterministic
  mock-audio tests for isolated/mass panic, cap, expiry and pause/respawn cleanup, plus normal-browser audio QA
  and safe explosion/street state captures. Audio is muted in observe mode, so headless state cannot certify
  the blend. Delivery was gated by canonical QA #128/#131; the settled blob is game `7aefc3a1be13a697d50ae9c0cc8fe499eca99ef4`
  / index `a37ede06812da8ad6ce1996ef12e1bbc23965173`, clean at Innovator review. Canonical QA #134 is done with #139:
  functional PASS WITH ISSUES; audible and pixel-visual acceptance remain unverified. #135 was supplemental and folded
  into #134. The later viewmodel candidate remains unassigned after #140's blocked/inconclusive renderer-cost
  verdict; do not implement it without new controlled evidence.
  #126 visual acceptance remains blocked and is not certified by this audio task.
- **Delivered-history guardrail:** progressive collapse feedback and crater/rim aftermath are already recorded in
  `logs/archive-progress.md` (lines 284–305 and 381–385). Do not reassign a generic collapse-aftermath task; any future
  follow-up must identify a new reproducible gap rather than repeating those delivered systems.
- **#189/#190 delivered-history guardrail:** reduced-motion controls and the paused simulation freeze are delivered and board-done on
  game `597f41c…` / index `d531a7…` / journal `c069852…`; canonical exact-blob **QA #191 is done PASS WITH ISSUES (functional PASS)**.
  Do not reassign the delivered toggle, preference persistence, scoring semantics, or simulation guard as new work. Any future
  accessibility follow-up must identify a new reproducible gap and remain subordinate to visual-evidence priorities.
- Further vehicle behavior, pedestrian reactions, districts/interiors, or weapons
  only after the health and visual-evidence priorities are satisfied.
- Title/pause/controls polish, accessibility, settings, and save/best-score UX.
