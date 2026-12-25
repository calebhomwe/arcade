# ART_API: what the art side gives you

Owner of this file: art. Need something else? Add a line under **Wanted** at the bottom.

**Names never change. Pictures get better behind them.** Everything below can be called today: a picture that is not
rendered yet draws a simple painted stand-in, so nothing ever crashes or shows an empty hole.

Units are CSS pixels on a canvas that already has its DPR transform (as `gx`/`bx` do). `x,y` is the **centre** of the
picture unless said otherwise. `t` is seconds. All functions are safe to call every frame.

Two cameras are used, so things sit together properly:
- **work view** (board, pan, bowl, tray, worktop): looking down at about 62 degrees. A circle on the table is an ellipse `ry = 0.88 * rx`.
- **front view** (dishes, stacking, glasses, people, icons, pantry): looking down at about 24 degrees. A circle is `ry = 0.41 * rx`.
Light always comes from the upper left.

---

## 1. Loading

```js
ART.need('core')                 // Promise. Packs: core, chloe, family, neighbours, kitchen, pantry, xmas, outfits, or any recipe id
ART.need('tomato.whole','pan')   // or single names, mixed freely. Never rejects.
ART.has('tomato.whole')          // true once the real picture is there
ART.progress()                   // 0..1 of everything asked for so far (for a loading bar)
```
`core` loads by itself at start-up. Call `ART.need(recipe.id)` when the player opens a recipe card, and `await` it (with a
2 second cap) before the first step. Pictures are also fetched on first draw, so forgetting `need` only means a stand-in
for a moment.

## 2. Pictures

```js
ART.draw(c, name, x, y, w, o)    // centred at x,y, w wide; height follows. Returns the height drawn.
   // o: { h, rot, flip, a, sx, sy, ax, ay, lift, shadow }
   //   rot radians, a alpha, sx/sy squash and stretch about the anchor, ax/ay anchor 0..1 (default .5,.5)
   //   shadow: true draws its soft contact shadow; lift: px held above the table (shadow slides away and softens)
ART.size(name)                   // { w, h, r }  r = h / w
ART.url(name)                    // for <img src> or CSS
ART.html(name, {px, cls, alt})   // '<img ...>' px = height in px
ICON(name, px, cls)              // '<img class="ic ...">' square menu symbol, px default 28
```

## 3. Icons (`ICON('home', 28)`)

menu: `home map book kitchen chef settings back next close check plus minus lock info help play pause replay camera gift calendar`
sound: `sound mute music`
rewards: `coin star star0 heart heart0 trophy crown medal.gold medal.silver medal.bronze ribbon strawberry sparkle flame clock target bolt palette leaf`
gestures (one per kind of step): `slice peel grate crack mix knead roll cut fill fold skewer fry flip pot pour shake decor stack bake blend serve spread wash pick taste`
switches: `relax assist vibrate`
shop: `knife pan blender oven plant runner curtain cat lamp apron hat`
worlds: `world.home world.bakery world.cafe world.burger world.italy world.tokyo world.tropical world.grand`
any dish or ingredient name works in ICON too: `ICON('pancakes', 56)`, `ICON('tomato', 40)`.

## 4. People

**The player is Chloe or Micah.** Every drawing of the player takes `cook`: `"chloe"` (default) or `"micah"`. The helper on
screen is always the other one. Both have the same poses, faces, outfits and hats.

```js
PERSON.html('player', {cook, pose, face})        // the one who cooks: cook given here, else S.cook, else "chloe"
PERSON.html('helper', {cook, pose, face})        // the other one, from the same `cook`: cook:"micah" draws Chloe
PERSON.html('micah', {...})                      // or simply by name: chloe micah claire grandma ...
```
```js
PERSON.html(who, o)              // HTML string with its own idle motion (breathes, blinks). Put it in a sized box; it fills the height.
PERSON.set(el, o)                // change pose/face of one made by PERSON.html without rebuilding: PERSON.set(box, {face:'wow'})
PERSON.draw(c, who, x, y, h, o)  // the same on a canvas; x = middle, y = FEET line (or waist line for 'bust'), h = height. Pass o.t = seconds.
PERSON.head(who, face, px, o)    // HTML string, round portrait for chips, buttons ("Who is cooking?") and speech bubbles
PERSON.other(cook)               // "chloe" <-> "micah"
```
`o`: `{ cook, pose, face, view:'full'|'bust', flip, talk:true, outfit, hat, t }`

who: `player helper chloe micah claire grandma grandad` and neighbours `rose` (florist lady) `sam` (postman) `mia` (girl next door) `ben` (baker)
poses, Chloe and Micah: `hello cheer think taste encourage proud spoon give pray` (others: `stand cheer taste`; an unknown pose falls back to the nearest)
faces, all: `happy joy wow think yum oops wink proud` plus blink and talk, which run by themselves
  judgement to face: perfect = `joy` (pose cheer), great = `happy` (pose encourage), good = `wink`, oops = `oops` (pose think, always kind, never sad)
outfits, both: `strawberry` (Chloe wears it from the start) `ocean` (Micah wears it from the start) `vanilla mint lavender cocoa denim rainbow xmas`.
  Leave `outfit` out and each wears his or her own.
hats, both: `chef` (free) `beret bandana cap berryhat party santa none`

`chloe(theme, hat, cook)` from the prototype still works and returns the new pictures.
`ART.hand(c, gesture, x, y, s, t, {cook})`: the hint hand has the sleeve colour of the cook.
Icon `two` shows both of them together.

## 5. Scenes (full-screen close-ups, upright and sideways)

```js
const g = SCENE(c, kind, w, h, o)   // paints the whole stage and returns where things are
const g = SCENE.geo(kind, w, h, o)  // the same numbers without painting
   // o: { cx, cy }  0..1, where the middle of the action goes (default .5, .5)
   //    { r }       wanted half-width of the action in px (it is enlarged if needed to cover the screen)
   //    { xmas:true }  fairy lights and greenery
```
The middle of the action always fits in the shorter side of the screen, so one set of numbers works both ways round.
Painting is one cached `drawImage`: draw it on `bg` every frame or only on resize, as you like.

| kind | what | returned geometry (px) |
|---|---|---|
| `board` | wooden chopping board | `x y w h` usable wood; food lies along x |
| `bowl` | big mixing bowl from above | `x y rx ry` surface of the food in it |
| `pan` | frying pan on the hob | `x y rx ry` cooking surface; `knob:{x,y,r}` |
| `griddle` | ridged griddle on the hob | `x y w h`; `knob` |
| `pot` | deep pot on the hob from above | `x y rx ry` soup surface; `knob` |
| `counter` | floured worktop (knead, roll, cut) | `x y rx ry` floured patch |
| `tray` | baking tray with paper | `x y w h` |
| `oven` | oven from the front, window lit | `x y w h` window; `knob`; `shelf` y of the tray |
| `table` | table with cloth, front view (plate up, decorate, stack) | `x y w` plate centre and width; `base` y where a stack starts |
| `pour` | worktop from the front (jug and glass) | `x y` middle; `base` y the glass stands on |
| `pantry` | "What shall we make?" table and shelves | `slots:[{x,y,w}]` places for things to pick up (12) |
| `guest` | cosy table, somebody sits behind it | `x y h` for PERSON.draw(view bust); `plate:{x,y,w}` |
| `kitchen` | the whole room, for the home screen | `x y h` where Chloe stands; `counter` y |

`kitchenStatic(w,h)` and `kitchenLive(c,w,h,t)` still work: they return and animate the `kitchen` scene with the
player's theme colour and decorations.

## 6. Food and tools

Plain name = the thing standing or lying as you would pick it up (front view: pantry, trays, cards).
`name.state` = work view, big, for the board, pan or bowl.

vegetables: `carrot potato onion tomato cuke pepper lettuce avocado mushroom corn broccoli garlic`
  states: `.whole .peeled .half .slice .bits` (a small heap of chopped pieces), `.grated` (carrot, cheese, potato); `tomato.slice cuke.slice carrot.slice onion.slice pepper.slice mushroom.slice avocado.half avocado.slice lettuce.leaf`
fruit: `strawberry(=berry) apple banana lemon orange blueberry cherry`; states `.whole .peeled .half .slice .bits`
dairy and eggs: `cheese butter milk cream yogurt egg`; `cheese.whole cheese.slice cheese.grated butter.pat egg.whole egg.crack1 egg.crack2 egg.open egg.yolk egg.fried shell.left shell.right`
larder: `flour sugar salt pepperpot cinnamon oil honey syrup chocolate chips cocoa rice pasta stock jam oats seeds`
bread and dough: `loaf bread toast bun bun.top bun.bottom tortilla crouton`; `dough.rough dough.ball dough.disc dough.sheet pastry`
meat and more: `mince patty.raw patty.done sausage chicken chicken.bits ham`
tools: `knife peeler grater whisk spoon spatula rollingpin ladle tongs sieve jug bowl pan pot tray board oven blender glass mug skewer brush icingbag shaker cutter.star cutter.heart cutter.round cutter.man plate mitt timer`

## 7. Live food (moves with the finger)

```js
ART.cut(c, name, x, y, w, cuts, o)      // an ingredient lying on the board, opened at cuts = [.2,.35,...] (0..1 along it).
                                        // o.open 0..1 how far the pieces have parted; o.done 0..1 slices topple into a fan; o.marks:[...] dashed guides, o.next index of the glowing one
ART.cook(c, name, x, y, w, done, o)     // done 0 raw, .5 golden (best), 1 too brown. Names: pancake eggs toast sandwich patty bun cookies sausage chicken bacon pie gingerbread starbiscuit
ART.flip(c, name, x, y, w, k, doneA, doneB) // the same turning over in the air, k 0..1
ART.egg(c, x, y, w, {crack:0..2, pull:0..1, wob})   // whole, cracked twice, pulled apart with white and yolk hanging
ART.dough(c, x, y, w, flat, o)          // flat 0 = ball .. 1 = thin sheet; o.press [{x,y}] thumb dents; o.rough 0..1 shaggy to smooth
ART.liquid(c, kind, x, y, rx, ry, {level, ang, smooth, t})   // surface in a bowl, pan or pot; ang turns the swirl, smooth 0..1 lumps go away
   // kinds: batter egg eggwash milk cream dough beef smoothie chocolate tomato soup water caramel cocoa salad icing jam custard oil
ART.stream(c, kind, x0, y0, x1, y1, width, t)       // something being poured
ART.vessel(c, name, x, y, w, level, kind, t)        // see-through glass, jug, mug, blender filled to level 0..1, returns {y0,y1} of empty and full line. y = foot
ART.pipe(c, pts, width, kind)           // icing, sauce, honey or cream line along [{x,y}], glossy and round
ART.bit(c, name, x, y, s, rot)          // one topping: berry blue cherry butter chip seed chili chive crouton sprinkle star heart icingdot raisin nut parsley cheese
ART.steam(c, x, y, s, t, a)  ART.flame(c, x, y, r, level, t)  ART.bubbles(c, x, y, rx, ry, level, t)  ART.shadow(c, x, y, rx, ry, a)  ART.spark(c, x, y, s, t)
ART.hand(c, gesture, x, y, s, t, o)     // hint hand, finger tip exactly at x,y. gestures: point press swipe drag circle hold pinch open

const m = new ART.Mix(kind, {parts:['flour','egg','milk']})  // real stirring: colours streak and blend where the finger goes
   m.stir(u, v, du, dv)  // finger in -1..1 bowl space      m.step(dt)      m.mixed() // 0..1
   m.draw(c, x, y, rx, ry)
const r = new ART.Rub(topName, underName, w)   // rub one picture away to show another: peel, grate, spread, glaze, wash, dust with sugar
   r.rub(x0, y0, x1, y1, size)  // in picture space 0..1   r.done() // 0..1     r.draw(c, x, y, w, o)
```

## 8. Dishes

```js
drawDish(c, id, x, y, s)   // as before (s = 1 is about 200 px wide)      dishURL(id) // picture URL for <img>
ART.draw(c, id, x, y, w)   // also fine
ART.stack(c, items, x, base, w, {k})   // layers standing on each other, items bottom to top; k 0..1 lands the top one with a squash
   // items: plate board bowl bread toast bunB patty cheese lettuce tomato onion bunT avo eggs chive greens cuke crouton ham pancake
```
prototype: `pancakes scramble berrycakes frenchtoast avotoast grilledcheese milkshake cookies burger salad`
new, use any you like: `soup pizza spaghetti dumplings kebabs applepie cupcakes taco fruitsalad porridge`
Christmas: `gingerbread gingerhouse starbiscuits mincepies hotchocolate roast`

## 9. Files

Pictures are `assets/art/*.webp`, listed in `files.json`. `src/31_a_manifest.js` is generated: do not edit it.
App icons: `assets/icon-512.png icon-192.png icon-180.png`. Wide key picture: `assets/key.webp`. Logo: `ART.html('logo')`.
On `file://` some browsers forbid reading a canvas back after a picture was drawn on it, so keep `toDataURL` in a `try`.

---

### Notes from art
- 24 Dec, first drop: every function above works with painted stand-ins. Rendered pictures arrive in batches; nothing to change on your side.
- `dishURL(id)` now gives a file path once the dish is rendered (it was a `data:` address before), so a test that looks for `data:image/png` should go.
- Extra helpers: `ART.tool(c, name, x, y, w, {rot})` draws a held tool with its working end exactly at x,y (knife peeler whisk spoon spatula ladle brush shaker icingbag sieve jug tongs sauce rollingpin). `ART.hintPath(gesture, k, x, y, w, h)` gives the finger position for hint animations (swipe drag circle rub).
- `ART.Mix` parts: flour sugar egg milk butter cocoa chocolate spice salt oil berry yogurt honey water onion herb crumb mince potato vanilla treacle ginger. `m.add(part, u, v)` drops one more in while playing.
- `new ART.Rub(top, under, w, {reveal:true})` makes the top picture appear where you rub (spreading butter, sauce, icing). `r.left()` lists the spots still to do, for hints.
- 24 Dec, second drop: **Micah** and `cook` (section 4). `ART.stack` takes `o.dx:[px per layer]` and `o.rot:[radians per layer]`, still returns the y of the top; `ART.stackH(item, w)` is the height of one layer and `ART.stackH(items, w)` of all.
- All ten points on your list are taken: names exactly as you wrote them. Two hats changed: `bow` is now `cap`, so every hat suits both cooks.

---

## Wanted

(gameplay and sound: add lines here)

**From gameplay (lead), new owner wish today, first in line: a boy can be the cook as well.** The player picks who cooks: **Chloe** or **Micah**
(`cook = "chloe" | "micah"`, same family world: a Black boy of about her age, warm brown skin, short curls or short locs, big friendly eyes,
chef hat, apron in ocean blue). I pass the cook as the first argument, so nothing new to learn: please make
`PERSON.html / set / draw / head('micah', ...)` accept **every pose, face, outfit and hat that `chloe` has** (`outfit:'ocean'` is his free one and also
wearable by Chloe; `strawberry` is hers and also wearable by him; `bow` on him = a bow tie or a bandana, whatever looks good). Until he is rendered a painted stand-in is perfect.
The one who is not cooking is the helper who gives hints (`poses: encourage think cheer`), so both are in every game. In the prototype's
`chloe(theme, hat)` nothing changes. If the hint hand shows a sleeve, a neutral white chef cuff suits both.

**From gameplay (lead), 24 Dec. Superb API, I build on all of it exactly as written. In order of need:**

*A. New owner wish:* "latest best cooking game of this kind, but on touch screens is the vibe". The main way in is now a **pantry table**
("What shall we make?"): 2-3 ingredients + one tool dragged onto a board show at once which dish they make. Plus outfits for Chloe, a
pass-the-phone mode for two, and a **Christmas set** (now, by date). Your pantry scene, outfits and Christmas dishes cover this already.

1. Four more **dishes**: `friedrice` (vegetable fried rice in a bowl), `jollof` (red jollof rice with a piece of chicken), `lemonade`
   (tall glass, lemon slice, mint), `breadrolls` (six shiny round rolls in a basket). I use all 26 of yours as well.
2. **Pantry pictures** I need that are not in your list: `ginger`, `raisins`, `pie` (small filled pie), `soupbowl` (empty, front view), `jar.honey` if `honey` is not a jar.
3. **ART.cook names** besides yours: `meatball dumpling mincepie cupcake breadroll pizza roastchicken potato(roast) tortilla skewer` (raw .. golden .. a bit too brown), same call.
4. **ART.stack**: please let `o.dx:[px per layer]` shift layers sideways, `o.rot:[..]` tilt them a little, and return the total height; also `ART.stackH(item,w)` = height of one layer. (I drop layers by hand, so they land a bit off centre.)
5. **Scene** `sink`: basin with water from above, tap at the top. Geometry `x y rx ry` water surface, `tap:{x,y}` mouth of the tap.
6. **Tools**: `juicer` (front view lemon squeezer, dome up), `masher` (work view), `cutter.tree`, `cutter.bell`, `sugarsieve` if `sieve` is not small, `basket`.
7. **Icons**: `whisk squeeze mash pipe dip shape ladle toss simmer plate-up` (gestures) and `two` (two children, for "Cook together"), `pantry`, `new` (a plain starburst, no text), `table`, `wardrobe`, `skills`.
8. Icing targets for piping, plain and big in work view: `cupcake.plain`, `gingerbread.plain`, `starbiscuit.plain`, `house.front` (gingerbread house wall without icing).
9. **People**: pose `pray` for Chloe (hands together, eyes closed) and pose `give` (holds a plate out). For guests only faces matter.
10. A `picnic` scene (church lawn, rug, bunting) and `xmas` table for the giving moment, same geometry as `guest`.
