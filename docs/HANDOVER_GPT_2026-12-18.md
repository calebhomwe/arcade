# Handover: game upgrades and offline play (17–18 Dec 2026)

For the next agent (GPT, GitHub Copilot coding agent or Codex) picking this up. This was written by Claude on 18 Dec 2026. Anything marked **not verified** was not checked. Read the repo's `AGENTS.md` and `docs/HANDOFF.md` too: their rules still apply.

## What the owner asked for

Caleb asked for four games to be play-tested, screenshotted and upgraded for polish and game feel, then made downloadable so they play with no Wi-Fi:

1. **Surviv Royale**: top-down battle royale against 15 bots, in the style of surviv.io.
2. **Survivor Wave**: a horde-survival game in the style of Survivor.io.
3. **Chess**: a full chess game with a bot, a clock, puzzles and lessons.
4. **Claire's Big Life Adventure** ("Little Meadow"): a Godot 4.7 town and farm life-sim.

## Where everything lives

| What | Where |
|---|---|
| Offline copies of all four (live) | `https://calebhomwe.github.io/arcade/upgraded/`, from `upgraded/` in this repo (`calebhomwe/arcade`, `main`) |
| Source of truth for the three web games | `upgraded/surviv-royale/`, `upgraded/survivor-wave/`, `upgraded/chess/` in this repo. Edit them here. |
| Same three games as Claude artifacts | Private claude.ai pages owned by Caleb. They hold the same build as `upgraded/`, which is now the copy to edit. |
| Claire's Big Life Adventure source | `calebhomwe/claires-big-life-adventure`, branch `claude/feel-pass-2026-12`, **PR #7 (open, not merged; waiting for the owner)** |
| Little Meadow web build | `upgraded/little-meadow/` in this repo: a Godot web export of that branch, not source code. |
| Offline builder for the web games | `tools/build_offline_upgraded.py` in this repo |
| Godot web post-export fix | `tools/web_postexport.py` in the Claire repo |

`upgraded/` is deliberately **not** in `catalog.js`. The shelf keeps its own older versions (`SurvivIO/`, `SurvivorWave/`, hub chess). The shelf's `SurvivorWave/` is a different and much larger build (537 KB against 269 KB), so do not overwrite it with `upgraded/survivor-wave`.

## What was done

### Surviv Royale (`upgraded/surviv-royale/index.html`)
- **Sound.** Before this pass a match had no sound at all, because the shared sound kit (`assets/sfx/kit.json`) is not in this copy. A Web Audio synth (`JUICE` near the top of the script) now plays a different shot for each gun. Enemy fire fades with distance and pans left or right. It also covers hits, the kill chime, crates, pickups, reloads, the empty click, heals, the gas warning, a low-HP heartbeat, win and lose stingers, and menu taps. All of it goes through the arcade SDK's wrapped `AudioContext`, so mute still works.
- **Hit feel.** Enemies flash white when hit. Added blood and impact particles (from `kit/fxkit.js`), a crosshair hit marker, recoil kick in the direction of fire, brass casings and muzzle sparks. Kills get a 70 ms freeze, a short slow-motion, an ELIMINATED pop and a shockwave ring. Every health bar trails a white chip for damage taken, and the screen edges pulse red below 30 HP.
- **Holster slot.** Picking up a gun keeps the pistol and its ammo in a holster. Swap by tapping the weapon pill (a transparent `#tbSwap` button sits over it), with Q, 1 or 2, or the mouse wheel. An empty gun switches to the other one automatically.
- **Fixes:**
  - Picking up a gun gave you only the pistol's leftover rounds; it now comes with a full magazine.
  - Bots reloaded to the number of rounds missing, not a full magazine.
  - Standing on a dropped gun swapped guns every frame. A dropped gun is now `noPick` until you step away.
  - A pistol on the ground replaced your main gun.
  - The tutorial's loot step could wait forever.
  - On a landscape phone the ammo readout sat under MED KIT, and on a portrait phone it covered the health bar.

### Survivor Wave (`upgraded/survivor-wave/index.html`)
- **Fixed: skill icons.** `paintIcon` drew around (0,0) and never moved to the centre of its canvas, so only a corner of each upgrade, chest and armory icon showed.
- **New: touch tools.** Turret placement, turret type and the mortar were keyboard-only (T, G and Q). They now have phone buttons (`#turBtn`, `#turCycle`, `#morBtn`) that dim when you can't afford them.
- **Phone HUD.** The timer pill no longer covers the kill count. The missions ticker moved out from under the dash button. Labels no longer show keyboard keys on touch screens.
- **Radar.** It is now centred on the hero and covers 1,400 px. Elites and bosses outside that range stay pinned to the rim. Before, the whole 3200 px world was squeezed into 88 px and looked empty.
- **iOS guard.** The backup synth music no longer schedules every missed note at once when timers were throttled.
- **Tried and dropped: crowd sprite caching.** Late game (5:00, about 330 enemies) is limited by drawing the critters: 5 fps against 22 fps at 4x CPU throttle when they are drawn as plain circles. A cached-sprite version measured no faster in headless Chrome, so it was **not shipped**. It needs profiling on a real phone.

### Chess (`upgraded/chess/`)
- **Fixed: pieces were squeezed.** 11 of the 12 pieces were drawn squeezed and shrunk for the whole game. `pieceSource()` cached the full padded 256 px image before its trim box arrived, then drew it into the trimmed size. Sources now rebuild when the box changes, and the boxes ship with the game (`PIECE_BOX_256`). The king is drawn at 92% of a square.
- **Fixed: clock.** A 1 s interval charged a whole second to whoever was on move when it fired. A 100 ms pump now keeps a sub-second total for each side; `clockTickFn()` still takes exactly one second, so the self-tests still hold.
- **Fixed: stray e1 box.** A tap focuses the canvas, which drew the keyboard cursor box on e1. It now appears only after keyboard use (`kbVisible`).
- **Fixed: missing install files.** The page linked to `chess.webmanifest` and `chess-sw.js`, and neither existed. Both exist now.
- **Self-tests:** `window.__chessTest()` reports 538 passed, 0 failed. The precache check accepts `index.html` because this copy serves the page under that name.

### Claire's Big Life Adventure (PR #7)
- **Fixed: `ParticleBurst`.** `tween_method` passes the tweened value first, but the apply functions took it last, so coins and confetti never moved.
- **Effects in play.** Bursts now appear on harvest, planting, building, deliveries and chapter completion. They scale with the orthographic zoom and follow the Motion setting. A harvest streak climbs in pitch. New buildings drop onto their plot and settle; new crops pop up. The mode hint has a pill that fits its text.
- **Fixed: harvest text.** A single tap now reads "+2 Wheat" instead of "1 plots gathered!".
- **Web build.**
  - Web export preset: no threads and PWA on. 141 images that nothing loads are excluded, which cuts the package from 209 MB to 81 MB.
  - `tools/web_postexport.py` fixes Godot's service worker. The apostrophe in the project name broke its JS. The patch also precaches the wasm and pck on the first visit, makes the folder URL work offline, and sets the home-screen icon.
  - The procedural ambience generator is skipped on web: it can't play there.
- **Tests:** `work/qa_feel_harness.tscn` drives the real input path: tap harvest, a drag sweep, planting, and Build via the B key and a plot tap. The project tests pass: particle 15, delivery 12/12 and 9/9, meadow 0 failures. The meadow check count varies between 87 and 92 per run, on `main` as well.

## How to test

### The web games
1. Serve the repo's parent folder: `python3 -m http.server 8765`.
2. Open each game at `localhost:8765/arcade/upgraded/<game>/`. Test on a 390x844 touch screen in Chromium and WebKit, as `AGENTS.md` requires.
3. To drive the sticks in Chromium, use `Input.dispatchTouchEvent` over CDP. A WebKit engine is available through Playwright: `python3 -m playwright install webkit`.

### Offline
1. Load the game and wait until `caches.keys()` shows its cache and the entry count stops growing.
2. **Stop the server.** In WebKit, `context.set_offline(True)` breaks reloads, so stopping the server is the reliable way.
3. Reload the game, then tap its play button.

### Rebuilding after an edit
- Re-run `tools/build_offline_upgraded.py` with the arguments in its docstring. The cache name is a hash of the files, so a deploy replaces old saved copies.

### Little Meadow web build
Godot 4.7 web templates are needed: only `web_nothreads_release.zip` and `version.txt` from the official template archive.

```bash
cd claires-big-life-adventure
godot --headless --path . --export-release "Web" /tmp/web/index.html
python3 tools/web_postexport.py /tmp/web
# copy /tmp/web/* to arcade upgraded/little-meadow/
```

Export outside `build/`, or keep `build/.gdignore`; otherwise Godot imports the exported PNGs. The pck must stay under GitHub's 100 MB file limit. It is 81 MB now.

## Verified and not verified

**Verified:**
- The live site saved all four games and reopened them offline in Chromium.
- With the server stopped, WebKit reopened Surviv Royale, Survivor Wave and Chess offline.
- No page errors in any game.

**Not verified:**
- A real iPhone or Android phone: touch feel, audio, memory and speed.
- Airplane mode on a device.
- Little Meadow in WebKit.
- Little Meadow memory on an iPhone. Its textures are S3TC only, which iOS can't use, so Godot has to decompress them and uses more memory.
- The old "Survivor Wave freezes on iPhone" report. It could not be reproduced in WebKit 26 in any of the three copies.

## Open work, in priority order

1. **Merge PR #7** in `claires-big-life-adventure`. This needs the owner's approval.
2. **Little Meadow on iPhone.**
   - Turn on `rendering/textures/vram_compression/import_etc2_astc`, re-import, and set `vram_texture_compression/for_mobile=true` in the Web preset.
   - Keep the pck under 100 MB.
   - Make the meadow UI usable in portrait. On a 390x844 screen the welcome panel runs off the right edge.
3. **Survivor Wave late-game speed.** Profile 300+ enemies on a real phone first. If path drawing is the cost, cache critter frames per type and phase, as tried here, but ship only with a measured win.
4. **Little Meadow web ambience.** Replace the generator ambience with a short recorded loop for the web build.
5. **Sync back to the shelf**, if the owner wants it. `SurvivIO/` is about 23 lines away from the original Surviv Royale, so the upgrades could be ported. Do not overwrite `SurvivorWave/`, which is a different, larger game.

## Rules

- Don't merge PRs or push to `main` without the owner's go-ahead.
- Say plainly what you did not test.
- Keep faith content.
- Don't touch NISTAR, Heaven's Grace or the Chef Chloe games.
- Never commit API keys.
