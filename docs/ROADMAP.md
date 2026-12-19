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

## Post-24h stabilization priorities

- Audit hot paths for per-frame allocations, unbounded arrays, stale pools,
  leaked geometries/materials/lights/audio voices, and repeated work in the
  render loop.
- Inspect captured frames (title, street, rain, night, explosion, weapons) for
  visual artifacts: flickering/z-fighting beams, bloom haze, rain blur, decals
  floating/clipping, stretched geometry, HUD overlaps, minimap readability.
- Keep headless observation fast and low-impact (single instance, low priority,
  bounded timeout, no input or pointer lock).
- Verify all eleven weapon slots, vehicles, crowds, destruction, weather, and
  day/night after any change; watch browser console errors.

## Candidate backlog (ranked loosely; Innovator curates)

### Performance & reliability
- More draw-call batching/instancing for repeated props and debris.
- Throttle distant AI/animation and decal/lighting updates under load.
- Stress-soak traffic, crowds, destruction, storms, and cryo/incendiary fields
  for leak-free cleanup and stable frame budgets.
- Pause/respawn/tab-visibility lifecycle hygiene across all timed effects.

### Visual quality & feedback
- Review weapon viewmodels, muzzle effects, and impact readability via captures.
- Improve damaged-building readability (cracks, openings, rebar, staging).
- Keep night lighting/headlight beams stable and readable in rain.
- Minimap overlay clarity and HUD hierarchy.

### Gameplay & content
- More vehicle types/behaviors, pedestrian reactions, and market interactions.
- New weapons or upgrades with distinct physics and counterplay.
- Districts/interiors/landmarks that make the city feel larger.
- Destruction spectacle: structural collapse sequences, chain reactions,
  persistent aftermath, scoring/feedback.

### Audio & polish
- Impact-specific destruction audio tags and crowd panic blending.
- Title/pause/controls polish, accessibility, settings, save/best score UX.
