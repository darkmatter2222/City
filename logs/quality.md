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

