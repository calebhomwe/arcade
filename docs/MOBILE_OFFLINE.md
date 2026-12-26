# Mobile offline play

A player can save any phone-ready game and play it with no signal. Every game page has one **Save offline** button.
It works for the arcade's own cabinets and for the games hosted on the sibling sites (Pocket Arcade, Neon and
Playables). 102 of the 113 catalogue entries can be saved. The other 11 are Godot or Unity exports and separately
maintained builds, which keep their normal launch links.

## How a player uses it

1. Install the arcade on the phone: open https://calebhomwe.github.io/arcade/install.html and follow its steps for
   Safari on iPhone or Chrome on Android.
2. While online, open a game and tap **Save offline**. The button counts the files as they download and only says
   **Saved offline** once every file is on the device.
3. With no signal, open the installed arcade. Saved games show a **Saved** badge and appear on the **Saved offline**
   shelf, and they start as usual.

When a saved game changes, its button says **Update offline copy**.

## How it works

All of this account's GitHub Pages sites share one origin, `https://calebhomwe.github.io`, so they share Cache
Storage. Each site's service worker only controls its own path.

- **The arcade's own cabinets** (34): `assets/site.js` reads `assets/offline-manifest.json`, which
  `tools/build_offline_manifests.py` builds. It downloads every file into the `ca-games-v1` cache and checks that each
  one is present. The arcade worker (`sw.js`) answers from that cache offline. The cache name does not start with
  `arcade-`, so a shell update never deletes it.
- **Sibling-site games** (68: 37 Pocket Arcade, 25 Neon, 6 Playables): `offline-catalog.json` says which games each
  sibling site packages and how big each package is. The same button registers that site's own worker
  (`../<site>/sw.js`) and asks it to download the game with `OFFLINE_DOWNLOAD`. The worker fetches every file,
  checks its size and SHA-256, and keeps it in that site's own caches. Offline, the arcade's `play.html` is served by
  the arcade worker, and the game frame (`../<site>/...`) is served by the sibling worker. These downloads have no
  remove action. They stay until the browser's site data for the arcade is cleared, and the button says so.
- **Shared-origin rule**: no worker may delete another site's caches. The arcade worker clears only its own
  `arcade-v*` shell caches, so Pocket Arcade's `arcade-hub-mobile-*` packages and `ca-games-v1` survive a portal
  update.
- **Fixed 23 December 2026** (the new worker only removes its own caches). Before: `Nistar/sw.js` deleted every cache except its own when it activates, so
  opening Nistar can wipe every saved game on this origin. AGENTS.md says not to touch NISTAR, so this branch does
  not change it. The one-line fix, evicting only Nistar's own caches, is described in issue #15.

## Rollout order

Merge and deploy the sibling sites first: `arcade-hub`, `neon-game-arcade` (default branch `master`) and
`playables`, each on branch `offline/mobile-downloads-20261028`. Then merge this one. Until a sibling site is
deployed with its worker, saving one of its games fails with "Save failed — retry" and nothing else breaks.

## Keeping it up to date

After a sibling site changes its offline packages, regenerate the catalogue, with the sibling repositories checked
out beside this one or in a folder you name:

```sh
python3 tools/aggregate-mobile-offline.py --siblings ..
```

CI (`.github/workflows/mobile-offline.yml`) runs the PWA gate and checks that `offline-catalog.json` lists exactly
the catalogue's games.

The full check saves one game from each source, shuts the server down, reopens each game cold, and exits non-zero
if any save, offline launch, shelf entry or page fails:

```sh
PLAYWRIGHT_MODULE=/path/to/playwright/index.mjs node qa/offline/saves-e2e.mjs <folder holding arcade, arcade-hub, neon-game-arcade and playables> qa/offline-results
```

## What has not been tested

- No physical iPhone or Android phone has been tested. The end-to-end check runs in Chromium at phone size.
- WebKit (Safari's engine) runs only in the sibling sites' CI, not in this end-to-end check.
- Storage eviction under memory pressure, and audio unlock after a cold offline start.
