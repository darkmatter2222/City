# City Destruction — Progress

## 2026-12-18 — Bootstrap: playable single-file city
- Built `index.html` with an embedded Three.js runtime reused from the supplied design reference, procedural downtown blocks, 100 floor-segmented buildings, sidewalks, street furniture, traffic, pedestrians, first-person controls, HUD/minimap, synthesized audio, M79 arc grenades, sticky grenades, particles, debris, damage and floor collapse.
- Added fixed-step physics, cached static shadows, safe spawn/collision cooldown, and repeatable `tools/capture.cjs` plus `tools/regression.cjs` browser checks.
- Verified both inline scripts with `node --check`. Chromium loaded `index.html` directly with zero console errors. `node tools/regression.cjs` passed launcher fire, sticky fire/detonation, reload, movement, structural destruction and debris assertions.
- Visual verification limitation: the local image reader rejected PNG access and the model could not read PDFs. Captures are in `artifacts/`; a pixel/ASCII preview confirmed a rendered scene and a visible explosion flash rather than a black screen. No claim of direct image inspection is made.
- Next candidates: traffic turns and better crowd behavior; persistent scorch decals and a third weapon.

## 2026-12-18 — Drivable vehicles and vehicle impacts
- Added E enter/exit with a nearby-car prompt, a parked starter coupe, acceleration/reverse, steering, braking, world/building collisions, vehicle damage, explosion ejection, and a speed/vehicle-health HUD. Moving cars now knock pedestrians into ragdolls.
- Verified `node --check`, structure sanity, and the full browser regression, including enter, accelerate, exit, weapons, reload, destruction, and zero console errors. A separate high-speed building-impact test destroyed the car, ejected the player, and produced debris without errors.
- Captured `artifacts/driving.png`; the pixel preview shows the driving view and HUD rather than a black screen. Direct PNG inspection remains unavailable in this environment, so no direct visual claim is made.
- Next candidates: traffic intersection turns; persistent scorch/crater decals; weapon-specific hit markers.

## 2026-12-18 — RPG-7 rocket launcher
- Added a third weapon with a distinct long-barrel viewmodel, 3-round magazine and reserve ammo, key **3**, stronger recoil, synthesized launch sound, low-gravity rocket flight, smoke/flame trail, and a 22 m / 430-power blast.
- Verified syntax and structure plus the full browser regression: rocket selection, ammunition, projectile creation, existing grenades, reload, driving, destruction, and zero console errors. An aimed rocket impact produced 3,160 score and 141 debris bodies.
- Captured `artifacts/rocket-flight.png` and `artifacts/rocket-impact.png`; pixel previews show a rendered scene and changed impact frame. Direct PNG inspection remains unavailable, so no direct visual claim is made.
- Next candidates: persistent scorch/crater decals; weapon-specific hit markers; traffic intersection turns.

## 2026-12-18 — Dynamic rain front and wet city
- Added an automatic rain front plus **N** toggle: 720 camera-following rain streaks, splashes, storm sky, denser fog, wet asphalt, lightning, synthesized rain audio, and a HUD weather label.
- Added traffic impact cooldowns after a soak test exposed repeated intersection collisions chain-destroying idle cars; the 16-second idle test now remains at zero score and full health.
- Verified syntax, structure, manual rain on/off, automatic transition, shader compilation, and the full browser regression with zero console errors. Captured `artifacts/rain.png`; pixel previews show the darker storm frame. Direct PNG inspection remains unavailable and is documented here.
- Next candidates: persistent scorch/crater decals; weapon-specific hit markers; traffic intersection turns.

## 2026-12-18 — User safety boundary: no screen or input control
- The user stopped browser/input automation because it appeared to control screen bounds and the mouse. Removed browser-automation, screenshot, and headless-regression requirements from `goal.md` and replaced them with a permanent prohibition on screen/display manipulation, pointer lock, synthetic mouse/keyboard events, and browser automation affecting the user's environment.
- No game, browser, screen, or input actions were performed after this request. Future verification is passive/static only unless the user explicitly provides a safe non-input method.

## 2026-12-18 — Persistent destruction decals
- Added a 120-mesh bounded decal pool with surface-conforming ground scorch grids, raised crater rims, and wall scorch marks. Wall marks are only placed on surviving structures; owned ground geometries are disposed on eviction. Corrected scaled sign-child transforms that could stretch signs into the street and occlude decals.
- Verified both inline scripts with `node --check`, structure sanity, and Node-only tests for curb conformance, upward triangle winding, bounded eviction, and geometry disposal. No browser/render/input verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: weapon-specific hit markers; traffic intersection turns; additional decal placement on vehicles and curbs.

## 2026-12-18 — Day/night cycle and illuminated city
- Added a 240-second cycle with moving sun/cool moon lighting, procedural stars and moon glow, night fog and road colors, six streetlight pools, emissive windows/signs/vehicle lights, and throttled shadow refreshes. Added **T** to advance three hours and a HUD time/phase/weather readout.
- Verified both inline scripts with `node --check`, structure sanity, the existing decal test, and Node VM tests for cycle transitions, labels, pause behavior, material updates, shadow scheduling, rain, and lightning. No browser/render/input verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: traffic intersection turns; weapon-specific hit markers; stronger crowd panic behavior.

## 2026-12-18 — Lane-following traffic and intersection turns
- Added grid lane waypoints with approach/center phases, weighted straight/left/right turns, smooth steering and speed reduction, short-range yielding, and route resets after collisions, respawns, world boundaries, and player vehicle exits.
- Verified both inline scripts with `node --check`, structure sanity, and Node VM tests for road selection, lane targets, intersection transitions, turns, yielding, resets, and movement. Existing decal and day/night tests also pass. No browser/render/input verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: weapon-specific hit markers; stronger crowd panic behavior; additional vehicle types.

## 2026-12-18 — Reactive crowds and positional panic audio
- Added gunfire-triggered crowd panic, explosion ragdolls through a shared alert path, obstacle-aware fleeing with crowd separation, faster panic animation, and distance-attenuated stereo synthesized screams. Added panic/ragdoll inspection counters.
- Verified both inline scripts with `node --check`, structure sanity, and Node VM tests for gunfire alerts, explosion ragdolls, fleeing movement, panic recovery, and scream creation. Existing decal, day/night, and traffic tests also pass. No browser/render/input verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: weapon-specific hit markers; additional vehicle types; pedestrian ragdoll collisions.

## 2026-12-18 — Weapon-specific hit feedback
- Added a crosshair hitmarker with amber launcher, green sticky, and red rocket feedback, plus a short pulse timeout. Markers are triggered only by actual building, vehicle, or pedestrian damage from player projectiles; misses and environmental chain blasts do not trigger them. Added hitmarker inspection state and affected-pedestrian counts.
- Verified both inline scripts with `node --check`, structure sanity, and Node VM tests for weapon colors, timeout behavior, and crowd hit counts. Existing decal, day/night, traffic, and crowd tests also pass. No browser/render/input verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: additional vehicle types; pedestrian ragdoll collisions; damage-number feedback.

## 2026-12-18 — Six distinct vehicle classes
- Added sedan, coupe, compact, city bus, cargo truck, and sport variants with class-specific procedural bodies, wheels, lights, dimensions, mass, health, acceleration, steering, cruise speed, and top speed. Traffic now cycles through every class and the starter vehicle is explicitly a coupe.
- Wired class specs into drivable physics, traffic steering, respawns, building and vehicle collisions, pedestrian/player hits, projectile attachment, explosion falloff, exit clearance, debris size, and vehicle-scaled HUD health. Added oriented vehicle hitboxes and mass-weighted collision response.
- Verified both inline scripts with `node --check`, structure sanity, and Node VM tests for all six models/specs, oriented hitboxes, handling/respawn wiring, plus existing decal, day/night, traffic, crowd, and hitmarker tests. No browser/render/input verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: vehicle-specific engine audio; pedestrian ragdoll collisions; damage-number feedback.

## 2026-12-18 — ARC-9 piercing railgun
- Added a fourth weapon with a coil-glowing viewmodel, **4** selection, ammunition/reload support, strong recoil, synthesized charge/impact audio, cyan hitmarker, and a short additive beam with light, sparks, dust, and screen shake.
- Implemented hitscan ray intersection against buildings, vehicles, and pedestrians: the shot pierces targets before the first building, deals class/mass-scaled vehicle damage, ragdolls pedestrians, damages and cracks structures, and leaves wall scorch marks. Added bounded beam cleanup and inspection state.
- Verified both inline scripts with `node --check`, structure sanity, and Node VM tests for ray intersections, piercing damage, hitmarkers, beam creation/cleanup, and HUD wiring. All existing decal, day/night, traffic, crowd, feedback, and vehicle tests pass. No browser/render/input verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: vehicle-specific engine audio; pedestrian ragdoll collisions; cluster munitions.

## 2026-12-18 — Central park district
- Replaced the central four-building block with a landscaped park: grass and cross paths, a tiered fountain with water jets, eight trees, four benches, flower beds, and two night lamps. Existing sidewalk trees and street furniture remain around the district.
- Added physical colliders for the fountain, tree trunks, and benches so player, vehicle, debris, and projectile paths interact with the park. Park props are explicitly excluded from building-damage paths, preventing invalid owner/floor access during explosions or railgun shots.
- Verified both inline scripts with `node --check`, structure sanity, and a Node VM park-construction test covering props, colliders, central-block replacement, and damage guards. All existing decal, day/night, traffic, crowd, feedback, vehicle, and railgun tests pass. No browser/render/input verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: vehicle-specific engine audio; pedestrian ragdoll collisions; cluster munitions.

## 2026-12-18 — Cluster munitions
- Added weapon **5** with a canister viewmodel, two-round magazine and reserve ammo, distinct launch/split audio, recoil, HUD slot, and orange hit feedback. Cluster shells use the existing rocket flight/trail path but split instead of exploding on impact or timeout.
- Each shell releases ten independent bomblets with radial momentum and gravity (reduced count under heavy projectile load). Bomblets collide with ground, buildings, park props, and vehicles, then use the shared explosion path for small area damage, crowd panic, destruction, decals, and player hitmarkers. Added bomblet inspection counts.
- Verified both inline scripts with `node --check`, structure sanity, and Node VM tests for shell splitting, bomblet damage, rocket impact regression, and HUD wiring. All existing decal, day/night, traffic, crowd, feedback, vehicle, railgun, and park tests pass. No browser/render/input verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: vehicle-specific engine audio; pedestrian ragdoll collisions; damage-number feedback.

## 2026-12-18 — Positional vehicle engine audio
- Added a self-contained synthesized engine voice for every vehicle: sawtooth oscillator, low-pass filter, gain, and optional stereo panner. Pitch and filter cutoff respond to speed and vehicle class, with an extra lift for the drivable vehicle.
- Engines attenuate with distance, pan relative to camera yaw, mute for destroyed vehicles and while paused, and resume on respawn. Audio initializes with the existing user-started Web Audio context and updates on a throttled frame path; added engine voice inspection count.
- Verified both inline scripts with `node --check`, structure sanity, and a mocked Web Audio Node test for voice creation, idempotence, pitch, distance, camera-relative pan, death/pause muting, and wiring. All existing decal, day/night, traffic, crowd, feedback, vehicle, railgun, park, and cluster tests pass. No browser/render/input verification was performed under the safety boundary, so no direct audio or visual claim is made.
- Next candidates: pedestrian ragdoll collisions; damage-number feedback; best-score persistence.

## 2026-12-18 — Physical pedestrian ragdolls
- Replaced the ground-only ragdoll fall with a sphere-vs-world solver covering buildings and park obstacles, including inside-box recovery, contact normals, restitution, friction, and angular damping.
- Added oriented vehicle impacts with momentum transfer, upward knockback, rotational impulse, and a short per-pedestrian cooldown. Ground contact now bounces and settles naturally; added aggregate ragdoll collision inspection state.
- Verified both inline scripts with `node --check`, structure sanity, and Node VM tests for wall bounce, ground restitution, vehicle impact, and wiring. All existing decal, day/night, traffic, crowd, feedback, vehicle, railgun, park, cluster, and engine-audio tests pass. No browser/render/input verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: damage-number feedback; best-score persistence; debris-to-pedestrian collisions.

## 2026-12-18 — Debris-to-pedestrian physics
- Added fast-debris contact tests against pedestrians, including walking-to-ragdoll transitions, momentum transfer, upward knockback, rotational impulse, debris bounce/damping, and scoring for new ragdolls.
- Added per-pedestrian debris cooldowns and slow-contact handling to prevent repeated overlap impulses. Existing ragdolls receive additional debris impulses, and aggregate debris-hit inspection state was added.
- Verified both inline scripts with `node --check`, structure sanity, and Node VM tests for momentum transfer, ragdoll creation, cooldown suppression, existing-ragdoll impulses, slow contacts, and wiring. All existing decal, day/night, traffic, crowd, feedback, vehicle, railgun, park, cluster, engine-audio, and ragdoll tests pass. No browser/render/input verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: damage-number feedback; best-score persistence; debris-to-debris collisions.

## 2026-12-18 — Floating damage numbers
- Added a bounded 28-label HUD pool with weapon-colored numbers, world-to-screen projection, rising motion, scaling, fading, and round-robin reuse. Added active-number inspection state.
- Connected numbers to actual player-weapon damage on buildings, vehicles, and pedestrians through explosions and the railgun. Environmental chain blasts with no player source do not create numbers; crowd alerts now support an optional hit callback.
- Verified both inline scripts with `node --check`, structure sanity, and Node VM tests for pool bounds, colors, projection, fading, null-source suppression, and damage wiring. All existing decal, day/night, traffic, crowd, feedback, vehicle, railgun, park, cluster, engine-audio, ragdoll, and debris-people tests pass. No browser/render/input verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: best-score persistence; debris-to-debris collisions; slow-motion multi-kill feedback.

## 2026-12-18 — Debris-to-debris rigid-body contacts
- Added mass-weighted sphere collision response for debris with penetration correction, restitution, friction, angular response, and a spatial-hash broadphase instead of an all-pairs loop. Collapsing buildings now produce debris that exchanges momentum with nearby fragments.
- Spawned debris carries volume-based mass; the collision pass runs after world and pedestrian integration and exposes a cumulative collision-contact inspection counter.
- Verified both inline scripts with `node --check`, structure sanity, and Node VM tests for impulses, mass weighting, separating contacts, coincident bodies, friction/spin, cross-cell broadphase, and wiring. All existing decal, day/night, traffic, crowd, feedback, vehicle, railgun, park, cluster, engine-audio, ragdoll, debris-people, and damage-feedback tests pass. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: best-score persistence; slow-motion multi-kill feedback; debris sleep and performance LOD.

## 2026-12-18 — Multi-kill slow motion
- Added a three-ragdoll player-weapon combo with a 2.6-second real-time window, retrigger guard, synthesized stinger, screen shake, cinematic letterbox overlay, and multi-kill banner. Simulation steps run at 28% speed for 1.35 real seconds while HUD/map timing remains real-time.
- Connected combos to actual explosion and railgun ragdoll transitions through a dedicated crowd callback; gunfire panic and environmental chain blasts without a player source do not count. Added time-scale, combo, and multi-kill inspection state.
- Verified both inline scripts with `node --check`, structure sanity, and Node VM tests for combo thresholds, real-time expiry, retrigger suppression, time scaling, HUD state, crowd callbacks, and wiring. All existing static regression tests pass. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: best-score persistence; debris sleep and performance LOD; vehicle crash and part-tear feedback.

## 2026-12-18 — Persistent best-score records
- Added a versioned `localStorage` personal-best record with safe `file://` exception handling, session fallback, one-time new-record notification, throttled autosaves, and page-exit flushing. The start screen and HUD now show the saved best score, with inspection state for the record and storage availability.
- Verified both inline scripts with `node --check`, structure sanity, and Node VM tests for loading, invalid values, announcement count, throttled writes, exit flushing, reload restoration, and denied-storage fallback. All existing static regression tests pass. No browser/render/input/storage verification was performed under the safety boundary, so no direct visual or persistence claim beyond the mocked tests is made.
- Next candidates: debris sleep and performance LOD; vehicle crash and part-tear feedback; additional district signage and landmarks.

## 2026-12-18 — Flamethrower weapon
- Added weapon **6** with a tank/nozzle viewmodel, 80-round magazine and 240 reserve, sustained fire, reload support, synthesized flame audio, orange hitmarkers/damage numbers, and HUD slot/key binding. Its 15 m cone damages buildings, vehicles, and pedestrians with occlusion, exposure-based ragdolls, scoring, and multi-kill slow-motion integration.
- Added bounded procedural flame/smoke particles and a reusable decaying point light, plus flame activity/damage inspection state. Verified both inline scripts with `node --check`, structure sanity, and Node VM tests for cone hits, building occlusion, vehicle damage/explosion, pedestrian ragdolls, particles, light decay, feedback colors, and wiring. All existing static regression tests pass. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: debris sleep and performance LOD; vehicle crash and part-tear feedback; additional district signage and landmarks.

## 2026-12-18 — Physical vehicle wreckage
- Vehicle explosions now clone the actual procedural car body into a tumbling wheel-less shell, detach all four wheel meshes with world transforms, and tear off hood/door panels. Parts use the existing debris gravity, world/debris collisions, pedestrian impacts, spin, mass, lifetime, and 360-body cap; remaining generic fragments reuse the car paint and were reduced to keep the pool bounded.
- Added wreck-part inspection state and preserved the original car respawn/ejection flow. Verified both inline scripts with `node --check`, structure sanity, and a mocked Three.js VM test for body cloning, wheel detachment, panels, metadata, pool eviction, and explosion wiring. All existing static regression tests pass. No browser/render/input verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: debris sleep and performance LOD; additional district signage and landmarks; crash-impact damage tuning.

## 2026-12-18 — Landmark towers and neon districts
- Replaced four inner-block buildings with taller destructible landmark towers at deterministic sites around the central park. Added attached vertical neon signs, side signs, rooftop billboards, antennas, and emissive beacons; inverse-scaled attachments preserve real-world dimensions under scaled floor meshes and disappear with the top floor.
- Landmarks reuse the normal floor health, colliders, collapse scheduling, and damage paths. Sign and beacon materials join the existing day/night emissive updates, and landmark count is available through inspection state.
- Verified both inline scripts with `node --check`, structure sanity, and Node VM tests for site selection, emissive registration, attachment scale/position, and generation wiring. All existing static regression tests pass. No browser/render/input verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: debris sleep and performance LOD; crash-impact damage tuning; additional district signage and skyline variation.

## 2026-12-18 — Shared vehicle crash response
- Added a shared speed-sensitive impact path for traffic, drivable cars, building and world-boundary hits, and car-to-car contacts. Impacts now scale damage by speed, mass, and driving role with a bounded cap, use separate contact cooldowns, and emit sparks, smoke, throttled audio, and screen shake; respawns reset impact cooldowns and inspection state exposes impact counts.
- Verified both inline scripts with `node --check`, HTML structure sanity, and all 20 Node static regression tests, including damage caps, mass scaling, cooldown suppression, relative velocity, effects, and collision wiring. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: debris sleep and performance LOD; additional district signage and skyline variation; more varied crash audio.

## 2026-12-18 — Debris sleep, distance LOD and steering correction
- Added grounded sleep timers that zero residual linear/angular motion and skip integration for settled fragments. Explosions now apply radial impulses and wake nearby debris, while debris contacts wake sleeping bodies and fully sleeping piles skip collision broadphase work.
- Added distance-based render and shadow LOD for debris and wreckage, plus sleeping/hidden inspection counters. Corrected drivable steering so **A steers left and D steers right**; traffic and on-foot controls are unchanged.
- Verified both inline scripts with `node --check`, HTML structure sanity, and all 21 Node static regression tests, including sleep integration, blast waking, LOD transitions, existing debris/wreck physics, and steering wiring. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: additional district signage and skyline variation; more varied crash audio; debris object pooling.

## 2026-12-18 — District identities and skyline variation
- Added five district profiles—Downtown, Neon Market, Financial Row, Ironworks, and Skyline Heights—with distinct height, floor-height, footprint, facade, and setback ranges. Added procedural district wayfinding signs, rooftop crowns, market billboards, industrial vents, and a few downtown roof signs; attachments reuse the destructible top-floor transform path.
- Made the HUD district label and minimap building colors follow the player’s current district. Added district and wayfinding-count inspection state while preserving landmark behavior.
- Verified both inline scripts with `node --check`, HTML structure sanity, and all 22 Node static regression tests, including district profiles, sign creation, rooftop attachments, landmark preservation, and HUD/minimap wiring. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: more varied crash audio; debris object pooling; district-specific street lighting.

## 2026-12-18 — District-specific street lighting
- Street and park lamps now register their positions and district colors. Bulbs use district-tinted emissive materials, while the existing six-light budget is reassigned to the nearest lamps around the camera for colored night pools without adding more dynamic lights.
- Lighting refreshes are throttled during normal frames but immediate on time advances; rain reduces the colored light intensity, and the original fallback remains when no lamp registry or camera is available.
- Verified both inline scripts with `node --check`, HTML structure sanity, and all 23 Node static regression tests, including nearest-lamp assignment, colors, rain intensity, bounded lights, fallback behavior, and existing day/night regressions. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: more varied crash audio; debris object pooling; district interiors and lobby lighting.

## 2026-12-18 — Positional vehicle crash audio
- Replaced the generic crash hit with layered synthesized noise and tonal impacts. Speed, mass, and vehicle class now affect filtering, pitch, duration, and volume, with distance attenuation, camera-relative stereo panning, and the existing impact cooldown. Added crash-sound inspection state.
- Verified both inline scripts with `node --check`, HTML structure sanity, and all 24 Node static regression tests, including mocked Web Audio panning, attenuation, heavy-vehicle layers, cooldowns, and impact wiring. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: debris object pooling; district interiors and lobby lighting; additional weapon switch UI.

## 2026-12-18 — Hold-Q weapon wheel
- Added a single-file radial weapon selector with six live ammo readouts, current-equipment markers, mouse-direction highlighting, and **1–6** selection while open. Hold **Q** to open, release to equip, or pause to cancel; firing and wheel clicks are suppressed while selecting. Added wheel state to inspection and updated the controls guide.
- Verified both inline scripts with `node --check`, HTML structure sanity, and all 25 Node static regression tests, including opening, mouse selection, number selection, equip-on-release, pause cancellation, firing guards, and existing weapon regressions. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: debris object pooling; district interiors and lobby lighting; weapon-specific switch animation.

## 2026-12-18 — Remove dark crater-ring artifacts
- Removed the dark `TorusGeometry` crater rims that could render as ugly donut-like shapes. Explosions now leave only the existing flat, surface-conforming scorch decal, with bounded cleanup and disposal intact.
- Verified both inline scripts with `node --check`, HTML structure sanity, and all 25 Node static regression tests, including a new one-flat-decal/no-torus regression. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: debris object pooling; district interiors and lobby lighting; weapon-specific switch animation.

## 2026-12-18 — Remove floating brown scorch disks
- Removed the wall-mounted scorch planes and their explosion/railgun call sites—the remaining brown radial disks with black streaks. Ground scorch decals remain, and crack decals now track their building floor and are disposed on collapse so no wall marks are orphaned.
- Verified both inline scripts with `node --check`, HTML structure sanity, and all 26 Node static regression tests, including no-wall-disk, destroyed-floor cleanup, persistence, ownership, and resource-disposal checks. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual claim is made.
- Next candidates: debris object pooling; district interiors and lobby lighting; weapon-specific switch animation.

## 2026-12-18 — Debris object pooling
- Added bounded reuse for simple `unitBox` debris bodies and meshes across spawning, expiry, cap eviction, and wreck creation. Reused bodies reset transforms, motion, sleep, LOD, shadow, and metadata; complex wreck groups and non-box meshes are never pooled. Added pooled-count inspection state.
- Verified both inline scripts with `node --check`, HTML structure sanity, and all 27 Node static regression tests, including reuse/reset, wreck exclusion, pool and active capacities, sleeping/awake expiry, and existing physics/wreck/LOD regressions. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or measured-performance claim is made.
- Next candidates: district interiors and lobby lighting; weapon-specific switch animation; additional vehicle types.

## 2026-12-18 — Correct giant rooftop tank artifacts
- Corrected rooftop water-tank and antenna attachments to inverse-scale their transforms against the scaled building floor. Tanks and antennas now retain real-world dimensions and roof-mounted positions instead of becoming giant brown sky objects with dark supports.
- The supplied clipboard image could not be read because this model does not support image input. Verification was passive/static only: both inline scripts passed `node --check`, HTML structure passed, and all 28 Node static regression tests passed, including the new rooftop scale/position test. No browser, render, input, or audio verification was performed, so no direct visual claim is made.
- Next candidates: district interiors and lobby lighting; weapon-specific switch animation; additional vehicle types.

## 2026-12-18 — Weapon equip transitions
- Added a 0.42-second smooth raise/tilt transition for all six viewmodels while preserving each model’s authored rest pose. Number keys and the hold-Q wheel share the transition; firing and reloading are locked during equip, rapid switches restart cleanly, and vehicle transitions cancel stale poses. Added switch progress to the inspection API.
- Verified both inline scripts with `node --check`, HTML structure sanity, and all 29 Node static regression tests, including transition math, per-weapon rest poses, input locks, rapid switching, reload completion, wheel compatibility, and vehicle reset wiring. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: district interiors and lobby lighting; additional vehicle types; sticky-grenade chain explosions.

## 2026-12-18 — Sticky-grenade chain reactions
- Upgraded the previous unattached-only trigger into a bounded chain system: attached and free sticky grenades link within blast range, propagate with 0.12-second delays and green spark cues, and stop at six levels without duplicate links. Manual **G** now detonates the nearest grenade first and staggers the rest so chains are visible; inspection exposes active links and cumulative link/blast counts.
- Verified both inline scripts with `node --check`, HTML structure sanity, and all 30 Node static regression tests, including a real scheduler/projectile-loop three-stage chain, attached/free links, caps, manual stagger, counters, and existing cluster/weapon regressions. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: district interiors and lobby lighting; additional vehicle types; facade resolution pass.

## 2026-12-18 — High-resolution facade and window lighting pass
- Replaced five 256×128 facades with fifteen 512×256 procedural variants across brick, concrete, and glass styles. Added mortar and panel seams, framed reflective windows, mullions, sills, balcony detailing, and grime; building floors now select among three variants per material style.
- Split color and emissive textures so night lighting uses window-only emissive maps instead of making the entire facade glow. Verified both inline scripts with `node --check`, HTML structure sanity, and all 31 Node static regression tests, including canvas-mocked variant dimensions, separate emissive passes, material settings, and floor wiring. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: district interiors and lobby lighting; additional vehicle types; crowd density and walk-cycle pass.

## 2026-12-18 — Phoenix Samurai laser rifle integration
- Upgraded weapon **4** into the supplied Phoenix Samurai design: detailed procedural stock, hollow rotor, perforated sleeve, guides, hands, brushed metals, environment lighting, emissive vents, sprites, and axial beam hierarchy. Added the reference’s five embedded PCM cues with synchronized rise/slide/focus/beam/pulse timing.
- Added **LMB pulse** fire and **hold-RMB overcharge** with the reference 3.3 s buildup, 0.1 s pullback, 1.3 s final charge, 0.171 s beam, recoil/settle, heat/cooling lockout, charged piercing damage, cyan world lights, and a charge/heat HUD meter. Early release cancels without spending ammo; switching or pausing cancels cleanly.
- Queued follow-up: eliminated players and pedestrians need automatic respawn, and ragdoll contacts need grounded, non-slanted settling instead of remaining eliminated or sliding sideways.
- Verified both inline scripts with `node --check`, HTML structure, exact reference PCM payload equality, mocked model construction/audio decoding, the complete charge/cancel sequence, ray intersections, piercing damage, beam cleanup, and all 32 Node static regressions. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: respawn and grounded ragdoll correction; debris sleep and performance LOD; vehicle crash and part-tear feedback.

## 2026-12-18 — Player/NPC respawns and grounded ragdolls
- Added timed player elimination and respawn with full health, position, velocity, view, and input reset plus a HUD countdown. Eliminated pedestrians now respawn automatically after 5–8 seconds from every ragdoll source, restoring health, walking state, animation, panic, velocity, and rotation at a safe spawn point.
- Rebuilt ragdoll contacts around the rotated body center and oriented bounds instead of clamping the feet origin. Bodies retain blast/wall/vehicle momentum, land without sinking or floating, damp to a flat resting pose, and then respawn; debris uses the corrected body center.
- Verified both inline scripts with `node --check`, HTML structure sanity, and all 35 Node static regressions, including player/NPC timers and resets, wall/vehicle response, oriented ground contact, flat settling, and an actual embedded-Three.js VM run. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: district interiors and lobby lighting; additional vehicle types; crowd density and walk-cycle pass.

## 2026-12-18 — Accessible lobby interiors
- Added ground-floor lobbies throughout the city with real door openings, framed entrances, interior floor/ceiling surfaces, reception desks, benches, planters, signage, and emissive ceiling panels. A bounded eight-light pool follows the nearest active lobbies instead of allocating a dynamic light per building.
- Linked lobby walls and props to the existing ground-floor health and collapse path. The old solid ground-floor collider is disabled, weapons can breach interior walls, explosions damage a shared floor only once per blast, and destruction hides the lobby and disables all of its colliders and lights.
- Verified both inline scripts with `node --check`, HTML structure sanity, and all 37 Node static regressions. The full inline game also initialized in an actual-Three.js mocked-DOM/WebGL VM with 96 buildings and 29 lobbies, then executed update frames without spontaneous destruction. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: additional vehicle types; crowd density and walk-cycle pass; multi-floor interior exploration.

## 2026-12-18 — Populated articulated crowds
- Increased the city from roughly 30 to 100 pedestrians, distributed four per block on separate outer-sidewalk lanes. Added shared skin, clothing, hair and shoe palettes, varied height/build/stride, hair, noses, hands and shoes, plus hip/knee/shoulder/elbow articulation with blended gait, body bob, idle settling and smooth turns.
- Added reciprocal crowd separation, collider-aware sliding and stuck recovery, panic integration, smoothed curb transitions, and proportion-aware ragdoll bounds. Respawns now reset every joint and upper-body pose.
- Verified both inline scripts with `node --check`, HTML structure, and all 38 Node static regressions, including new crowd behavior tests. Repeated actual-Three.js VM runs initialized 96 buildings, 29 lobbies and 100 pedestrians, executed steering/update frames with all 100 walking in the checked run, and produced zero spontaneous floor destruction. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: additional vehicle types; multi-floor interior exploration; weather and crowd LOD/performance pass.

## 2026-12-18 — Taxi, police and armored traffic
- Expanded the vehicle roster from six to nine with procedural CITY TAXI (yellow paint and glowing roof sign), POLICE CRUISER (black/white livery and animated red/blue light bar), and ARMORED VAN (reinforced panels, larger wheels, 220 health and 2.4 mass). The new specs flow through traffic rotation, heavy-turn weighting, driving, collisions, damage, wreck and respawn paths.
- Verified both inline scripts with `node --check`, HTML structure, and all 38 Node static regressions, including the expanded nine-model roster. Repeated actual-Three.js VM runs confirmed the new classes spawn in traffic, police emergency-light intensities change during updates, 100 pedestrians remain active, and no floors are spontaneously destroyed. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: multi-floor interior exploration; weather and crowd LOD/performance pass; vehicle handling and audio pass.

## 2026-12-18 — Dynamic storm fronts and wet streets
- Expanded weather from binary rain to smooth intensity transitions with wind-driven streaks, 54 instanced reflective procedural puddles with ripple textures, pooled impact rings, wet asphalt response, and synchronized fog, ground and sky fading.
- Added sky and point-light lightning flashes plus delayed thunder scheduling. Rain audio gain follows storm intensity, and the inspection API now exposes rain intensity, lightning, puddles and active splashes.
- Verified both inline scripts with `node --check`, HTML structure, and all 38 Node static regressions. Repeated actual-Three.js VM runs exercised rain fade-in/out, puddle and ripple visibility, lightning uniforms/light, and exactly two delayed thunder cues with mocked audio while preserving 100 active pedestrians and zero spontaneous floor destruction. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: multi-floor interior exploration; crowd LOD/performance pass; vehicle handling and audio pass.

## 2026-12-18 — Drivable handling and engine harmonics
- Added momentum-preserving lateral slip, speed-sensitive A/D steering, handbrake grip loss, suspension pitch/roll, articulated wheel spin/steering, a bounded 384-mark skid pool and tire smoke. Traffic shares wheel, suspension and RPM presentation without changing its route logic; collision impact speed now includes lateral drift.
- Added a second positional engine harmonic with RPM-driven pitch, filter and gain response, plus inspection state for slip, RPM, suspension and skid capacity. Enter/exit and respawn reset the new motion state.
- Verified both inline scripts with `node --check`, HTML structure, all 38 Node static regressions, and repeated actual-Three.js VM runs covering acceleration, high-speed slip, skid/smoke, pool bounds, traffic RPM, enter/exit and respawn. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: multi-floor interior exploration; vehicle damage and teardown pass; crowd/weather LOD performance pass.

## 2026-12-18 — Vehicle teardown and burning wrecks
- Fixed wreck extraction for articulated wheel pivots and preserved vehicle paint/trim materials. Explosions now detach four wheels and five recognizable panels, recenter the body shell for tumbling, and use part-specific ground contact offsets.
- Added bounded burning-wreck lights with flicker, smoke and spark emission; removing a wreck body also cleans up its fire. Debris pooling resets the new contact metadata.
- Verified both inline scripts with `node --check`, HTML structure, all 38 Node static regressions, and repeated actual-Three.js VM runs covering articulated wheel/panel teardown, fire cleanup, finite debris physics, handling and lifecycle. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: multi-floor interior exploration; crowd/weather LOD performance pass; destruction sound-design pass.

## 2026-12-18 — Positional destruction sound design
- Added a bounded 16-voice synthesized audio system for building impacts, floor collapses and explosions, with distance attenuation, stereo placement, filtered noise and low-frequency rumble layers.
- Wired damage, collapse and explosion events plus frame-based voice cleanup; the inspection API now exposes destruction sound and active-voice counts.
- Verified both inline scripts with `node --check`, HTML structure, all 39 Node static regressions, and repeated actual-Three.js VM runs including a mocked-WebAudio floor-collapse voice creation/expiry check. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: multi-floor interior exploration; crowd/weather LOD performance pass; weapon viewmodel polish pass.

## 2026-12-18 — Explorable upper-floor atriums
- Added deterministic exterior fire-escape stairs, landings and railings, plus second-floor lobby conversion for eligible buildings. Height-aware player support makes the stairs and upper floors traversable without teleporting the player at street level.
- Added collapse cleanup for stair meshes and support surfaces, plus inspection counts for interior accesses and active supports.
- Verified both inline scripts with `node --check`, HTML structure, all 39 Node static regressions, and repeated actual-Three.js VM runs covering generation, stair/upper-floor support, standing, collapse cleanup and existing game systems. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: crowd/weather LOD performance pass; weapon viewmodel polish pass; additional interior props and signage.

## 2026-12-18 — Crowd LOD and adaptive weather quality
- Nearby pedestrians retain articulated bodies; mid-distance pedestrians use a colored humanoid InstancedMesh with full ragdoll orientation, and pedestrians beyond 145 meters are culled while AI and ragdoll physics continue. Respawn visibility and hidden articulation are handled explicitly.
- Frame-time adaptive quality with cooldown now scales detailed-crowd range, rain streaks and draw range, puddle instances and splash frequency. The inspection API exposes live LOD and quality counters.
- Verified both inline scripts with `node --check`, HTML structure, all 40 Node static regressions, and actual-Three.js VM checks covering exact LOD counts, hidden-pedestrian AI, ragdoll proxies, respawns, adaptive rain and existing systems. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: weapon viewmodel polish pass; additional interior props and signage; destruction crater and collapse polish.

## 2026-12-19 — Detailed weapon viewmodels and animation
- Rebuilt the five non-Samurai first-person assemblies with layered metal trim, barrel ribs, sights, grips, fingers, rocket warhead, cluster chambers, flamethrower tanks/hoses, and sticky-grenade hardware while preserving the Phoenix rig.
- Added look sway, recoil posing, reload-driven drum/grenade/valve motion, weapon-switch flash isolation, and procedural muzzle sprites/lights. Inspection now exposes viewmodel shot, flash, reload, and sway state.
- Verified both inline scripts with `node --check`, HTML structure, all 40 Node static regressions, and actual-Three.js VM checks covering every detailed assembly, muzzle feedback, sticky throw, cluster reload, flamethrower animation, and existing systems. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: additional interior props and signage; destruction crater and collapse polish; weapon-specific synthesized sound design.

## 2026-12-19 — Furnished lobbies and interior wayfinding
- Added lounge seating, a coffee table, reception monitor and desk accessories, a rug, planter, interior directory, welcome and floor-exit signs, plus ceiling fixtures feeding the pooled lobby lights on ground and upper floors.
- Added furniture colliders and explicit prop/sign cleanup with geometry and unique-material disposal on collapse. Inspection now reports actual lobby count separately from practical lamp count, prop count and sign count.
- Verified both inline scripts with `node --check`, HTML structure, all 40 Node static regressions, and actual-Three.js VM checks covering furnishing generation, furniture colliders, upper-floor traversal support, collapse cleanup and existing systems. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: progressive collapse feedback; weapon-specific synthesized sound design; additional district signage.

## 2026-12-19 — Progressive structural collapse feedback
- Replaced instant lethal-floor deletion with a queued failure sequence: floors sag and tilt, emit three debris/dust/audio bursts, and only then collapse. Cascades now queue the next active floor instead of deleting the whole stack at once.
- Added duplicate-collapse protection, warning acceleration from repeated damage, lobby pose tracking, shadow refresh, transform/collider cleanup, and inspection counters for warnings, bursts, collapses, pending floors and sagging floors.
- Verified both inline scripts with `node --check`, HTML structure, all 41 Node static regressions, and actual-Three.js VM checks covering warning poses, repeated effects, sequential collapse, lobby cleanup and existing systems. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: weapon-specific synthesized sound design; additional district signage; destruction crater polish.

## 2026-12-19 — District gateway wayfinding
- Added a gateway assembly to every city block with twin poles, a crossbar/backplate, richer district and sector signage, directional panels, glowing bulbs, and pooled night lighting.
- Shared directional and glow materials plus sign geometries within each district to control overhead, and added subtle pulse/night-intensity animation with inspection counters.
- Verified both inline scripts with `node --check`, HTML structure, all 41 Node static regressions, and actual-Three.js VM checks covering 25 gateways, shared caches, day/night response and existing systems. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: weapon-specific synthesized sound design; destruction crater polish; additional interior props.

## 2026-12-19 — Weapon-specific synthesized audio
- Added distinct layered oscillator/noise recipes for the grenade launcher, sticky grenades, rocket launcher, railgun, cluster munitions and flamethrower, plus switch, reload, ready, empty, detonate and split cues. The Samurai PCM audio path remains separate.
- Added a bounded 24-voice pool with scheduled envelopes, expiry and full node disconnection, wired weapon events and inspection counters for audio events, active voices and the last cue.
- Verified both inline scripts with `node --check`, HTML structure, all 42 Node static regressions, mocked-WebAudio signature/bounds/expiry checks and actual-Three.js VM initialization. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: destruction crater polish; additional interior props; vehicle handling feel.

## 2026-12-19 — Crater aftermath and edge debris
- Upgraded persistent explosion decals to a 512px radial ash texture with irregular rim patches, dense soot and jagged crack networks while retaining one surface-conforming mesh per blast and the bounded 120-decal pool.
- Added up to ten physics-driven fragments per explosion at the blast edge using the existing debris integrator and pooling, plus a scatter inspection counter.
- Verified both inline scripts with `node --check`, HTML structure, all 42 Node static regressions, decal constraints/cleanup, and an actual-Three.js VM explosion that creates both the decal and edge fragments. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: additional interior props; vehicle handling feel; crowd panic polish.

## 2026-12-19 — Coordinated crowd panic
- Added persistent tangent-biased evacuation directions, obstacle escape steering, and traffic near-miss avoidance with cooldowns and an inspection total.
- Collapse events now alert nearby pedestrians: close victims ragdoll while outer victims flee faster; respawns clear transient panic and steering state.
- Verified both inline scripts with `node --check`, HTML structure, all 42 Node static regressions, and actual-Three.js VM initialization, destruction, and collapse-panic checks. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: additional interior props; vehicle handling feel; panic audio polish.

## 2026-12-19 — Automatic drivetrain and driving feel
- Added a five-speed automatic transmission with launch response, shift hysteresis, RPM/gear feedback, brake-before-reverse, reverse speed limits and handbrake deceleration.
- Smoothed steering input while retaining momentum slip, suspension, skid marks and collision response; the driving HUD now shows gear and updated controls, with inspection counters.
- Verified both inline scripts with `node --check`, HTML structure, all 43 Node static regressions, focused drivetrain tests and actual-Three.js VM launch, gear, HUD, brake, reverse, handbrake and respawn checks. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: additional interior props; panic audio polish; weather fog and cloud variation.

## 2026-12-19 — Procedural cloud atmosphere
- Added animated four-octave procedural cloud layers to the existing sky shader, with subtle clear-sky drift and dense dark rain fronts.
- Cloud coverage now drives fog near/far visibility alongside day/night and rain, with synchronized uniforms and inspection state for cloud cover, darkness, time and fog distances.
- Verified both inline scripts with `node --check`, HTML structure, all 44 Node static regressions, focused atmosphere tests and actual-Three.js VM rain/clear transitions. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: additional interior props; panic audio polish; interior signage and prop variety.

## 2026-12-19 — Destructible lobby amenities
- Added ground-floor vending machines, coffee kiosks, lift doors, chairs and bins with shared procedural signage, real colliders and active prop tracking.
- Explosions now damage and destroy amenities into physics debris, dust and impact audio; individual destruction and floor collapse clean up meshes, colliders and inspection state.
- Verified both inline scripts with `node --check`, HTML structure, all 44 Node static regressions, and actual-Three.js VM amenity generation, explosion destruction, debris and collapse cleanup. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: panic audio polish; interior signage and prop variety; bloom/post-processing.

## 2026-12-19 — Bounded positional pedestrian screams
- Replaced unbounded pedestrian scream oscillators with a 12-voice pool using layered sawtooth/triangle voices, camera-yaw stereo panning, oldest-voice stealing and frame-based expiry/disconnection.
- Added scream event and active-voice inspection counters while preserving coordinated panic, ragdoll and pedestrian behavior.
- Verified both inline scripts with `node --check`, HTML structure, all 44 Node static regressions, focused scream-pool expiry/stealing checks and actual-Three.js full-game VM initialization. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: positional audio for more city events; interior signage and prop variety; bloom/post-processing.

## 2026-12-19 — Swept vehicle–pedestrian impacts
- Replaced duplicate point-hit ragdoll impulses with shared swept local-space collision detection for traffic and drivable vehicles, including lateral drift, mass/speed-aware momentum, bounded launch velocity and proper ragdoll initialization.
- Added dust, positional crash audio, player-driven damage/hitmarker/multi-kill feedback, speed bonuses and inspection counters; fixed traffic forward-vector mutation during player impacts.
- Verified both inline scripts with `node --check`, HTML structure, all 45 Node static regressions, real-Three.js swept/momentum/drift/duplicate/upper-floor/ragdoll tests and full-game VM initialization. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: functional traffic signals; interior prop variety; bloom/post-processing.

## 2026-12-19 — Functional traffic signals
- Replaced static red/green bulbs with 12 two-sided three-lamp signal heads, independent axis phases, 16-second green/amber/red cycles and emissive transitions.
- Traffic now brakes and waits for red/amber approaches, releases on green, clears intersections already entered, and exposes signal phase, revision and waiting inspection state.
- Verified both inline scripts with `node --check`, HTML structure, all 46 Node static regressions, focused phase/steering tests and actual-Three.js full-game generation and initialization. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: interior prop variety; bloom/post-processing; pedestrian crossing behavior.

## 2026-12-19 — Signal-aware pedestrian crossings
- Added 24 crosswalk routes across six signaled intersections, reusing existing pedestrians with four axis-aligned corners per route and distributed crowd coverage.
- Pedestrians wait at red/amber signals, commit once crossing begins, clear intersections after commitment, and recover route state after panic or respawn. Inspection now exposes routes, crossing events, waits and currently waiting pedestrians.
- Verified both inline scripts with `node --check`, HTML structure, all 47 Node static regressions, focused crossing tests and actual-Three.js full-game VM initialization with finite, collision-free routes. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: pedestrian crossing polish; interior prop variety; bloom/post-processing.

## 2026-12-19 — HDR emissive bloom and post-processing
- Added a self-contained bright-pass, separable Gaussian blur and final composite with linear HDR targets, night-sensitive strength, ACES/output-color conversion, half-float selection with byte fallback, adaptive resolution and direct-render fallback.
- Added **B** bloom toggle, resize/quality handling, a controls-guide entry and inspection counters for support, strength, pass count and render scale.
- Verified both inline scripts with `node --check`, HTML structure, all 48 Node static regressions, focused mocked-renderer pass-order/target/resize/toggle tests and actual-Three.js full-game VM frame integration. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: interior prop variety; destruction crater polish; vehicle handling feel.

## 2026-12-19 — Pre-damaged ruin buildings and persistent rubble
- Added eight deterministic outer-block ruin sites with shorter offset/setback floors, dark abandoned facades, exposed slabs, rebar, broken panels and bounded instanced rubble.
- Added persistent rubble prop colliders that stay clear of pedestrian and crosswalk routes and survive floor collapse; ruins retain district metadata and skip lobby, interior-access and intact-roof systems.
- Added ruin and rubble inspection counters. Verified both inline scripts with `node --check`, HTML structure, all 48 Node static regressions, expanded actual-Three.js full-game VM generation/destruction assertions and repeated randomized initialization passes. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: interior prop variety; destruction crater polish; vehicle handling feel.

## 2026-12-19 — Drifting fog banks and storm mist
- Added 28 bounded, camera-aware fog sprites with a procedural soft-alpha texture, wind drift and wrapping, close-camera fading, distance/quality LOD, and storm/night color and opacity response.
- Wired fog updates into the weather simulation and added inspection counters for pool size, active banks and density.
- Verified both inline scripts with `node --check`, HTML structure, all 48 Node static regressions, expanded actual-Three.js full-game VM checks for clear/rain/clear transitions, drift, night color, quality culling and repeated randomized initialization. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: interior prop variety; destruction crater polish; vehicle handling feel.

## 2026-12-19 — Destructible street furniture and fuel-barrel chains
- Added a bounded sidewalk-prop pool with five procedural types, solid colliders, shared materials, distance LOD, and clearance from buildings, trees, lamps, planters, vehicles, pedestrian routes and the player spawn.
- Wired explosions, projectile impacts, railgun/flamethrower/Samurai hits and vehicle impacts to prop damage; destroyed props now produce physics debris, dust, audio cues, score and collider cleanup.
- Added delayed chain-reactive fuel-barrel explosions and inspection counters for active props, destroyed props, barrel blasts, pending blasts and chain links.
- Verified both inline scripts with `node --check`, HTML structure, all 48 Node static regressions, expanded actual-Three.js full-game VM checks for placement, combat damage, debris, collider cleanup and chain reactions, plus repeated randomized initialization passes. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: interior prop variety; destruction crater polish; vehicle handling feel.

## 2026-12-19 — Persistent 3D crater floors and jagged rims
- Added a bounded 32-crater pool with terrain-conforming dark floors, raised radial rims, procedural ash/crack textures and eight instanced rim chunks per crater; nearby blast overlap is suppressed to avoid z-fighting.
- Wired larger explosions into the existing scorch path and added physical rim-fragment scatter through the shared debris solver, plus crater/rim/debris inspection counters and owned-geometry cleanup on eviction.
- Verified both inline scripts with `node --check`, HTML structure, all 49 Node static regressions, focused crater winding/finite-attribute/pool/disposal tests and expanded actual-Three.js full-game VM explosion assertions with repeated randomized initialization. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: interior prop variety; vehicle handling feel; destruction audio spatial polish.

## 2026-12-19 — Themed lobby furniture and destructible variety
- Added four deterministic ground-lobby themes—Lounge, Security, Market and Works—with distinct arcade, locker, shelving, workbench, cabinet, console, crate and toolbox models.
- Added clearance checks against walls, doors, central routes and existing furniture, plus solid colliders and destructive amenity behavior for every placed variant item.
- Wired variant tracking into inspection state and verified explosion destruction, collider cleanup and floor-collapse removal. Verified both inline scripts, HTML structure, all 49 Node static regressions and repeated randomized full-game VM initialization. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: vehicle handling feel; destruction audio spatial polish; rooftop skyline variety.

## 2026-12-19 — Rooftop skyline kits and combat cleanup
- Added clearance-checked rooftop HVAC, vent, skylight, garden and helipad kits with shared geometry/materials, normalized roof attachments, explicit collapse cleanup and inspection counters; corrected helipad marking transforms.
- Fixed direct railgun, flamethrower and Samurai damage to linked lobby amenities, preserved barrel blast source attribution with separate chain markers, counted only queued chains, corrected dust calls and released amenity collider back-references.
- Verified both inline scripts with `node --check`, HTML structure, all 49 Node static regressions, focused rooftop/weapon/barrel/particle assertions and repeated randomized full-game VM initialization. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: interior prop variety; vehicle handling feel; destruction audio spatial polish.

## 2026-12-19 — Oriented traffic crash physics
- Replaced approximate spherical car contacts with oriented-box SAT separation, mass-weighted restitution impulses, vertical filtering and penetration slop; hard impacts now recover traffic routes and synchronize contact poses.
- Added contact, impulse and crash-recovery inspection counters plus focused parallel, perpendicular, vertical, parked-car, high-speed and jitter regressions.
- Verified both inline scripts with `node --check`, HTML structure, all 50 Node static regressions and six repeated randomized full-game VM initializations. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: interior prop variety; destruction audio spatial polish; weather puddle reflections.

## 2026-12-19 — Animated rain puddle reflections
- Tracked all 54 puddle transforms and nearby streetlight colors; added a bounded 108-instance additive glint layer with two animated streaks per active puddle, night lamp orientation/color, cool sky and lightning response, pause-aware motion, adaptive-quality counts and clear-weather reset.
- Added inspection counters and focused real-Three regressions for animation, colors, quality, pause and cleanup while preserving existing puddle and rain behavior.
- Verified both inline scripts with `node --check`, HTML structure, all 51 Node static regressions and six repeated randomized full-game VM initializations. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: interior prop variety; destruction audio spatial polish; rain splash and reflection interaction polish.

## 2026-12-19 — Rain impact interaction and rooftop regression fixes
- Rain drops now collide with ground and tracked puddle ellipses, spawn bounded ripples and briefly distort/dim reflection glints; added impact and active-ripple inspection counters plus an end-to-end raindrop regression.
- Fixed collapse cleanup to detach every roof attachment, including tanks, antennas and landmark/district pieces; replaced duplicated HVAC grille panels with distinct front/rear recesses and six unique slats.
- Verified both inline scripts with `node --check`, HTML structure, all 52 Node static regressions and six repeated randomized full-game VM initializations. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: interior prop variety; destruction audio spatial polish; pedestrian rain-shelter behavior.

## 2026-12-19 — Oriented vehicle contact hardening
- Reworked vehicle SAT contacts with base-height vertical intervals, shallow and coincident-center handling, velocity-aware fallback axes, swept pass-through detection, and closing-speed crash response.
- Preserved world momentum through shared impulse limiting, added static/world constraint rechecks, driving/player/camera pose synchronization, pause-safe previous positions, AI lateral motion integration, and velocity-aware route recovery; exposed swept-contact inspection state.
- Verified both inline scripts with `node --check`, HTML structure, all 52 Node static regressions (including deep/shallow/swept/pause/sync/static cases), and six repeated randomized full-game VM initializations. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: vehicle collision iteration stability; pedestrian vehicle-crash reaction polish; traffic intersection yielding refinement.

## 2026-12-19 — Pedestrian rain shelters and umbrellas
- Added collision-clear lobby doorway shelter sites with canopies, capacity reservations, seek/sheltered/leave behavior, weather and pause handling, crosswalk preservation, and panic/ragdoll/respawn/collapse cleanup.
- Added two instanced procedural umbrella layers with varied colors, LOD and ragdoll visibility, finite transforms, and shelter/umbrella inspection counters.
- Verified both inline scripts with `node --check`, HTML structure, all 53 Node static regressions and six repeated randomized full-game VM initializations, including real-city shelter assignment. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: shelter pathfinding around destroyed props; umbrella weather-response audio; traffic intersection yielding refinement.

## 2026-12-19 — Street-level storefront districts
- Added up to 32 deterministic outward-facing shopfronts with six procedural sign identities, striped awnings, practical lamps, night-emissive registration and inspection counters.
- Placed signs on side facades clear of lobby doors and rain shelters; floor collapse now detaches storefront groups and releases sign materials, textures and attachment tracking.
- Verified both inline scripts with `node --check`, HTML structure, all 54 Node static regressions and six repeated randomized full-game VM initializations. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: storefront awning weather wear; traffic intersection yielding refinement; destruction audio spatial polish.

## 2026-12-19 — Signal-aware traffic yielding
- Added lane and crosswalk pedestrian detection, intersection conflict yielding with committed-traffic priority and stable vehicle IDs, signal-aware conflict handling, and edge-counted yield/priority inspection counters.
- Wired yielding into traffic steering and lifecycle cleanup; added focused regressions for lane/crosswalk stops, deterministic priority, red-signal conflicts, counter stability and real-city initialization.
- Verified both inline scripts with `node --check`, HTML structure, all 55 Node static regressions, six randomized full-game VM initializations, and a 600-frame traffic VM soak. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: intersection queue fairness; pedestrian crosswalk clearance polish; traffic signal timing polish.

## 2026-12-19 — Pooled vehicle headlights and night road lighting
- Added four nearest-car spotlights plus instanced soft warm headlight and red taillight road pools with procedural radial textures, forward-aligned transforms, night/rain intensity response and inactive/dead/parked cleanup.
- Wired lighting into day/night and frame updates; exposed pooled light/instance counters and added real-Three placement, matrix, weather and lifecycle regressions.
- Verified both inline scripts with `node --check`, HTML structure, all 56 Node static regressions and six randomized full-game VM initializations. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: headlight beam visibility in rain; vehicle light damage and flicker; intersection queue fairness.

## 2026-12-19 — Two-way crosswalk clearance
- Added curb-level detection of approaching conflicting vehicles, edge-counted traffic waits and clearances, opposite-axis signal checks, and roadway commitment so pedestrians already in traffic never wait behind a car yield.
- Coordinated curb waits with vehicle yielding to prevent deadlocks; committed pedestrians immediately regain priority and route/reset cleanup clears wait state.
- Verified both inline scripts with `node --check`, HTML structure, all 57 Node static regressions, six randomized full-game VM initializations, and a 600-frame traffic VM soak. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: intersection queue fairness; rain headlight beam visibility; vehicle light damage and flicker.

## 2026-12-19 — Rain and fog headlight beams
- Added two soft instanced frustum beams per active vehicle with procedural UV fade, additive blending and Three.js instance-matrix shader chunks for correct world placement.
- Beam length and opacity respond to rain and fog alongside the existing spotlights and road pools; dead and parked vehicles collapse beam instances, and inspection counters expose beam counts and opacity.
- Verified both inline scripts with `node --check`, HTML structure, all 57 Node static regressions and six randomized full-game VM initializations. No browser/render/input/audio verification was performed under the safety boundary, so no direct visual or audio claim is made.
- Next candidates: intersection queue fairness; vehicle light damage and flicker; crosswalk signal timing polish.

## 2026-12-19 — Rain, Samurai and headlight frame-stability pass
- Added a fixed six-light lease pool for explosion, cluster, railgun, Samurai and wreck-fire effects so transient effects no longer add or remove renderer lights; stolen and expired leases clean up their effect records.
- Moved rain, atmosphere, fog and headlight presentation to once per rendered frame, capped rain particle integration and physics catch-up at four ticks of at most 33 ms, and stabilized headlight instance/material rendering. Corrected rotated puddle hit-testing against the actual ellipse axes.
- Verified both inline scripts with `node --check`, HTML structure, all 58 Node static regressions, six randomized full-city VM initializations, a 600-frame rain/Samurai/explosion/headlight soak with forced light-pool exhaustion, and a 600-frame traffic soak. The soak held scene light count constant, cleaned all leases and effects, kept transforms finite, and capped a 250 ms frame to 132 ms of physics.
- No browser, render, input or audio verification was performed under the safety boundary; no direct visual, audio or measured-FPS claim is made. No cosmetic loading screen was added: startup generation is synchronous, so a loader would not provide real progress or fix runtime spikes without restructuring initialization.
- Next candidates: real yielding startup progress if generation is chunked; intersection queue fairness; vehicle light damage and flicker.

## 2026-12-19 — Adaptive render scale and smooth lighting presentation
- Added a sustained-frame-time render-scale controller with hysteresis and cooldowns: slow frames reduce the game canvas drawing buffer to a bounded 55–100% scale, fast frames restore it, and bloom targets compensate instead of reducing resolution twice. Added render-scale and pixel-ratio inspection state.
- Consolidated day/night emissive, street-lamp and lobby-light presentation to once per rendered frame. Cached nearest-lamp rankings between refreshes and eased light position, color and intensity transitions; explosion lights now use a smoothstep fade. Added lighting-update inspection counters.
- Verified both inline scripts with `node --check`, HTML structure, all 59 Node static regressions, six randomized full-city VM initializations, a 600-frame rain/Samurai/explosion/headlight soak with forced light-pool exhaustion, and a 600-frame traffic soak. The soak held the scene light count constant at 29, cleaned up leases/effects, kept transforms finite, and confirmed once-per-frame lighting updates and bounded render scaling.
- No browser, render, input or audio verification was performed under the safety boundary; no direct visual, audio or measured-FPS claim is made, and 60 FPS cannot be guaranteed without hardware measurement.
- Next candidates: user-supplied safe CPU/GPU profiling; static minimap layer caching; viewmodel light-cost reduction.

## 2026-12-19 — Seismic Shockwave Cannon and headlight stability
- Added the seventh Seismic Shockwave Cannon with Digit7/HUD/wheel access, a detailed cyan viewmodel, synthesized audio, kinetic projectile trails, shared 30 m/560 structural damage, stronger vehicle, ragdoll and debris impulses, expanding rings and bounded effect cleanup.
- Addressed the reported headlight beam flicker by adding spotlight assignment hysteresis, eased intensity/opacity transitions, duplicate-free reassignment and single-face volumetric beam rendering; exposed assignment-change inspection state.
- Verified both inline scripts with `node --check`, HTML/renderer/loop/input structure, all 60 Node static regressions, six randomized full-city VM initializations, 600-frame performance and traffic soaks, a 600-frame headlight stability soak with zero duplicate/non-finite assignments, and repeated shockwave blasts with the 16-ring bound and complete light/effect cleanup.
- No browser, render, input or audio verification was performed under the safety boundary; no direct visual, audio, measured-FPS or definitive flicker-elimination claim is made. The headlight fix is supported by static and VM regression evidence only.
- Next candidates: user-supplied safe visual profiling of headlight beams; intersection queue fairness; further shockwave impact variants.

## 2026-12-19 — Illuminated Neon Market bazaar
- Added twelve clearance-checked destructible stalls across all five Neon Market blocks, with six procedural vendor identities, striped canopies, illuminated signs and goods, pooled night lamps, minimap markers and inspection counters.
- Reused the street-prop damage and destruction pipeline for explosions and weapons; stalls produce wood and canopy debris and release colliders and lamps. Added building, pedestrian, vehicle, sidewalk and fire-escape support clearance.
- Verified both inline scripts with `node --check`, HTML structure, all 61 Node static regressions, six randomized full-city VM initializations, six market placement checks, and 600-frame performance, traffic and headlight soaks. No browser, render, input or audio verification was performed under the safety boundary; no direct visual, audio or measured-FPS claim is made.
- Next candidates: vendor interaction and market-specific ambient audio; persistent stall scorch marks; intersection queue fairness.

## 2026-12-19 — Neon Market vendor life and barter
- Attached articulated, animated vendor figures to all twelve stall groups, with idle head tracking, gestures and talk animation that follow existing LOD and destruction cleanup.
- Added finite four-item stall inventories and context-sensitive E trades: food and tea exchange current-weapon reserve for health; caches exchange health for reserve ammo or fuel. Added HUD offer/stock prompts, sold-out and insufficient-resource feedback, inspection counters, and bounded positional synthesized chatter with voice cleanup.
- Verified both inline scripts with `node --check`, HTML structure, all 62 Node static regressions including focused market-life VM coverage, six randomized full-city and market initializations, and 600-frame performance, traffic and headlight soaks. No browser, render, input or audio verification was performed under the safety boundary; no direct visual, audio or measured-FPS claim is made.
- Next candidates: persistent stall scorch marks; market crowd browsing behavior; intersection queue fairness.

## 2026-12-19 — Fair intersection queues and crossing-lane flow
- Added intersection wait aging, quarter-second priority buckets, stable per-intersection locks and route/lifecycle cleanup so repeatedly yielding approaches can gain priority without priority oscillation or stale locks.
- Restricted lane-following yields to the same lane and direction; crossing traffic now resolves through intersection priority instead of mutual following deadlocks. Queue age accumulates only for intersection-only stops and decays otherwise.
- Verified both inline scripts with `node --check`, HTML structure, all 63 Node static regressions including queue aging, lock cleanup and controlled crossing motion, six randomized full-city initializations, an 1,800-frame queue soak with zero stale/non-finite locks, and 600-frame performance, traffic and headlight soaks. No browser, render, input or audio verification was performed under the safety boundary; no direct visual, audio or measured-FPS claim is made.
- Next candidates: persistent stall scorch marks; physical facade balconies; market crowd browsing behavior.

## 2026-12-19 — Physical facade balconies
- Added up to 42 clearance-checked upper-floor balconies with three procedural variants: metal or glass railings, support brackets, concrete or wood slabs, planters, foliage and hanging laundry. Shared materials and inverse-scaled floor attachments preserve real-world dimensions.
- Added floor-owned slab colliders and corrected facade bounds to include the building half-footprint, keeping visual slabs, collision boxes and clearance checks aligned. Floor collapse now detaches balcony groups and disables their colliders; inspection exposes balcony, variant, collider and removal counts.
- Verified both inline scripts with `node --check`, HTML structure, all 64 Node static regressions including focused world-scale, clearance, variant and cleanup tests, six randomized full-city initializations, and 600/1,800-frame performance, traffic and headlight soaks. No browser, render, input or audio verification was performed under the safety boundary; no direct visual, audio or measured-FPS claim is made.
- Next candidates: balcony-specific debris and railing collision; market crowd browsing behavior; persistent stall scorch marks.

## 2026-12-19 — Neon Market crowd browsing
- Added bounded local A* routes through market alleys, collision-sampled waypoint smoothing, approach/inspect/leave/return phases, reverse-route returns, vendor reactions, chatter, and two-per-stall/ fourteen-global crowd limits. Crossing, panic, rain-shelter, ragdoll, destroyed-stall, and respawn cleanup retain priority.
- Verified both inline scripts with `node --check`, HTML structure, all 65 Node static regressions, six randomized full-city initializations, and three randomized 3,600-frame browsing soaks. Soaks completed inspections and returns with finite transforms, clear route waypoints, stable capacity, and no crossing or inactive-stall browsers. No browser, render, input or audio verification was performed under the safety boundary; no direct visual, audio or measured-FPS claim is made.
- Next candidates: rain clarity and headlight beam stability; persistent stall scorch marks; intersection queue fairness.

## 2026-12-19 — Rain clarity and headlight beam stability
- Kept the post-processing base scene at full drawing-buffer resolution and limited adaptive canvas scaling to 80–100%, so quality adaptation reduces crowd/particle detail and bloom rather than blurring the whole image. Reduced rain fog density and bloom haze while retaining rain, puddles, fog banks and emissive lighting.
- Changed volumetric headlight beams to a single inner-face pass with warm color and explicit tone-mapping/output-color conversion, correcting the open-frustum culling and color-output path that could produce missing, flickering or dark cones without adding dynamic lights.
- Verified both inline scripts with `node --check`, HTML structure, all 65 Node static regressions, focused post/headlight/day-night/performance tests, six randomized full-city initializations, and 600-frame performance, traffic and headlight soaks. No browser, render, input or audio verification was performed under the safety boundary; the reported black beam and rain blur could not be directly visually confirmed, and no measured-FPS claim is made.
- Next candidates: persistent stall scorch marks; safe user-supplied visual verification of beam color and rain clarity; intersection queue fairness.

## 2026-12-19 — District-aware ambient city soundscape
- Added five crossfading synthesized district beds with positional, bounded event voices: downtown traffic/sirens, market neon/vendor cues, financial lifts/pulses, industrial metal/steam, and heights wind/shimmer/birds. Rain and night change bed level and filtering; event positions, panning, expiry, and disposal are inspected.
- Routed the base hum, engines, rain, weapons, impacts, chatter, screams, and Samurai cues through a shared pause-aware bus with explicit start/resume handling and inspection counters.
- Verified both inline scripts with `node --check`, HTML structure, all 66 Node static regressions including mocked real `initAudio()` and a 1,800-frame ambience soak, six randomized full-city initializations, and performance, traffic and headlight soaks. No browser, screen, input or audible-output verification was performed; Web Audio was checked with mocks only, and no direct visual, audio or measured-FPS claim is made.
- Next candidates: impact-specific destruction audio tags; crowd panic sound blending; safe user-supplied audio verification.

## 2026-12-19 — Health-stage facade destruction
- Upgraded the random-only crack path into three deterministic damage stages at 66%, 33% and 12% health: impact-side cracks, health-based facade darkening, dark openings and protruding rebar. Overlays are attached to floor meshes so they follow warning sag/tilt and are removed with collapsed floors.
- Added shared damage geometry/materials, a 240-entry global cap, selective cleanup and inspection counters for entries, meshes, removals and damaged floors.
- Verified both inline scripts with `node --check`, HTML structure, all 67 Node static regressions including world-space facade placement, stage/cap/cleanup tests, six randomized full-city initializations, and performance, traffic and headlight soaks. No browser, screen, input or audible-output verification was performed; no direct visual, audio or measured-FPS claim is made.
- Next candidates: impact-specific destruction audio tags; crowd panic sound blending; safe user-supplied visual verification.

## 2026-12-19 — Frame-budget and reflection performance pass
- Replaced the shallow 80–100% adaptive canvas range with a bounded 55–100% 3D drawing-buffer curve while keeping the HTML HUD native; slow frames now reduce content quality faster and fast frames restore it with hysteresis. Added automatic direct rendering when bloom is unaffordable, dirty-only post-target resizing, and inspection counters.
- Reduced fixed practical pools to four lobby and four street lights (six dynamic effect and four vehicle spotlights remain), made puddle reflections single-sided with 30 Hz dirty updates and distant zero-area culling, scaled clear/storm fog from one to 28 sprites, and throttled crowd/headlight/rain uploads only under load.
- Verified both inline scripts with `node --check`, HTML structure, all 68 static regressions including a new frame-budget test, six randomized full-city initializations, and all 25 passive VM/soak scripts. Stress testing reached quality 0.35/scale 0.55, bloom fallback used 0 passes and restored 5; fog scaled 1 clear/28 storm/9 low-quality; the performance soak kept 23 scene lights fixed with complete effect cleanup. No browser, screen, input, audible-output or hardware FPS verification was performed; no direct visual or measured-frame-rate claim is made.
- Next candidates: user-supplied safe GPU profiling; instanced rain splashes/fog; further draw-call batching.

## 2026-12-19 — Tactical minimap caching and live destruction overlay
- Rebuilt the minimap with separate offscreen base and structure caches: roads and block geometry render once, while building/stall footprints rebuild only after destruction or resize. Added live blast marks, dual-axis traffic-signal lamps, oriented vehicle headings, panic/ragdoll pips and a player direction arrow; the map refreshes at 10 Hz independently of the 5.5 Hz HUD.
- Wired invalidation into floor collapse and market-stall destruction, tagged scorch marks with blast radii, and exposed cache/overlay inspection counters. Updated the district regression for the moved minimap code and isolated the randomized respawn reset assertion from unrelated vehicle contacts.
- Verified both inline scripts with `node --check`, HTML/renderer/loop/input structure, all 69 static regressions including cache invalidation, resize and a 120-draw minimap soak, six randomized full-city initializations, and all 25 passive VM/soak scripts. No browser, screen, input, audible-output or hardware FPS verification was performed; no direct visual or measured-frame-rate claim is made.
- Next candidates: safe user-supplied visual review of minimap readability; persistent stall scorch marks; impact-specific destruction audio tags.

## 2026-12-19 — Damage-driven vehicle lighting
- Added per-car health stages for vehicle lighting: healthy lamps, a flickering single-side failure with dimmed road pools/beams, then critical headlight and pooled-light shutdown with a dim tail lamp. Independent headlamp materials and per-instance pool/beam colors preserve the fixed four-spotlight and instanced-effect budgets; wrecks and parked cars clear all contributions, and respawns restore them.
- Routed emissive updates through day/night refreshes and health/lifecycle change detection so every weapon and crash damage path receives the same response. Added lighting stage, damage-change and instance-color inspection counters.
- Verified both inline scripts with `node --check`, HTML/renderer/loop/input structure, all 70 static regressions including the new real-wreck/respawn lighting regression, six randomized full-city initializations, all 26 passive VM/soak scripts, and a 600-frame lighting damage soak with finite buffers and fixed pool bounds. Passive VM inspection observed the expected state transitions; no browser, screen, input, audible-output or hardware FPS verification was performed, so no direct visual or measured-frame-rate claim is made.
- Next candidates: safe user-supplied visual review of damaged-light readability; vehicle electrical spark/smoke effects at failure thresholds; per-vehicle headlight beam color variation.

## 2026-12-19 — Persistent market-stall aftermath
- Destroyed stalls now leave five-part charred remnants and draped ground scorches; nearby explosion decals are reused and tagged instead of duplicated. An 18-remnant bounded pool, explicit owned/shared cleanup, and inspection counters keep the aftermath bounded and inspectable.
- Verified both inline scripts with `node --check`, HTML/renderer/loop/input structure, all 71 static regressions, six randomized full-city initializations, 27 passive VM/soak scripts, and a 600-frame market-wreck soak with 18 unique remnants, zero missing groups/scorches, zero non-finite values, and zero remaining debris. No browser, screen, input, audible-output or hardware FPS verification was performed; no direct visual or measured-frame-rate claim is made.
- Next candidates: safe user-supplied visual review of market aftermath; market-specific destruction audio tags; crowd panic sound blending.

## 2026-12-19 — Directional damage feedback
- Added six bounded camera-relative damage pips with front/right/back/left bearings, severity-scaled size and color, near-direction merging, a short red impact flash, expiry, and respawn reset. Explosions, traffic and vehicle wrecks now supply world positions; self-inflicted trades flash without inventing a direction.
- Verified both inline scripts with `node --check`, HTML/renderer/loop/input structure, all 72 static regressions including four-bearing, yaw, pool and expiry tests, six randomized full-city VM initializations plus six full-city regression runs, and all 27 passive VM/soak scripts. Passive VM inspection observed the expected state transitions; no browser, screen, input, audible-output or hardware FPS verification was performed, so no direct visual or measured-frame-rate claim is made.
- Next candidates: safe user-supplied visual review of damage readability; vehicle-impact directional feedback while driving; crowd panic sound blending.

## 2026-12-19 — Tesla Arc Projector
- Added the eighth weapon with Digit8/HUD/wheel access, a detailed coil viewmodel, synthesized audio, ammunition/reload, cooldown, recoil and inspection counters.
- Added hitscan chain lightning with building occlusion, mass-scaled vehicle damage, pedestrian ragdolls, structural/prop damage, bounded additive bolts, pooled light and weapon-colored feedback.
- Verified both inline scripts with `node --check`, HTML/renderer/loop/input structure, the focused Tesla chain/occlusion/structural/ragdoll/ammo/reload/cleanup regression, all 73 static regressions, all 27 passive VM/soak scripts, six seeded randomized full-city initializations and six additional full-city regression runs. No browser, screen, input, audible-output or hardware FPS verification was performed; no direct visual or measured-frame-rate claim is made.
- Next candidates: Tesla chain-impact variants and electrical vehicle-failure effects; safe user-supplied visual review; intersection queue fairness.

## 2026-12-19 — Vehicle electrical failure effects
- Replaced random damaged-car smoke with health-stage electrical failures: threshold bursts, reusable blue/violet arcs, dark smoke and bounded positional synthesized crackle for traffic, parked and drivable cars. Added immediate wreck cleanup, respawn reset and inspection counters while preserving the existing particle and light budgets.
- Verified both inline scripts with `node --check`, HTML/renderer/loop/input structure, all 74 static regressions, all 28 passive VM/soak scripts, six seeded randomized full-city initializations and six additional full-city regression runs. A 600-frame critical-damage soak held arcs at 12 and voices at 8, kept particle counts within existing caps with zero non-finite transforms, and cleared all effects on expiry. Passive VM inspection observed the expected state transitions; no browser, screen, input, audible-output or hardware FPS verification was performed, so no direct visual or measured-frame-rate claim is made.
- Next candidates: Tesla chain-impact variants; per-vehicle headlight beam color variation; impact-specific destruction audio tags.

## 2026-12-19 — Tesla branching chain impacts
- Upgraded the Tesla Arc Projector with two-way forks at the first two chain depths, a six-link cap, per-shot deduplication, damage falloff and occlusion checks on every branch. Added color/radius/lifetime arc variants, impact sparks, dust and micro-arcs through the existing bounded pools, plus branch/impact inspection counters and pedestrian activity cleanup before ragdoll.
- Verified both inline scripts with `node --check`, HTML/renderer/loop/input structure, the focused Tesla regression (seven damaged targets, six chain links, bounded branches/effects, occlusion, structural hits, ragdolls, ammo/reload and cleanup), all 74 static regressions, all 28 passive VM/soak scripts, six seeded randomized full-city initializations and six additional full-city regression runs. No browser, screen, input, audible-output or hardware FPS verification was performed; no direct visual or measured-frame-rate claim is made.
- Next candidates: safe user-supplied visual review of arc readability; intersection queue fairness; per-vehicle headlight beam color variation.

## 2026-12-19 — Destructive storm lightning
- Added rain-gated sky-to-target strikes with jagged branching bolts, bounded bolt/ring pools, pooled blue lighting, particles, impact rings, scorch feedback and positional destruction audio. Strikes damage floors, interiors, street props, vehicles, debris and pedestrians through the existing systems, with title/pause/clear-weather guards and inspection counters.
- Verified both inline scripts with `node --check`, HTML/renderer/loop/input structure, the focused real-Three storm regression, all 75 static regressions, all 29 passive VM/soak scripts, six seeded randomized full-city initializations and six additional full-city regression runs. A 10-strike real-city soak kept transforms finite, pools bounded and cleanup complete. No browser, screen, input, audible-output or hardware FPS verification was performed; no direct visual or measured-frame-rate claim is made.
- Next candidates: safe user-supplied visual review of storm readability; intersection queue fairness; per-vehicle headlight beam color variation.

## 2026-12-19 — Gravity Well Cannon
- Added a ninth Gravity Well Cannon with an aimed energy projectile, bounded orbiting well effects and pooled lighting. Wells pull vehicles, ragdoll pedestrians and physics debris, periodically damage structures through the real collapse path, and end in a destructive collapse blast. Wired slot 9/Digit9, wheel labels, detailed viewmodel, ammo/reload/cooldown, synthesized audio, HUD colors and inspection counters; preserved authored energy-core radii and clear transient gravity velocity on vehicle respawn.
- Verified both inline scripts with `node --check`, HTML/renderer/loop/input structure, the focused real-Three gravity regression, all 76 static regressions, all 30 passive VM/soak scripts, six seeded randomized full-city initializations and six additional full-city regression runs. A full-city gravity soak kept transforms finite, debris/ring pools bounded and cleanup complete. No browser, screen, input, audible-output or hardware FPS verification was performed; no direct visual or measured-frame-rate claim is made.
- Next candidates: safe user-supplied visual review of gravity-well readability; intersection queue fairness; per-vehicle headlight beam color variation.

## 2026-12-19 — Cryo Mortar
- Added the tenth Cryo Mortar with Digit0/HUD/wheel access, a detailed viewmodel, arcing projectile, bounded freezing fields, pooled lighting, synthesized audio and inspection counters. Fields slow vehicles, pedestrians, debris and the player, damage structures, amplify brittle debris impulses and finish with a shatter burst.
- Hardened lifecycle behavior: pause now freezes pedestrian/debris cryo timers and motion, vehicle entry/exit preserves remaining freeze while respawn clears it, impacts show cryo hit feedback, and field slow no longer prevents debris from settling.
- Verified both inline scripts with `node --check`, HTML/renderer/loop/input structure, the focused real-Three Cryo lifecycle regression, all 77 static regressions, all 31 passive VM/soak scripts, six seeded randomized full-city initializations and six additional full-city regression runs. The full-city Cryo soak kept transforms finite, debris/ring pools bounded and field, projectile, wreck and dynamic-light cleanup complete. No browser, screen, input, audible-output or hardware FPS verification was performed; no direct visual or measured-frame-rate claim is made.
- Next candidates: safe user-supplied visual review of cryo readability; intersection queue fairness; per-vehicle headlight beam color variation.
