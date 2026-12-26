# Chloe's Kitchen

A hands-on cooking game for one finger, upright and sideways, offline. A dish is a run of short close-up steps; each is
judged the moment it ends, and the dish ends in a medal and somebody tasting it. Nobody ever fails.

## Build

    python3 ChloesKitchen/build.py

joins `src/` into one `index.html` (code, styles and the two fonts are inside) and lists every picture and sound in
`files.json` for the offline cache. Run it again after new art or sound. Pictures and sounds stay in `assets/`.

| file | what |
|---|---|
| `00_util` `10_save` | helpers; the save (`chloeKitchen_v2` in localStorage, the owner's key) and the migration from older ones |
| `20_data` `22_recipes` | names, people, chapters, season, menus, shop; the first 30 dishes (six more are in `88_dishes2`); the pantry of the day; the step planner |
| `48`-`93` additions | `84_stage` dressed worktop, waiting ingredients, spills, helper hand; `85_food` painted food with body; `86_more` contact sounds and grades, the big finish, Dinner rush, the daily helper job; `88_dishes2` six dishes |
| `30_*` `31_*` | art (see `src/ART_API.md`) |
| `40_*` `41_*` | sound (see `src/AUDIO_API.md`) |
| `45_guard` `46_paint` | stand-ins: whatever sound or art has not delivered is replaced by something close. A rendered picture takes over by itself |
| `50_ui` `60_screens` `62_pantry` `64_result` | sheets and toasts; the menus; the pantry table; the finished dish and menus being served |
| `70_canvas` `80_cook` | the stage (layout, sparkles, helpers) and the cooking engine |
| `90_prep` `91_mix` `92_heat` `93_finish` | the 29 kinds of step |
| `95_qa` `99_boot` | the self-test; start-up |

## Add a dish

One entry in `RECIPES` (`src/22_recipes.js`): `id`, name, `need` + `tool` (what finds it on the pantry table, must be
unique), `who` it is for, `rw` coins, and `steps`. Add the id to a chapter in `CHAPTERS` (or a season). `alt` on a step is
the same moment done another way, used every second time; `plus` are extra steps for the Chef's way (opens with gold).
A picture called like the id is asked of art; until then add a painter to `DISHP` in `46_paint.js`.

## Add a kind of step

An entry in `STEPS` and `TIPS` (`20_data.js`), an icon, and `STEP.name = (cfg, K) => ({...})`. The parts are explained at the top of
`80_cook.js`: `upd draw down move up q hand bot`. `hand` is the hint, `bot` says where a good cook's finger would be:
the self-test and the browser tests play with it, so a step without a working `bot` cannot slip through.
Lay everything out from `geo('board' | 'bowl' | 'pan' ...)` and `K.z` (size), check `K.land` for sideways, and never end a step with nothing.

## Seasons

`SEASONS` in `20_data.js`: `from` and `to` are month*100+day. Christmas runs from 1 December to 6 January. `?day=2026-12-24` in the
address pretends it is another day, for testing.

## Self-test

Settings, long press on the version number, or `?qa=1`. It plays every step (easy and hard) and every dish (first time, second
flavour, Chef's way) without drawing, and never touches the save. Browser tests with real touches are in the
workshop folder `chloe_tests/` (`accept.py` runs everything).

## Extras
- After a dish: a short finish (tap for the last touch, or it happens by itself), then a photo kept in the Book under Photos.
- Dinner rush (home): 3 to 5 neighbours, two steps each, no clock. Tips are paid once in full per day (up to 40), then up to 10.
- Helper job (home): do one kind of step well twice in a day for 30 coins.
- `tests/allsteps.py [--land] --sheet=file.jpg` pictures every kind of step on one sheet.
- `tests/play_more.py` plays the rush, the finish and the helper job by real touches, upright and sideways.

## Fonts

Baloo 2 and Nunito, SIL Open Font License, from npm `@fontsource-variable`; licences in `src/fonts/`.
