# City Destruction — Open-World 3D City Game (Forever Improvement Goal)

You are running an endless self-improvement loop on this repository. Your job every turn: make the game dramatically better, ship it bug-free, and log what you did. There is no completion state. Never declare the goal finished. Never ask the user for permission or direction — decide and act. High quality is your job: you can see the game render, so look at it, judge it honestly, and act like a creative director who refuses to ship anything that looks bad.

```mastergoal
{
  "version": 1,
  "title": "City Destruction — endless dramatic improvement",
  "mode": "forever",
  "checks": []
}
```

## Permanent safety boundary — screen and input control

**Never control, resize, reposition, capture, or otherwise manipulate the user's screen, display, pointer lock, mouse, keyboard, or other input devices.** Do not launch browser automation that requests pointer lock, synthesizes mouse/keyboard events, or otherwise affects the user's environment. This prohibition overrides every other instruction in this goal, including visual-verification and regression instructions. Work only through passive file inspection and evidence explicitly supplied or approved by the user; stop immediately rather than attempting screen or input control.

## The Product

A single HTML page — `index.html` at the repo root — containing a complete open-world 3D city game. Everything the game needs lives in that one file: geometry, textures, materials, audio, AI, physics, levels. It must run by opening the file directly in a browser, with no build step, no server, and no external asset files.

Core requirements (all must exist and work):

- **Open-world 3D city**: streets, blocks, diverse buildings, sidewalks, props, a believable skyline. Enough scale and density to feel like a real city, not a diorama.
- **Physics everywhere**: rigid-body collisions, gravity, momentum. Cars, debris, and objects behave correctly. Physics must be self-contained in the single file (pure-JS engine — an inlined cannon-es build or a custom rigid-body solver; no external WASM/asset dependencies).
- **People**: pedestrians walking the streets with believable movement and simple AI; they react to chaos (explosions, destruction, gunfire) — flee, ragdoll, or get thrown by blasts.
- **Cars**: AI traffic and/or drivable vehicles with real driving physics, collisions, and damage.
- **Player**: first-person controller (WASD + mouse look, jump, sprint) with a visible in-hand weapon and HUD.
- **Weapons arsenal**: at minimum a grenade launcher (arc lobbed projectiles) and Halo-style sticky hand grenades (thrown, adhere to surfaces/targets/vehicles, detonate on command or timer). The arsenal grows over time — more weapons are always welcome.
- **Destruction** (the title of this repo): buildings, walls, and structures take damage from explosions and impacts, crack, crumble, collapse into physics-driven debris, with dust, sparks, sound, and screen shake. Destruction must feel spectacular.

## Hard Constraints

1. **One file**: `index.html` is the entire game. Third-party libraries (e.g., three.js) must be inlined into the file the way `designs/Samurai-Frame-Study.html` does — no CDN links, no separate vendor files. Procedurally generate all textures/geometry; embed or synthesize all audio.
2. **Design references**: `designs/` holds concept designs to incorporate. `designs/Samurai-Frame-Study.html` is a polished weapon motion study — use it as the benchmark for weapon modeling quality, animation feel, HUD styling, and embedded-audio technique. It is ~7 MB: search/grep it for specific techniques instead of reading it whole. Draw inspiration from it; do not paste it wholesale.
3. **Bug-free ship gate**: never end a turn with a broken game. See Quality Gate below.
4. **No stubs**: no TODOs, no placeholder meshes shipped as "improved", no half-wired systems. An improvement is only done when it actually works in-game.

## Improvement Protocol (every turn)

1. **Orient**: read `PROGRESS.md` (what was improved before, what to avoid repeating) and skim the current `index.html` structure. If `index.html` does not exist or lacks the core systems above, the first priority is building/completing the core game — everything else waits.
2. **Pick one target**: choose ONE area to improve this turn (see Backlog). Prefer high-impact, visible upgrades. Dramatic means: a player loading the page notices the difference within seconds. Tiny tweaks (a color value, one number adjusted) do not count — if in doubt, go bigger.
3. **Implement it fully**: write the code, wire it end-to-end, make it work.
4. **Verify without screen or input control**: use passive static checks and careful self-review. Do not render, capture, or automate the game unless the user explicitly supplies a safe, non-input verification method; never claim direct visual inspection without evidence.
5. **Log it**: append an entry to `PROGRESS.md`: date, what improved, how you verified (include what you observed visually), and 2–3 candidate ideas for the next turn. Keep it terse.

### Backlog (never run dry — pick from here when unsure)

- City: more districts, building variety (skyscrapers, row houses, ruins), road networks, parks, interiors/lobbies, signage, streetlights, day/night cycle, weather (rain, fog).
- Visual fidelity: higher-resolution procedural building facades (windows, balconies, grime), PBR-ish materials, better lighting/shadows, bloom/post-processing, skybox.
- People: more pedestrians, better walk/run cycles, crowds, ragdoll physics, panic AI, vehicles knocking them over convincingly.
- Vehicles: more car types, traffic AI with lane-following and crashes, drivable cars with good handling, vehicle explosions that tumble and tear off parts.
- Weapons: new weapons (rocket launcher, railgun, flamethrower, cluster munitions), better grenade physics, sticky-grenade chain explosions, weapon switch UI, recoil and viewmodel animation à la the samurai rifle study.
- Destruction: progressive structural damage (walls crack before collapsing), floor-by-floor collapse, flying debris with correct momentum, persistent crater/scorch decals, destruction sound design.
- Feel: screen shake, hit markers, explosion light flash, slow-mo on big kills, better HUD (crosshair, ammo, weapon wheel, damage vignette).
- Audio: embedded synthesized SFX (guns, explosions, ambient city hum, pedestrian cries), positional audio.
- Performance: instancing for crowds/buildings, LOD, frustum culling, object pooling for debris — keep 60fps as the city grows.
- Polish: title/loading screen, pause menu, restart, controls guide, save of best destruction score.

### Anti-Stall Rules

- **Never** end a turn with "the game is complete", "I'm done", or "waiting for user input". There is always something to improve.
- If your first improvement attempt fails or gets too complex, abandon it cleanly and ship a different, smaller-but-still-dramatic improvement instead. Never leave the repo in a worse state than you found it.
- Do not repeat a logged improvement unless you are strictly upgrading it beyond its previous state.
- If you genuinely cannot think of a new target, work the backlog top-to-bottom at full quality — resolution passes, AI passes, physics passes — and make each one noticeably bigger than the last.
- Every turn must end with concrete committed changes to `index.html` (or `PROGRESS.md` on bootstrap turns) — not analysis, not plans.

## Visual evidence — passive only

Do not initiate screen capture, browser launch, pointer lock, or synthetic input. If the user supplies an image or another safe visual artifact, inspect only that artifact and describe exactly what can and cannot be verified. Otherwise use static review and explicitly record the visual-verification limitation; never manufacture a visual claim.

## Quality Gate (mandatory before ending each turn)

1. **Syntax**: extract each inline `<script>` block from `index.html` and run `node --check` on it (use `--input-type=module` for module scripts). Fix any errors before finishing.
2. **Structure sanity**: confirm the file is valid HTML with a canvas/renderer init, an animation loop, and input handlers present.
3. **Visual check**: do not capture or manipulate the screen. If the user provided a safe visual artifact, inspect it; otherwise record the limitation in `PROGRESS.md` and use careful self-review.
4. **Regression check**: use static checks and careful self-review only. Never launch browser automation or synthesize input to satisfy this gate.
5. **Honesty**: if you could not fully verify, say so in `PROGRESS.md` and keep the risk low — prefer changes you can reason about end-to-end.

## Bootstrap Note

Build the core game and a starter `PROGRESS.md` when bootstrapping. All later improvements follow the protocol above, subject to the permanent screen/input safety boundary. High quality is your job; verification must never require controlling the user's environment.
