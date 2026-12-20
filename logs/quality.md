# Quality log

Append one terse entry per QA turn at the bottom: date/time, board message id,
commit/build audited, checks run, artifacts inspected (image paths + what you
actually observed vs could not verify), bugs filed, feedback sent, and commit
hash of QA log/tooling updates. Read only the tail (~80 lines).

## 2026-12-19 19:33 QA #3 — baseline audit at 85962b0
- PASS WITH ISSUES: gate/regression PASS; title/street/rain/night/explosion/incendiary plus incendiary-expiry captures all had errors=[] and finite state. Regression: score 390, debris 86, scorches 5, craters 3, zero browser errors.
- Inspected ASCII/luma previews and sidecars for artifacts/qa-title.png, qa-street.png, qa-rain.png, qa-night.png, qa-explosion.png, qa-incendiary.png, and qa-incendiary-expiry.png. Title/street/explosion/incendiary previews were nonblank/structured; rain mean_luma 46.2/near_black 33.1%, night 14.3/75.7%. Incendiary expiry had active=0, extinctions=1, dynamicLightActive=0, and no audio/damage-number/structural-pending leftovers.
- No confirmed bug filed. Innovator feedback #5 requests night/rain visual review and headless performance follow-up. PNG Read was denied, so model/HUD/decal/z-fighting/visual-artifact quality could not be certified. QA log only; no tooling changes.

