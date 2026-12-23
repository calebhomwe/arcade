# Handover: Survivor Wave overhaul (work in progress, 18 Dec 2026)

For GPT / Copilot. Claude wrote this on 18 Dec 2026 when the owner (Caleb) ran low on credits. Read `AGENTS.md` and `docs/HANDOVER_GPT_2026-12-18.md` first; their rules still apply.

## What Caleb wants

Survivor Wave in `upgraded/survivor-wave/` should look top tier: HD, clean and fun. He asked for:
- more maps and a better starting map
- better enemies, heroes, weapons, animations and XP gems
- better sound and working volume sliders
- a better chest screen with a skip option
- anime-style attacks and a squad and pets system, as wave 2

He plays on an iPhone, often offline from the home-screen icon.

## Live now (on `main`, deployed)

- **Chest loop fixed (commit 7a8efc1).** A picked-up chest was never removed, so it reopened every frame forever. It is now swept before the chest screen opens.
- **Fewer chests.** Chests now come from the first elite, then every third elite. Bosses always drop one; the other elites drop gold instead.
- **Surviv Royale removed from `upgraded/`.** Its folder holds a worker that clears the saved copy on phones that had it.

## Shipped 19 Dec (commit f105262): wave 1 is live

All patches below plus `15_spawn.py` (runs start in a park plaza beside the crossing) are now applied to `upgraded/survivor-wave/index.html` on `main`. **Do not re-run the patches on the live file** — edit it directly from now on. The scripts stay for reference.

## The overhaul patch scripts (already applied)

The patches are in `tools/survivor-overhaul/`. Each one edits `upgraded/survivor-wave/index.html` by exact string replacement and fails loudly if an anchor is missing. Apply them in this order:

```bash
cp -r upgraded/survivor-wave /tmp/sw && cd tools/survivor-overhaul
for p in 00_core 10_maps 20_enemies 30_heroes 40_sound; do python3 $p.py /tmp/sw/index.html; done
```

All five apply together, and a 20 s Playwright run on a 390x844 touch screen shows no page errors. Frame rate is 45.8 fps in headless Chrome against 50.8 fps before the patches. Find that drop and fix it before shipping.

| Patch | Status | What it does |
|---|---|---|
| `00_core.py` | **Done, tested in Chromium and WebKit** | **Chest screen:** redesigned with rarity colours (legendary new weapon, epic weapon upgrade, rare passive, common supplies), level pips and spinning rays. Tap anywhere to open or collect; it opens itself after 0.65 s. A "Skip chest screens from now on" button turns on auto-open: a toast in play instead of a pause. It can also be toggled in Settings.<br>**Icons:** menu, level-up and chest icons render at 216 px instead of 72 px.<br>**Phone:** the tutorial text and short intro have no keyboard keys; the duplicate turret and mortar labels are gone; the mortar button shows its cooldown. |
| `10_maps.py` | **Mostly done; cut off while polishing** | **Ground:** HD ground chunks at device resolution, a true LRU cache (about 80 MB), prefetch, and smooth ground with no 64 px squares.<br>**Starter map:** Wild Streets now has crosswalks, curbs, fountain plazas, flower beds and planters.<br>**Maps:** 3 new maps, Autumn Hollow, Coral Coast and Neon District, for 7 in all. Chapters map onto them in order.<br>**Picker:** a MAP picker on the start screen, saved in localStorage `survivorMap`.<br>**Open:** the agent noted that picker thumbnails show mostly road and that in-play scenery is sparse. Put more props per chunk and a better thumbnail crop. |
| `20_enemies.py` | **Partly done** | **Done:** per-map enemy colours via `PC()` inside `paintCritter`, keyed by `themeFor().id` (streets turns green snakes purple, and so on), plus a hit flash and polish.<br>**Check:** telegraphed behaviours per type (rat dash, toad spit charge, boar charge) and the 300-enemy stress frame rate. |
| `30_heroes.py` | **Started** | The hero render section only. Still to do: crisp, readable heroes (the hero in play is tiny and murky), faceted XP gems with a curved magnet, juicier weapon effects, and flashier EVO forms. |
| `40_sound.py` | **Mostly done** | **Mixer:** a Web Audio mixer with SFX and music buses. The sliders now work on iPhone, where the old code's `.volume` is ignored. It adds a limiter, per-sound levels, voice limits, pitch jitter, a coin chain and music through the bus.<br>**Builder:** `tools/build_offline_upgraded.py` on this branch answers Range requests with 206 so offline music plays in Safari.<br>**Open:** finish verifying; the last note said a level test was measuring music, not effects. |

## Figma (design reference)

Caleb's Figma file, "Survivor Wave — UI overhaul": https://www.figma.com/design/0J7ce7yWVajbwpPPT4Nh7P

- **Built:** the token collection "Survivor Wave UI" (colours, radii, spacing), text and effect styles, and these components: 5 game icons with real image fills, Rarity Chip ×4, Level Pip ×3, Button/Collect, Chest Tag ×4, and Toast/Chest Auto-open.
- **Not built yet:** the Reward Card component set and the 390x844 screens (Opening, Legendary, Epic, Rare, Common, and the toast in play). Build them from those components to match `00_core.py`'s CSS (the `CHEST-V2` block).

## Next steps, in order

1. Finish and review each patch against its open items. Fix the fps drop, then test the full chain:
   - 390x844 touch screen in Chromium and WebKit
   - look at every screenshot
   - chest flow: `python3` Playwright, push a chest pickup with `pickups.push({kind:'chest',x:player.x,y:player.y,r:14})`
2. Ship. Apply the patches to `upgraded/survivor-wave/index.html`, then run `python3 tools/build_offline_upgraded.py upgraded/survivor-wave "Survivor Wave" Survivor "#241c5a" "#241c5a" sw.js assets/icons/icon-192.png assets/icons/icon-512.png assets/icons/icon-180.png`. Merge to `main` only with Caleb's OK, because `main` deploys GitHub Pages.
3. **Wave 2, anime-style attacks.** Add charged energy beams, rapid energy-blast barrages, dash punches and a screen-flash finisher, each with charge-up auras. Use original names and looks only: no Dragon Ball names, characters or designs.
4. **Wave 2, squad and pets.**
   - **Squad:** squadmates fight beside the hero.
   - **Pets:** pets follow you with perks, such as gem magnet, heal or zap.
   - **Menu:** unlock and level them in the menu, then pick a team before a run.
   - **Code to build on:** the "PATROL 🐕" idle-gold squad on the start screen and the turret code.
   - **Roster:** Caleb may hand you a roster doc.

## Also pending

- `claires-big-life-adventure` PR #7 (game-feel pass) is waiting for Caleb's OK to merge.
- Little Meadow on iPhone: item 2 in `docs/HANDOVER_GPT_2026-12-18.md`.

## Not verified

- Nothing in this overhaul has run on a real phone.
- No one has listened to the sound by ear.
- The overhaul patches have not been tested offline from the home screen.

## Added since this handover was first written
90 pacing Director, 95 relics, 97 boss fights, 98 gear, 99/99b Munesu's Studio and song, 991 TEAM (pets, squad, tech),
992 sound pack (assets/sfx3, real CC0 recordings; rebuild with build_sfx3.py), 993 retention (free daily crate, NEXT UP goals,
second-chance boost, on-device play log in localStorage `survivorPlays`). The audio half of GPT_TASK_WEAPON_FX_AUDIO.md is done.
994 towers without a cap or tier limit + BANK tower (the invest button) + phone upgrade button, DIFF (4 difficulties), WAVE (numbered
themed waves), JACK (jackpot orbs, pot in localStorage `survivorJackpot`), landscape phone layout.
995 HIRE (buy pets/squad/tech, recruit drop from bosses), CAMP (12-chapter campaign, checkpoint in localStorage `survivorCampaign`),
LAB (`?lab=1`, 114 guided tests, writes only `survivorLab`), first boss at 80 s in normal runs.
996 FOE (map-themed enemy traits), INTRO (boss entrances), CLASH (tap beam clash, freezes `update`), STYLE (D-SSS rank). Lab now has 122 tests.

## Patches 997 to 9994 (22 December 2026)

All applied to `upgraded/survivor-wave/index.html`. Do not rerun them.

- **997_music_mix** `MIX` is the only code that decides which track is heard (theme or Munesu's song, never both). Volumes: master, effects, music, song.
- **998_calm_sound** Level-up, pickup, chest, mission and wave each have their own sound, built by `build_sfx4.py`. `TIRES` makes repeats quieter. The owner dislikes marimba, steel drum and pitched pickup sounds: do not bring them back.
- **999_earn** `EARN`: solo start, rescue cages, in-run unlocks, menu and hero unlocks, level-up tools (reroll, ban, keep, skip, focus), Start over.
- **9991_stages** `RUN`: 4 to 6 stages of objective, wave, boss, road choice. `RUN.soak` keeps a boss fight near its target length. Endless continues in stages. The campaign uses `CAMP.OB` for its objectives.
- **9992_slots** `JACK` is now the Lucky Reels machine. Old saved jackpots become spins.
- **9993_chibi** `CHIBI.draw` draws every hero and comrade (art in `parts/chibi.js`).
- **9994_home** `HOME` builds the one-screen menu from the old buttons.

Checked: 133 Test Lab entries in WebKit and Chromium, full bot runs, an old save carried across, offline. Not checked: a real iPhone, and how anything sounds by ear.

## Patches 9995 and 9996 (23 December 2026)

Applied to `upgraded/survivor-wave/index.html`. Do not rerun them.

- **9995_looks** `LOOK` draws every hero and comrade from 3D renders in `assets/looks`. A look = hair or hat (`h`), hair colour, skin, eyes, beard (`b`), eyewear (`f`), headphones (`x`), outfit (`o`), outfit colour and accent colour. The renders are neutral grey plus a colour map, tinted live; sheets are 9 directions (left is mirrored) by 9 frames, built a row at a time. Saved in localStorage `survivorLook` ({set, own}). `CHIBI` is only the stand-in until the pictures load. The style screen is `LOOK.open(id)`.
- Also in 9995: Head Start gives levels only. `EARN.lv()` counts levels gained in this run for ULT, towers and mortar; `EARN.due(i)` brings one friend per stage boss beaten.
- **9996_scenery** `PROPS` draws trees, rocks, cars and street furniture from `assets/looks/scenery.webp`. Low things are painted into the ground chunk; tall things go in `chunk.tall` and are sorted with the crowd, going see-through when they would hide you. No skulls or bones. Particle PNGs now have real transparency (they had black backgrounds, which showed as solid squares).
- **Rebuilding the art**: `parts/art3d/creator.py` (people), `props.py` (scenery), then `pack.py` and `pack_props.py`. Needs Blender's Python (bpy) and the two CC0 packs named in `assets/looks/CREDITS.txt`. To add a hairstyle: add it to `H` in creator.py, render, pack, and list it in `LOOK.HAIR`.
- **9997_army** `ARMY` (art in `assets/looks/army.webp`, built by `parts/art3d/units.py` and `pack_units.py`) runs and draws all thirteen units; the old turret loops are gone. `ARMY.U` holds names, unlock prices and the two paths; `TURRETS` holds cost, range and rate. Paths are picked at tier 3, tier 8 gives both. Loadout of five and unlocks: localStorage `survivorArmy` ({own, load}). `ARMY.open()` is the build tray, `ARMY.slow()` slows time while it is open, `ARMY.show()` is the army screen. Keys: T opens the tray, 1 to 5 build.
- **9998_hairline** Ground tiles overlap by .8 px, which removes the thin lines between them.
- Unlock prices assume a won run pays roughly 6,000 gold (bot average).

Checked for 9995 to 9997: 140 Test Lab entries in WebKit and Chromium, bot runs (4 of 5 won, same as the build before), portrait and landscape, an old save, offline. Not checked: a real iPhone, and sound by ear.

## Patches 9999 to 99991 (23 December 2026)

Applied to `upgraded/survivor-wave/index.html`. Do not rerun them.

- **9999_wild** (code in `parts/wild.js`)
  - `WILD`: each map has five creatures and a boss (`WILD.MAP`), drawn from `assets/looks/foes_<map>.webp`. `foes_all` holds what every map shares (jelly, Hornet Queen, blimp, nest, thief, power core, mech suit), `foes_giant` is Goliath, `foes_pets` the pets. Only the current map stays in memory. `WILD.B` holds one brain per creature; returning false falls back to the old walk for that enemy type. If a picture is missing, the old painter still draws.
  - `HAZ`: pools, lobbed shots, ground marks, shock rings, beams, stampedes. Every one shows itself before it hurts.
  - `KING`: boss moves per map. Below half health each boss adds one move and speeds up. `b.gone` means it cannot be hit (underground or in the sky).
  - `SUIT`: the mech suit, dropped at the wave of stage 2 and of the last stage but one. 15 seconds; a hit costs one second.
  - `ZOO`: first-meeting cards and the CREATURES page (saved in `survivorZoo`).
  - New stage goals `defend` and `thief`; a stampede once per stage from stage 2.
- **99990_icons** Every emoji is drawn by our own colour font, `assets/fonts/icons3d.ttf` (family `SVI`, one PNG per emoji). To add one: model it in `parts/art3d/icons.py`, run `pack_icons.py`, keep the emoji in the code. Pickups come from `assets/looks/loot.webp`. The kill counter is a sword, not a skull. The full-screen colour inversion on big hits is gone.
- **99991_light** `DECO` paints 3D grass, flowers, leaves, shells, snow and stones into the ground. `LIGHT` adds sun and shade per map. `PROPS.rnd` replaces `hash2` for scenery, because `hash2` only returns low numbers and the same trees kept coming up.
- **Rebuilding the art**: `creatures.py`, `icons.py`, `deco.py`, then `pack_creatures.py`, `pack_icons.py`, `pack_deco.py` in `parts/art3d`.

Checked for 9999 to 99991: all 183 Test Lab entries in WebKit and Chromium, every boss move by screenshot, bot runs against the old build. Not checked: a real iPhone, and sound by ear.

## Patch 99992: gear, player level and the five menu pages (23 December 2026)

Applied to `upgraded/survivor-wave/index.html`. Do not rerun it. Code in `parts/gear_items.js`, `parts/equip_core.js`, `parts/hub.js`, `parts/hub.css`.

- **Items** `GEAR_ITEMS`: 29 pieces in six slots. `st` is the base stat, `sk` is one skill for each of Good, Better, Excellent, Epic, Legend. Skill keys and their wording are in `FX_TXT`; what they do in a run is in `GX` (or `GEAR.apply`). A weapon item has `w`, the weapon a run starts with. `S:1` is top grade; six of them make the Armour of God set (`SET_GOD`).
- **An item in the save** is `{id,it,r,p,l}`: rarity 0 to 5, plus steps, level. Old saves have no `p` or `l` and load as +0, level 1.
- **Merging** (`GEAR.need`): three of the same up to Excellent, then spare pieces of the same slot for +1 and +2, then one of the same item for the next colour. Levels always come back as gold and blueprints. Changing an item moves the level to the new one.
- **HD** (localStorage `survivorHub`): player level and XP, rubies, blueprints, treasures, shop of the day, trials won. No real money anywhere, and no energy limit, on purpose.
- **TREA**: twelve treasures dropped by bosses. **TRI**: three trials per cleared chapter, built on the daily challenge rules (`dailyMod`).
- **Weapon parts** are a fourth kind of team item, `chip`.
- **HUB**: bottom bar (Shop, Gear, Battle, Challenge, Base), the Gear page with Evolve, Tech, Survivors, Pets and Collection, and merge. Evolve is the old Armory (`META`, `metaLv`), laid out by player level in `HUB.EV`. The old gear, team, armory, heroes and more windows are no longer opened. `HUB.open(page, sub, id)` goes anywhere, also from the end screens.
- `chapterMap` now gives each chapter its own place in the order; Wild Streets had never been used.
- **Art**: `assets/looks/gear.webp`, 103 pictures of 144 px. Model in `parts/art3d/gear_icons.py`, then `pack_gear.py`, then update the atlas list in the page (`GI_N`).

Checked: all 191 Test Lab entries and a tap-through of every page in WebKit and Chromium, portrait and landscape; a new player, an old save, offline; two 14-run bot careers (chapter 1 to 9, about one and a half runs a chapter). Not checked: a real iPhone, and sound by ear.
