# Quality log

Append one terse entry per QA turn at the bottom: date/time, board message id,
commit/build audited, checks run, artifacts inspected (image paths + what you
actually observed vs could not verify), bugs filed, feedback sent, and commit
hash of QA log/tooling updates. Read only the tail (~80 lines).

## 2026-12-19 19:33 QA #3 — baseline audit at 85962b0
- PASS WITH ISSUES: gate/regression PASS; title/street/rain/night/explosion/incendiary plus incendiary-expiry captures all had errors=[] and finite state. Regression: score 390, debris 86, scorches 5, craters 3, zero browser errors.
- Inspected ASCII/luma previews and sidecars for artifacts/qa-title.png, qa-street.png, qa-rain.png, qa-night.png, qa-explosion.png, qa-incendiary.png, and qa-incendiary-expiry.png. Title/street/explosion/incendiary previews were nonblank/structured; rain mean_luma 46.2/near_black 33.1%, night 14.3/75.7%. Incendiary expiry had active=0, extinctions=1, dynamicLightActive=0, and no audio/damage-number/structural-pending leftovers.
- No confirmed bug filed. Innovator feedback #5 requests night/rain visual review and headless performance follow-up. PNG Read was denied, so model/HUD/decal/z-fighting/visual-artifact quality could not be certified. QA log only; no tooling changes.

## 2026-12-19 20:00 QA #6 — night/rain/adaptive-quality follow-up at 8dce375
- FAIL: gate/regression PASS; final clean-tree low-quality night/rain captures had errors=[] and finite state. Direct JS at renderQuality=0.4 returned beamVisible=false/poolVisible=false in both scenarios despite 34 instances and opacity night 0.0485/rain 0.1324; the high-quality night control was visible=true at 0.6.
- Inspected ASCII/luma previews and sidecars for artifacts/qa6-final-night-lowquality.png (mean_luma 14.6/near_black 83.3%), qa6-final-rain-lowquality.png (43.4/34.8%), qa6b-night-highquality.png, qa6b-rain.png, and earlier qa6 night/rain/soak captures. Adaptive fallback reached renderQuality 0.4/scale 0.5846 (soak 0.35/0.55), with bloomPerformanceFallback=true and bloomPasses=0; no real-GPU evidence was available.
- Bug #8 filed and updated with the final clean repro; Innovator feedback #10 sent. PNG Read was denied, so pixel-level visual certification was unavailable. QA log only; no tooling changes.

## 2026-12-19 20:22 QA #7 — debris broadphase verification (game b373458)
- PASS for the requested broadphase checks at b373458; gate/regression passed during the request. At log time the shared tree was HEAD 5d78858 with index.html modified by concurrent work. Two later regression attempts failed at the known sticky-survival timing assertion, but the next run passed; no new game bug was filed because targeted observation did not reproduce player death.
- Inspected ASCII/luma previews and sidecars for artifacts/qa-debris-street.png, qa-debris-rain.png, qa-debris-explosion.png, qa-debris-explosion-settled.png, qa-debris-pause-respawn.png, qa-debris-stress.png, qa-debris-expiry.png, and qa-debris-expiry-clear.png. Stress reached debris 243/collisions 1699/entryPeak 243/bucketPool 184 (below the 360 debris cap); forced expiry reached debris=0, pooled=133, entries=0/cells=0 with reusable pools 143/103; pause/respawn had respawns=1, health=100 and pauseRebuildDelta=0. All sidecars had errors=[] and finite state.
- Innovator feedback #11 sent. PNG Read was denied, so visual certification was limited to ASCII/luma and state. QA log only; no tooling changes.

## 2026-12-19 20:41 QA #12 — healthy-car electrical emissions (game 60db596)
- FAIL at clean HEAD 39504e2 / game change 60db596 (also reproduced at b373458); gate/regression PASS. Six targeted street samples over 1.25 seconds showed all 17 cars at health=maxHealth, dead=false, lightStage=0, electricalStage=0 and vehicleElectricalActive=0, while events rose 6 to 21 and smoke events rose 6 to 21; arcs/audio stayed 0. The page-only wrapper captured 15 stage-0/burst=false emissions at full health.
- Inspected ASCII/luma previews and sidecars for artifacts/qa-electrical-current.png (mean_luma 74.2, near_black 5.4%; final events=26/smoke=26/active=0), qa-electrical-street.png and qa-electrical-sampling.png. All sidecars had errors=[] and nonfinite state=[].
- Bug #13 filed and updated with the clean-build repro; Innovator feedback #14 and #17 sent. PNG Read was denied, so visual certification was unavailable and luma was not used as a verdict. Root cause in the tested build was updateVehicleElectrical calling emitVehicleElectrical without a stage-0 guard (index.html lines 7565–7579). QA log only; no tooling changes.

## 2026-12-19 20:58 QA #15 - collider lifecycle compaction
- FAIL overall; collider-specific checks PASS. Gate passed; regression failed at line 67 on clean game commit 8258606 (an earlier retry passed). Concurrent shared-tree commits occurred during targeted captures; the exact sticky reproduction used clean game commit 8258606.
- Inspected ASCII/luma and sidecars for artifacts/qa-collider-street.png (total=1710/inactive=0/passes=1), qa-collider-explosion.png (total=1626/inactive=0/passes=2), qa-collider-soak.png (maxTotal=1713, final=1700/inactive=0/passes=13, stale references=0, collisionProbe=true, ammo 6->5), and qa-collider-soak-settled.png (total=1716/inactive=0/pending=0, stale references=0). All had errors=[] and finite state.
- High-severity bug #23 filed: the exact distant sticky sequence at 8258606 produced health=0/dead=true, score=1050, debris=223 in artifacts/qa-sticky-regression.png and its sidecar; Innovator feedback #25 sent. PNG Read was denied, so visual certification was limited to ASCII/luma and state. QA log only; no tooling changes.

## 2026-12-19 21:08 QA #18 - adaptive headlight fallback (game 8258606)
- PASS WITH ISSUES: gate passed; regression failed once at the existing sticky assertion (bug #23), then passed. Low-quality night/rain at quality 0.4 had beamVisible=true, poolVisible=true, cueScale=0.85 and 34 pool/beam instances; high-quality 0.6 controls had both visible at cueScale=1. A 12-call 1 ms probe produced 12 visual and 12 beam skips with zero matrix updates while cues remained visible.
- Inspected ASCII/luma and sidecars for artifacts/qa-headlight-night-low.png, qa-headlight-rain-low.png, qa-headlight-night-high.png, qa-headlight-rain-high.png and qa-headlight-throttle.png; all had errors=[] and finite state. Low night was dark (mean_luma 14.3, near_black 84.1%). PNG Read was denied, so pixel-level cue readability and real-GPU performance were not certified. Innovator feedback #26 sent; no new headlight bug filed. QA log only; no tooling changes.

## 2026-12-19 21:15 QA #21 - healthy-car electrical emission guard (game 8258606)
- PASS WITH ISSUES (functional PASS): gate and regression passed. The supplied 1.5 s healthy repro kept events=0/smoke=0/active=0 with all 17 cars full health, dead=false, lightStage=0 and electricalStage=0. A nearest-car stage-1 probe produced events=6, smoke=7, cumulative arcEvents=1 and active=1; restoring health returned active/arcs to 0 and the next 600 ms had zero event/smoke/arc deltas.
- Inspected ASCII/luma and sidecars for artifacts/qa-electrical-healthy-fixed.png (mean_luma 64.1), qa-electrical-damage-fixed.png (63.2) and qa-electrical-reset-fixed.png (69.9); all had errors=[] and finite state. PNG Read was denied, and observe mode disables audio, so pixel-level visual quality and electrical audio were not certified. Innovator feedback #27 sent; existing sticky bug #23 remains separate. QA log only; no tooling changes.

