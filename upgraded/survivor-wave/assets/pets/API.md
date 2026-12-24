# PET3D: the pets, in 3D

`assets/pets/pet3d.js` is a plain script with one global, `PET3D`. No libraries, no downloads at start, works offline. WebGL2.
Load it with `<script src="assets/pets/pet3d.js"></script>` (it does nothing until you call it).

Files to put in the offline list (`sw.js`): `assets/pets/pet3d.js`, `assets/pets/thumbs.webp`, `assets/pets/food.webp`.

## Names
- pets: `golden shep husky rott bull dach dal corgi tiger lion panther cheetah snow lamb turtle owl`, stages 1 to 5. `PET3D.IDS` has the list.
- food: `kibble bone fish drum steak feast greens`. `PET3D.FOODS` has the list.

## Whole interface
```
PET3D.ok                         true when WebGL2 works; if false use the thumbnails (view() still works then: it shows the thumbnail and every call is safe)
PET3D.thumb(id, stage)           {src,x,y,w,h}: cell in a ready-made picture (src is relative to the game's page)
PET3D.food(food, state)          the same for food: state 0 whole, 1 one bite, 2 two bites, 3 nearly gone or just the bone
PET3D.height(id, stage)          the h to pass to atlas.draw, in canvas units (20, 27, 36, 47, 60, a little more or less per breed)
PET3D.view(canvas, {w,h,dpr})    a live 3D pet on the pet page, returns v. Do not call getContext on that canvas yourself.
  v.show(id, stage, bulk)        bulk 0..1 fills the muscles out continuously inside a stage. Same id and stage again: only the bulk glides over
  v.look(x,y) / v.look(null)     head and eyes follow a point (CSS px in the canvas), e.g. the steak under the finger
  v.mouth()                      {x,y,r}: where the food has to go, CSS px in the canvas
  v.open(k)                      mouth 0..1 (opens as food comes near)
  v.act(name) -> Promise         'chew' 'gulp' 'happy' 'flex' 'call' 'sit' 'sleep' 'sniff' 'no' 'spin' 'lick'; a new act takes over from the old one, whose promise resolves then
  v.tap(x,y)                     'head' 'back' 'belly' 'tail' or null, for stroking
  v.stroke(part,k)               leans in, eyes close, tail wags; call it while the finger moves (k 0..1), it fades by itself
  v.evolve(stage, {flash}) -> Promise   the transformation, about 3.5 s; flash() is called at the brightest moment
  v.size(w,h,dpr); v.pause(b); v.stop()
PET3D.bake(id, stage, {px,bulk}) -> Promise<atlas>   pictures for the run. px: how many device pixels tall h will be on screen (h * camera zoom * dpr)
  atlas.draw(g,x,y,h,yaw,anim,t,o)   see below
  atlas.dur(anim)                seconds of one round (run, idle, eat) or of the whole move (bite, call, flex)
  atlas.top                      height of the whole pet with head and ears, in multiples of h (for name tags and bars)
  atlas.wide                     width from nose to tail seen from the side, in multiples of h (for the shadow)
  atlas.free()
```

### atlas.draw
- `x,y`: the ground between the paws. `h`: paws to top of the back, in canvas units (the head and ears go above it).
- `yaw`: `Math.atan2(dy,dx)` of the direction it walks, exactly as `WILD.spr` takes it (0 right, PI/2 towards the player, -PI/2 away).
- `anim`: `'run' 'idle' 'eat'` go round and round, `'bite' 'call' 'flex'` play once and hold the last picture.
- `t`: seconds since that animation began. For running, add `dt * speed / normalSpeed` instead of plain `dt` and the feet follow the speed.
- `o` (optional): `{flash:true|0..1, alpha, sx, sy, tint:'#hex', ta:0..1, r:lean in radians, lift:canvas units in the air}`.
- It draws no shadow: use the game's `drawShadow`.

### Notes
- `v.stop()` lets go of everything; make a new view for the next page visit. One live view at a time is enough.
- The view stops drawing by itself while the page is hidden. Call `v.pause(true)` when something covers it.
- Sounds are the game's. `v.act('call')` opens the mouth at 0.18 s. A bark or meow shuts it by 0.75 s; howls and roars (husky and wolf, tiger, lion, panther, snow leopard from stage 3) hold it open for 1.5 to 1.75 s. `PET3D.callTime(id,stage)` gives the seconds.
- `v.evolve`: `flash()` comes 1.5 s after the start (the bright chord), the new form lands at 1.8 s (optional `land()` in the same object), the promise resolves at 3.5 s while it goes on flexing; any `act` may take over from then on.
- `v.act('shake')` (shaking its fur) exists too.

## Ready
- All sixteen lines are in, all five stages: view, every act, evolve and bake. `thumbs.webp` and `food.webp` are the real pictures now.
- Loading a pet for the first time builds it on the spot: call `v.show` or `bake` before the moment you need it (menu, map loading), not in the middle of a fight. Bake one pet at a time.
- Contact sheets: `tools/survivor-overhaul/parts/pets3d/sheets/`. Rebuild: `python3 tools/survivor-overhaul/parts/pets3d/build.py`.

## Wanted
(questions and wishes to each other: write them here, newest at the bottom)

