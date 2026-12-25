# Sound: the global `A`

Owner: sound (`src/40_audio.js`, `src/41_*.js`, `assets/audio/`). Everything here may be called at any time:
before the first touch, before a sound has loaded, with a name that does not exist. It then does nothing. Nothing throws.
Calls are cheap (no allocation worth worrying about) and rate-limited per sound, so calling from `move()` is fine.

## The short version

```js
A.sfx.chop('carrot');              // one-shot, picks a variation by itself
A.loop('sizzle', 0.6);             // follows the value, call it every frame or only on change
A.loop('stir', speed01, 'batter'); // third argument: what is in the bowl / pan / jug
A.off();                           // end of a step, pause, leaving the screen: all loops fade out
A.sfx.chime(v, combo);             // the judgement (v 0..100)
A.sfx.medal('gold');               // the dish medal
A.music('home');                   // or leave it: music follows the screen by itself
A.dish('pancakes');                // optional: "this dish is next, get its sounds ready"
```

## Life cycle (already wired, nothing to add)

| call | when |
|---|---|
| `A.init()` | the first touch (99_boot.js does it). Again: harmless. |
| `A.unlock()` | every pointerdown (99_boot.js does it). Brings sound back after a call, Siri or another app. |
| `A.apply()` | after changing anything in `S.cfg` below |
| `A.off()` | fades every loop out |
| `A.dish(recipeId or array of step objects)` | when a dish is picked; loads those sounds first |

`A.c` is `null` until the first touch. Hiding the page pauses all sound and showing it again resumes it.

## Settings read from `S.cfg`

`music` 0-100, `sfx` 0-100, `amb` 0-100 (quiet kitchen background), **`voice` 0-100 (new; missing counts as 88)**,
`mute` true/false, `asmr` true/false (no music, kitchen sounds a little closer).
**`silentOk` true/false (new, optional; missing = false):** false = the phone's silent switch silences the game, as with any
well-behaved game; true = play anyway (iOS 17 and later). Good words for the setting: "Play sound when the phone is on silent".

## One-shots: `A.sfx.name(kind, opt)`

`kind` is optional everywhere. `opt` is optional: `{v:0..1 strength, p:pitch factor, x:-1..1 left to right, t:seconds from now}`.

**Prep**

| name | kinds | for |
|---|---|---|
| `chop(food)` | any ingredient id, or `hard` `crisp` `soft` `herb` `bread` | one cut that lands on the wooden board. carrot, potato, apple = hard; onion, cuke, lettuce, pepper = crisp; berry, tomato, avo, cheese, banana = soft; chive, basil = herb; bread, bun, sandwich, toast = bread |
| `peel()` | | one stroke of the peeler |
| `grate()` | | one stroke on the grater (there is a loop too) |
| `eggTap()` | | egg knocked on the rim, not broken yet |
| `crack()` | | the shell breaks |
| `eggOpen()` | | shell pulled apart |
| `plop(what)` | `egg` `berry` `dough` `water` `heavy` | something falls into the bowl or pot |
| `whisk()` | | one whisk stroke (loop: `whisk`) |
| `slap()` | | dough slapped on the board, one kneading push |
| `press()` | | cookie cutter, fork or finger pressed into dough |
| `fold()` | | fold a wrap, close a dumpling, tuck a towel |
| `skewer()` | | a piece pushed onto a skewer |
| `wash()` | | one rub under the tap (loop: `tap`) |
| `mash()` | | a soft squash |
| `drip()` | | one drop |
| `squeeze(what)` | `lemon` `sauce` `cream` | squeeze a lemon, a sauce bottle, a piping bag |
| `season(what)` | `salt` `pepper` `sprinkle` `flour` | one shake. Also understood: sugar, cocoa, cinnamon, icing (powder), seed, nut, choc, chive, herb, cheese (sprinkle) |
| `place(what)` | `soft` `bread` `leaf` `plate` `board` `pan` | put something down |
| `scrape()` | | spatula or knife scrape |
| `pour(what)` | `water` `milk` `batter` `syrup` | a short pour (loop: `pour`) |

**Cooking**

| name | for |
|---|---|
| `sizzle()` | food meets the hot pan: a short lively hiss on top of the loop |
| `flip()` | the pancake leaves the pan and lands (the landing is part of the sound: 0.45 s later; `flip('up')` and `flip('land')` separately) |
| `lid(open)` | pot lid on or off |
| `knob()` | stove knob click |
| `ovenDoor(open)` `cupboard(open)` `drawer(open)` `fridge(open)` | `true` opens, `false` closes |
| `timer()` | one tick of the kitchen timer |
| `ding()` | the timer rings: ready |
| `steam()` | a puff |

**Serving**

`plate()` set down on the table, `cutlery()`, `glass()` a glass set down, `napkin()` paper, `towel()` cloth, `bite(what)` (`crunchy` `soft`), `sip()`

**Feedback** (none of these is a jingle and none climbs a scale)

| name | for |
|---|---|
| `chime(v, combo)` | keep using this for every judgement. 90+ = soft clap and spoon, 70+ = wooden spoon tap, below = a soft pat |
| `good()` `great()` `perfect()` | the same three on their own |
| `clap()` | soft hand clap; `clap('few')` a handful of people |
| `mm()` | a pleased "mm", light enough for Chloe or Micah; `mm('big')` is the same from a grown-up taster (voice volume) |
| `giggle()` `ooh()` | children's voices, girls and boys mixed, so they fit whoever cooks (voice volume, rate-limited to one in 3 s) |
| `done()` | step finished |
| `star()` | a star lands on the result card |
| `medal(kind)` | `bronze` `silver` `gold`: a warm guitar or piano chord. `fan(stars)` still works |
| `pass()` | two hands clap when the phone changes hands |
| `gift()` | paper and a ribbon: something is unlocked |
| `coin()` | coins into a wooden box |
| `buzz()` | "not yet": a soft low knock, never a buzzer |

**Interface**: `tap()` `back()` `toggle(on)` `open()` `close()` `page()` `pop()` `whoosh()` `tick()` `bell()` (shop bell: a guest arrives)

## Loops that follow a value: `A.loop(name, value 0..1, kind)`

| name | value | kinds | stops |
|---|---|---|---|
| `sizzle` | heat: 0.1 quiet, 0.5 frying, 1 lively and spitting | | at 0 or `A.off()` |
| `simmer` (`bubble`, `boil`) | 0.1 still, 0.4 simmer, 0.7 boil, 1 rolling boil | | at 0 or `A.off()` |
| `oven` | hum | | at 0 or `A.off()` |
| `tap` | how far the tap is open (`water` works too) | | at 0 or `A.off()` |
| `mixer` | electric mixer speed; `blender` too | | at 0 or `A.off()` |
| `pour` | how strong the stream is | `water` `milk` `batter` `syrup` | at 0 or `A.off()` |
| `stir` | speed of the hand | `batter` `eggs` `dough` `salad` `beef` `pot` `smoothie` | by itself 0.2 s after the last call |
| `whisk` | speed of the hand | | by itself |
| `roll` | speed of the pin | | by itself |
| `knead` | speed | | by itself |
| `grate` `peel` `spread` `shake` | speed | | by itself |

`A.fill(0..1)` while pouring: the vessel fills up and the sound rises a little, as it does in a real jug.

## Music and voice

`A.music('home')`, `A.music('cook')`, `A.music('bake')`, `A.music('xmas')` (The First Noel and Deck the Halls, guitar, piano, soft sleigh bells), `A.music(null)`. Without any call the music follows
`document.body.dataset.screen` (`cooking` = a cooking tune, everything else = the home tune). After the first call with a name it is yours;
`A.music('auto')` hands it back. It ducks by itself under loops, medals and the voice.

`A.say('mm' | 'yum' | 'ooh' | 'giggle')`: voice clips; `yum` is one of the "mm"s, there is no spoken word anywhere. Unknown names do nothing and return `false`.

## For tests

`A.names()` gives `{sfx:[...], loops:[...], music:[...]}`. `A.info()` gives what is loaded, playing and any errors.

## Files

`assets/audio/*` are listed in `ChloesKitchen/files.json` (together with everybody else's files). `src/41_sounds.js` names them, and their names change whenever a sound changes, so **run `build.py` again after pulling new sound**; the engine finds them relative to `index.html`. Opened straight from disk without a server, the game runs but may be silent.

## Wanted

(Write here what is missing; sound looks at this list now and then.)

Delivered, 24 Dec: `wash` `mash` `drip` `gift` `pass` `giggle` `ooh`, the loop names `bubble` and `boil`, `A.music('xmas')`. `A.off()` is silent within 0.35 s.
Not delivered: a spoken "yum" (no natural recording found; `A.say('yum')` gives an "mm").
