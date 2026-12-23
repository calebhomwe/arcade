# NISTAR: Heaven's Grace

Rebuilt 23 December 2026 at the owner's request. Live at `Nistar/`. Source and tools: `calebhomwe/nistar-heavensgrace`, folder `rise/`.

- `index.html` screens and styling, `ui.js` flow and saves, `game.js` judging and drawing, `gl.js` WebGL2 stage and road, `atlas.js` note and effect pictures, `audio.js` music clock.
- `songs.json` holds eight songs with four charts each, the beat map, loudness per beat and a fingerprint of each recording.
- `classic.html` is the previous version, with its chart editor and song upload. It plays its songs from `audio/`.

## Why the notes line up
- Charts come from the recordings (`rise/tools`: `an.py`, `beats.py`, `feat.py`, `gen.py`, `build.py`). 97 to 100% of notes sit within 30 ms of an attack in the song. The old version laid fixed patterns over one tempo and was 40 to 85 ms off on most songs.
- Browsers unpack the same mp3 up to 25 ms apart. `AU.align` compares the unpacked song with its fingerprint and corrects this.
- The song position comes from the audio clock. Players can set their own offset by ear, or accept the fix offered on the result screen.

## Changing it
- Edit in `rise/`, copy the files to `Nistar/`, then run `python3 rise/tools/build_sw.py <path to Nistar>` so phones pick up the new version.
- Saves are in `localStorage` under `nistar2`.
- Two song files in the source repo differ from the good copies: `燈火回転裁決.mp3` there is silent after 66 seconds. Use `rise/audio/`.

Checked: all 32 charts to the end, simulated touches in real time in WebKit and Chromium, portrait and landscape, offline. Not checked: a real iPhone, and sound by ear.
