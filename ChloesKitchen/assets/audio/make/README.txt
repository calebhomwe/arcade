How the sounds are made (nothing here is needed to play the game)
  sfx.py      the edit list: which piece of which recording becomes which sound
  lib.py      cutting, cleaning, loudness, the shared room, seamless loops
  band.py     an offline band of recorded instruments; songs.py holds the notes
  pack.py     puts everything into assets/audio/*.mp3 and writes src/41_sounds.js. After it, run ChloesKitchen/build.py
  credits.py  writes the sound part of CREDITS.md
  test/       plays every call and loop through the real mixer in Chromium and WebKit
Recordings are fetched by fetch.py (only clips marked CC0 in FSD50K's own metadata, see fsd_index.py); instruments are git clones, see CREDITS.md.
The scripts expect their working folder in CHLOE_SOUND (default /home/claude/work/chloe-sound).
