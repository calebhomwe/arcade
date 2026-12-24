# Handoff: Caleb's Arcade (work state as of 2026-10-01; repo facts re-checked 2026-10-04)

For the next agent (or person) picking this up. The work described was done and tested up to 2026-10-01 (live site checked then); game counts, file names and repo layout were re-checked on 2026-10-04. Anything marked **not verified** was not. `main` has had commits from other sessions since (look at `git log`): check whether an item below is already done before redoing it.

## The goal
Caleb's little sister plays the arcade on an iPhone. Her verdict on the old version: some games work; Claire's Big Life "stays fixed on one angle and doesn't look appealing"; others "don't work, freeze, look super lame and poor". Caleb wants to review the result in a YouTube video, so it must be genuinely good and honestly described. Caleb's target look is the rich, warm-lit, textured look of his key art (`calebs_farm/ref_01..04.png` in the `claires-big-life-adventure` repo), **not** flat cartoon with thick outlines. Games also need real progression (levels, unlocks, daily goals, a reason to come back), not just a loop.

## Where things live
Live site: <https://calebhomwe.github.io/arcade/> (iPhone list: `?view=iphone`, profile Trophy Room: `?view=trophies`). GitHub Pages deploys from `main`; a deploy takes a few minutes (the arcade one is slowest), so check a file such as `assets/profile-core.js` returns 200 before testing the live site.

| Repo (calebhomwe/) | What it holds | Games in catalog |
|---|---|---|
| `arcade` | portal (`index.html`, `play.html`, `assets/site.js`, `assets/arcade-sdk.js`, `assets/profile-*.js`), local games (one folder each), Godot builds, all harnesses and QA | 41 local |
| `arcade-hub` | "Pocket Arcade": single-file games in `games/*.html` plus shared kits in `games/kit/` and assets in `games/assets/` | 37 |
| `neon-game-arcade` (default branch `master`) | neon games, `games/skywalker-playables/*` (sky-* games), `games/kit3d/` | 25 |
| `playables` | Crowd Clash, Bridge Rush, Helix Drop, Rung Runner, Snake Clash, Volt Dash (three.js, `lib3d/`) | 6 |
| `bloxburg-town` | one game | 1 |
| `html-games` | older copies of some hub games; only mirror there if the copies were byte-identical | n/a |

The portal never hosts external games: `catalog.js` points `src` at `https://calebhomwe.github.io/<repo>/...` and the play page embeds it in an iframe. So **a game change goes live when its own repo's `main` deploys**, not when `arcade` does.

`catalog.js`, `assets/game-meta.json`, `sitemap.xml` and the game counts in `index.html`/`play.html`/`manifest.webmanifest`/`README.txt` are **generated**. After adding, removing or retitling a game, or editing `qa/standard/meta/<id>.json`, run:

```
python3 tools/game_meta.py && python3 tools/build_catalog.py
```

The harnesses read `assets/game-meta.json` (not the per-game meta file directly), so forgetting this makes tests tap the wrong place. `tools/inject_sdk.py` puts the arcade SDK (and the Godot pixel-density shim) into local games; run it after re-exporting a Godot build.

## How to run and test
Clone `arcade` and the sibling repos **next to each other** (the harness maps `https://calebhomwe.github.io/<repo>/` to `../<repo>/`). Serve the parent folder: `cd <parent> && python3 -m http.server 8765`; games open at `http://localhost:8765/arcade/<Folder>/index.html`.

Harnesses (all in `qa/harness/`, Playwright, `npm i` there first; read `qa/harness/README.md` and `HEALTH.md`):
- `standard.mjs` the 25-check game standard (`GAME_IDS=a,b REPORT_DIR=...`).
- `iphone.mjs` does it load, fit a 390x844 touch screen, and start on a tap. `ENGINE=webkit` for the Safari engine.
- `sdk-test.mjs` the SDK and rotate-card tests. `profile-test.mjs` the profile layer.
- `health.mjs` and `progression.mjs` freeze/stall/jank/leak and progression grades. Results in `qa/health-results/`; ranked list in `docs/HEALTH_REPORT.md`.
- CI on a PR runs `playtest (0-3)`, `check (0-7)`, `sdk`, `diagnostic`; it takes about 25 minutes and a shard has a 25-minute timeout.

Playbooks for look, feel, progression and iPhone reliability, with tested snippets and demos: `docs/playbook/` (`LOOK.md`, `LOOK_REALISTIC.md`, `FEEL.md`, `PROGRESSION.md`, `IPHONE.md`, `VIDEO_NOTES.md`). Progression design: `docs/PROGRESSION.md`.

## What was done in this round
- **Portal profile layer** (no game changes needed): 50 levels, daily streak with a rest day, 3 daily quests, 57 badges, cosmetics, Trophy Room, export/import code, all on-device (no accounts, leaderboards or purchases; break nudges). SDK additions: `ArcadeSDK.profile.*`, input heartbeats, a "Play anyway" button on the turn-sideways card, 44 px pause button and a theme API for the pause sheet.
- **Rebuilt games** with progression and a warmer look: kids/learning (Balloon Bust, Word Fishing, Math Miner, Word Dungeon, Quiz Tower; hub Whack-a-Mole, Memory Match, Bubble Pop, Simon Says, Word Scramble), 3D (Hole Grind, Helix Smash, Stack Ball, Hole Swallow, Crowd Clash, Bridge Rush), action (Flappy Flight, Dino Dash, Knife Hit, Brick Breaker, Snake, SurvivIO, Survivor Wave load fix), idle (Idle Empire, Farm Idle, Tap Monsters, Farm Harvest, Idle Miner), puzzle (Block Blast, 2048, Tic Tac Toe, Connect Four, Minesweeper, Snake Clash).
- **Testing the old way was wrong:** emulated Chromium cannot catch Safari problems, so a real WebKit engine was added to the harness. Findings: 99 of 107 games start in it; the other 8 are heavy Godot builds.
- **Removed** at the owner's request: the 65 MB Godot "Claire's Big Life Adventure" (its own repo is untouched).
- **Godot builds** got a pixel-density cap, loading bar and crash message (`assets/godot-dpr-shim.js`). They are still labelled "Best on a computer" on iPhone.

## Open work, roughly in priority order
Independent critics (reports in `docs/handoff-reports/crit_C1..C5.md`) scored the rebuilt games 5 to 8 on look and found **no dead ends or crashes** in what they played. Builders fixed most of each critic's top items; what remains:

1. **Verify on real devices.** Nothing here was tested on a real iPhone or Android phone. Unverified: Apple/Android GPU speed, memory kills, audio unlock, multi-touch drags, haptics. The "Safari engine" used is Playwright's Linux WebKit, which also crashes on any audio element in a machine with no sound card (the harness stubs audio).
2. **Survivor Wave** (the game the sister found frozen): loading it directly in Playwright WebKit crashes the page; the original file does too and the harness run passes. Cause not found. Needs a real iPhone.
3. **Load-time freezes** still reported by `health.mjs` (some are software-GL artefacts on the test machine; ranking and caveats in `docs/HEALTH_REPORT.md`): Clean House, Dominion, Critter Rush 3D, Helix Drop, Rung Runner, Crowd Clash.
4. **Progression gaps:** the health report lists games that save nothing (P0) or only a best score (P1); idle games' standard-check fails (resume after pause x3, cheat codes C01 x3) were never resolved.
5. **Look gap versus the key art** (critic scores 5 to 7): 3D games need warmer light and real texture (Crowd Clash closest, Bridge Rush flat), the hole games' props swamp a tiny hole, Stack Ball's first platforms have black discs, Bridge Rush HUD pills and Graphics button clip, hub 3D title screens are flat. `docs/playbook/LOOK_REALISTIC.md` has tested recipes.
6. **Idle games share one engine, one plot and one lake**, so they feel like reskins; Mini Mart is still a POS-style shop (emoji art, receipt modal, unclear Day 1 goal) though its bank no longer goes negative.
7. **Smaller:** Block Blast raises Best while undo is still possible; Word Dungeon menu buttons are about 34 px tall on a landscape phone (target 44); Math Snake was never rebuilt; Snake Clash is still a slim snake on a dark lawn; Minesweeper cells are about 41 px.
8. **Godot builds** are far too big for phones: La City about 1.9 GB and Swellrider about 1.4 GB in a test browser, against roughly 300 MB where iPhone Safari starts reloading pages. Cutting assets is the only fix; the other four (Heat Firm, City Builder, Tidebreak, Tidebreak World Tour) are possible candidates after a real-iPhone check.

## Decisions waiting on the owner (do not decide for him)
- **Which "Claire"** did he mean by "remove the big Claire one"? The Godot game was removed. The pet game *Claire & Pip* is still listed with the card title "Claire's Big Life"; it could be retitled "Claire & Pip" or removed.
- **Claire's Farm** (`ClaireFarm/`, a new three.js phone edition with orbit camera and progression): playable and tested, but its look is about 4.5/10 against the key art, so it is **unlisted**. The `add('claire-farm', ...)` lines in `tools/build_catalog.py` are commented out; uncomment and regenerate to list it.
- **Surf game** (`swellrider-godot`): six rounds of mesh-and-sprite waves stalled at critic scores around 6. Options: screen-space fluid rendering, a baked Blender Mantaflow wave, UE5, or accept a stylised look. Not started.
- **Meshy** (3D asset generation): the account balance was 0 when last checked, so no new Meshy models. Either a new API key or finished GLBs placed in `calebhomwe/claire-assets`. No keys are in any repo; ask him, do not guess.
- **Summit Line freeze**: the 28 s block was software-GL starvation on the test machine (see `docs/handoff-reports/FR1.md`); an optional patch to `SummitLine/js/main.js` (pre-render once behind the loading screen) is written but untested. Summit Line and Kingdom Defense game code is the owner's: hooks only unless he says otherwise.
- **PR #2** (Word Dungeon renamed "The King's Locks") is open on `claude/screenshot-testing-error-fixes-rjinem` and was written against the old Word Dungeon, which was rebuilt since; expect conflicts. The Copilot draft PRs (hub #5, neon-game-arcade #3, playables #3) are unmerged and may duplicate this work.

## Rules the owner set (still apply)
- NISTAR was rebuilt at the owner's request (23 December 2026, `docs/NISTAR.md`). Do not touch the Godot Heaven's Grace or either Chef Chloe. Keep faith/Bible content as it is. Do not overwrite Kingdom Defense or Summit Line game code (additive hooks only).
- Real free assets only (CC0 or licensed, recorded in each game's `LICENSES.md`); no placeholder primitives standing in for art. Never print or commit a key (ElevenLabs and Meshy keys exist outside the repos).
- Chili Firm keeps its "weed firm x Wiz Khalifa style but with hot chilli" vibe. Learning games stay correct (no answer-giving cheat codes).
- Be honest in reports and in the video: say "no real iPhone yet" until there has been one.

## Traps that cost real time
- A test machine with 4 cores and heavy load makes software WebGL look like a 30-second freeze. `health.mjs` now subtracts sync GL calls and marks those rows "software-GL artefact": do not chase them as game bugs. Frame rates measured there mean nothing.
- Playwright's `tap()` waits for the element to hold still and fails on pulsing Play buttons; use the `fingerTap()` helper pattern in `iphone.mjs`.
- Builders overclaim: critic scores were 0.6 to 1.9 points lower than builders' own, every round. Have someone who did not build a game play it before believing a score.
- Do not run several browsers at once on a small machine; queue them.
- A game's `qa/standard/meta/<id>.json` change does nothing until `game_meta.py` and `build_catalog.py` are re-run.
- A Pages deploy on `main` re-runs CI on every push to a PR branch; batch your pushes.

## Round 2026-12-01 — the install path, and games that would not start in WebKit

Owner asked for the games to be playable and testable on an iPhone, and for
Claire's game to be included. What shipped (commits `fd6dcbb`..`a9c205a`):

**Install path.** `install.html` (live at
<https://calebhomwe.github.io/arcade/install.html>) gives iPhone / Android /
desktop steps, an installed-state banner, a QR code, copy-link and an honest
offline note. It is linked from the chips, the rail and the footer through
`tools/portal_shell.py`, so a catalog rebuild keeps it. `sw.js` is
`arcade-v15-install` and precaches the page, its CSS and the QR. A shareable
card is at `../install-card.png` (not in the repo).

**Games that died on one line.** Critter Rush, Critter Rush 2D, Neon Dash and
My Mini Mart built `new AudioContext()` unguarded during init. This box's
WebKit has no audio device, the constructor threw, and the throw aborted the
rest of setup, so the title screen never became playable. All four now build
the context in a try/catch and run silently without it. In `arcade-hub`, the
same guard (`safeAC()`) went into 14 games and is deployed; colour switch,
merge blocks and sudoku were NO and are now READY.

**My Mini Mart on a phone.** It was a 1280 px desk stage (960 canvas + 320
panel) clipped at 390 px. It now stacks: canvas on top, store manager below,
toast and hint clear of the HUD.

**Claire's Farm is listed.** It was complete but commented out of the catalog
pending a look pass. Now `claire-farm` is in the catalogue, featured and new,
with its world labels clamped inside the viewport (Chicken coop projected to
x=-84 on a 390 px screen). WebKit iPhone 13: READY, loads in 184 ms, plays,
no errors, no overflow.

**Verified numbers.** `qa/iphone-results/iphone.json` (WebKit, iPhone 13):
107 games with a result, **100 READY, 0 CHECK, 7 NO**. The seven NOs are the
six Godot engine builds and Bloxburg's Unity build: heavy engine exports,
labelled "Best on a computer", deliberately not on the iPhone shelf.
`catalog.js`: 113 games, 100 iPhone-ready.

**Offline proof.** `qa/harness/offline-check.mjs` serves the repo on
localhost, loads the shelf, opens High Nest, stops the server and reloads
both. WebKit: shelf renders offline, High Nest boots to its title screen with
a live canvas, no page errors. Cold offline boot takes ~9 s because
navigations are network-first; the screenshots are in `qa/offline-live/`.

**Save offline (explicit download).** `tools/build_offline_manifests.py` walks
every phone-ready local cabinet and writes `assets/offline-manifest.json`
(34 games, 69 MB total, largest Summit Line 12.8 MB). The play page has a
**Save offline** button: it fetches the package into the `ca-games-v1` cache,
shows `Saving n/total`, verifies every file, then says `Saved offline` and
records size and date. Tapping a saved game removes the copy; a missing copy
reads `Save again`. The cache name deliberately avoids `arcade-*` because the
portal worker deletes those on activation. `offline-check.mjs` proves the
whole path: save High Nest, stop the server, reload the play page, iframe
boots with a live canvas. Live WebKit run on 2026-12-01: button `Save offline`
→ `Saved offline`, one cached entry, record written, no page errors.

One offline dead end was found and fixed the same day: `play.html?g=<id>` is
a different URL for every game, so after the first session (when the SW did
not yet control the navigation) an uncached play URL fell through to
`index.html` and dropped the player on the shelf. `arcade-v18-nav` now falls
back to the cached play document with `ignoreSearch`, so any saved game opens
from the shelf offline. The check drops the exact play URL from the cache
before going offline to prove the fallback rather than the cache entry.

The button quotes the package before a byte moves - `Save 13 MB` - and the
Saved view totals what is on disk (`- 40 KB on this device`). Verified in
WebKit: High Nest reads `Save 40 KB`, Summit Line `Save 13 MB`, and after
saving the view header reports the total.

Downloads are visible in the shelf: saved games carry a green **Saved**
badge, the chips/rail have a **Saved** view (`?view=offline`) listing them
with a count, and the empty state explains the button. Removing a copy
from its game page updates both. Verified in WebKit: empty state → save
High Nest → one tile with badge → remove → empty again.

The largest local package was exercised too: Summit Line, 59 files and
13.4 MB, saved in 6.7 s and booted offline to its title screen with a live
canvas (qa/offline-live/summit-offline.jpg).

**Saved copies can go stale, and now say so.** The manifest gained a content
`stamp` per game (SHA-1 over path + bytes). A saved record stores the stamp it
was downloaded at; when a deployment changes a game, the button reads
**Update offline copy** instead of "Saved offline" and a tap re-downloads the
package (cache hits are skipped on a first save, forced on an update).
Verified in WebKit by injecting a new stamp: the label flips, the tap
re-downloads and the record takes the new stamp. Records saved before stamps
existed are treated as current, not stale.

**Out of date since 23 December 2026: Nistar's new worker only removes its own boxes.** Before that, Nistar was not offered for download on purpose. Its own service worker
deletes every cache on the origin when it activates, so the portal cannot
promise a saved copy survives a Nistar session. Scoping that cleanup to `hg-*`
is a one-line fix but NISTAR is on the owner's do-not-touch list; ask first.

**Look pass, 2026-12-01.** All 100 ready cabinets were captured in Chromium at
iPhone 13 size (218 frames; sheets 1-4 and `stats.json` are in
`qa/look-chromium/`). WebKit cannot be trusted for WebGL stills on this host,
so Chromium carried the visual review with WebKit carrying the verdicts. No
blank or dead canvas appeared in the set. What the sheets did show:
- Clipping that looked broken at 390x664 (browser-chrome height) disappears at
  390x844 (installed height): checked hangman and merge blocks, zero elements
  past the viewport.
- **Claire & Pip** was 30 px wider than a phone. Two causes: `#fit` was a
  shrinking flex item while its 420 px stage was not, and `fitStage()` was
  only ever called on resize, so a page that never resized showed the stage
  unscaled. Fixed with `flex:none`, an initial `fitStage()` call and a `load`
  listener. WebKit at 390x664 and 390x844: overflow 0, READY.
- **The harness was measuring overflow wrong.** It took
  `max(html.scrollWidth, body.scrollWidth)`, but `body.scrollWidth` reports a
  transformed child's *pre-transform* layout box: a 420 px stage scaled to 390
  read as a 30 px overflow. It now uses `documentElement.scrollWidth` only,
  which is the surface that actually scrolls.
- `sneaker-drop` and `summit-line` produced 0-byte screenshots in the Chromium
  sweep while their verdicts were READY; recaptured cleanly in round 3.

**Install tip on the shelf.** Safari never fires `beforeinstallprompt`, so a
first visit from an iPhone now shows one dismissible line at the bottom
("Keep the arcade one tap away") pointing at `install.html`. Dismissal is
stored under `ca_install_tip`; installed launches and `play.html` never show
it. Verified in WebKit at iPhone 13: appears, 370 px wide, no overflow,
dismiss persists across reload, absent on the play page, no page errors.

**Still open.** No physical iPhone has run this (the harness is Playwright's
WebKit). PR #11 (per-game offline downloads, 99 packages) is still open and
still unverified in a browser; it bundles ~99 MB and needs the three sibling
PRs deployed first. The Godot/Unity builds need asset cuts before they belong
on a phone. The install page claims only what was measured: shell offline,
visited games offline, the largest 3D builds need a connection first.

**Two traps added this round.** (1) A blind `safeAC()` insert at the top of a
game's first inline script broke the `importmap` in 14 arcade-hub games and
blanked every three.js scene until repaired; script injection must target a
real `<script>` tag, and import maps must be parsed in a check.
(2) Playwright's WebKit is unreliable at capturing WebGL frames on this host
(rendered one run, flat the next, same page). Verdicts are unaffected; visual
judgement of 3D needs `probe.mjs` or Chromium. Measurements and ruled-out
causes are in `qa/harness/README.md`.

**Suite receipts, 2026-12-01 (WebKit, iPhone 13).**
`profile-test.mjs`: **155 passed** — profile, XP, streak, quests, badges,
backup codes, trophy room, play-time heartbeats, cheat blocking, reduced
motion, zero page or console errors. `sdk-test.mjs`: **all passed** — pause
freezes frames/timers/clocks/animations, resume without a jump, mute, audio
missing, pause keys, landscape rotate card and "Play anyway", 44 px pause
button. `pwa-check.mjs`: 0 failures. Live: `arcade-v20-size`,
`Save 13 MB` on Summit Line, service worker controlling.

**Phone home puts games first (2026-12-01).** The profile/quests card filled
the first 664 px screen, so a child saw no game before scrolling. At <=760 px
the card now renders under the featured shelf. Phone: feature at 181, card at
668, no overflow; desktop unchanged (card 224, feature 627). `profile-test`
re-run after the change: 155 passed.

**The 25-check standard, sampled (2026-12-01).** Eight games
(high-nest, market-merge, mini-mart, summit-line, claire-farm, claire-pip,
crumb-crown, my-mini-mart): 143 PASS, 21 FAIL, 35 REVIEW, 9 N/A. The failures
are concentrated in the two newest cabinets:
- Crumb & Crown: no `onRestart`/`onExit`/`onTutorial` hooks (falls back to a
  reload), no results scene, reduced motion ignored, no cheat codes in meta.
  Its quantity buttons were 23 px tall with 11.5 px labels — now 44x40 with
  12.5 px text, and the "Upgrades" label is 12 px, so U13 passes.
- My Mini Mart: same restart/exit/results gaps.
Both were then brought to **0 FAIL**: real `onRestart`/`onExit`/`onTutorial`
hooks that act in place (restart refreshes the room / reopens the store, exit
shows a title card), three working cheat codes each (Crumb: GOLDENRUSH,
SUGARHIGH, FRESHBATCH; Mart: BIGTIP, RESTOCK, RUSH), a
`prefers-reduced-motion` block in both, and `features.results` in meta
explaining why neither has an "over" scene (U11 stays REVIEW, the honest
verdict for an endless game). My Mini Mart's footer buttons went 30 → 40 px
and its 11 px labels to 12 px. Everything else sampled was already green.


**New tool.** `qa/harness/probe.mjs <path> <outdir> [seconds] [--tap=sel]`
loads one page in WebKit at iPhone 13 size, reports page errors, failed
requests, overflow and every clipped `#ui` element, and writes before/after
screenshots. It found the Claire label and measure My Mini Mart.



## Claire's Little Meadow, 24 December 2026: new farm and town

Same source branch (PR #7, still not merged: the owner decides). The farm and town were rebuilt from Tidewick, the owner's town game: painted lanes, 20 workshops and places, land to open, a stall, cart trips, helpers. Details are in that repo's `docs/HANDOVER.md`. 70 MB in all.

## Claire's Little Meadow, 23 December 2026
`upgraded/little-meadow/` is the web export of `calebhomwe/claires-big-life-adventure`, branch `claude/feel-pass-2026-12` (PR #7, not merged: the owner decides). To update it: export, run that repo's `tools/web_postexport.py OUT`, copy OUT here. See `docs/HANDOVER.md` in that repo.
