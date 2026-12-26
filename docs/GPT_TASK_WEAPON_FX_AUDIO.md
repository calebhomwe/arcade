# Task for GPT: weapon visuals, effects and audio pass (Survivor Wave)

Owner: Caleb. Written by Claude on 21 Dec 2026. Rules: read `AGENTS.md` and `docs/HANDOVER_GPT_SURVIVOR_OVERHAUL.md` first. Work on a branch, open a PR, and don't push to `main` without Caleb's OK. Edit `upgraded/survivor-wave/index.html` directly; the overhaul patches are already applied. Afterwards, rebuild the offline cache:

```bash
python3 tools/build_offline_upgraded.py upgraded/survivor-wave "Survivor Wave" Survivor "#241c5a" "#241c5a" sw.js assets/icons/icon-192.png assets/icons/icon-512.png assets/icons/icon-180.png
```

## The problem (audited 21 Dec)

The whole game has **12 generic sounds** (`assets/sfx2/*.mp3`: boom, buzz, coin, hit, jump, levelup, lose, pop, tap, tick, whoosh, win). There are 16+ weapons, and they share these sounds:

| Weapon | Fire sound now | Notes |
|---|---|---|
| Kunai | tap | |
| Lightchaser, Molotov, Brick, Baseball Bat, Katana | all the same `whoosh` | |
| Shotgun | boom + pop | |
| RPG | pop | A rocket that goes "pop" |
| Void Power | buzz | |
| Lightning, ForceField, Guardian | no fire sound | |
| Nova Beam, Ki Barrage, Flash Fist, Comet Orb | Have sounds | They live in the `ANIME` module, not in `fire()`, and reuse whoosh/boom/tick/pop |

Visuals vary. GPT already polished the laser and rocket effects. Others, such as Brick, Bat, Kunai and ForceField, still look basic.

## What to do

1. **A distinct sound for every weapon, for both firing and impact.**
   - Synthesize the sounds with Web Audio through the existing mixer. The sound module (the `40_sound.py` work) has SFX and music buses, a limiter, per-sound gains, voice limits and pitch jitter. Use its API rather than raw `new Audio`.
   - Or add small CC0 files under `assets/sfx3/`, each under 60 KB.
   - Each weapon needs a fire sound, an impact sound and an EVO variant.
   - Frequent sounds (kunai, pellets, ki) must be short and quiet, with pitch jitter and voice limits so they never pile up.
   - Big sounds (RPG, Comet Orb, Nova Beam, boss) get weight: a sub thump plus a crack.
   - Anime attacks need a charge-up hum, a beam roar, a punch crack and an orb "DOOM" boom.
2. **Visuals and effects for every weapon,** each with a clear identity and an EVO that's obviously flashier:
   - muzzle flash or launch puff
   - a projectile trail
   - an impact effect: sparks, debris, scorch or ring
   - a distinct colour language per weapon
   - Use cached glow sprites (see `ANIME.glowSpr`) and `'lighter'` compositing.
   - No per-frame `shadowBlur` or gradients. Late game has 300+ enemies, and the game must hold its frame rate.
3. **Balance the mix.**
   - Measure loudness (ffmpeg ebur128) and set per-sound gains so nothing clips and nothing is buried.
   - Duck the music slightly for big hits.
4. **Don't change weapon damage or balance**, except to fix something clearly broken. List any fix in the PR.

## How to test

- Use Playwright at 390x844 on a touch screen in Chromium and WebKit, and look at the screenshots.
- To grant weapons, run `player.weapons=[{id:'rpg',lvl:5,evo:true,cd:0.2,orbA:0}]` in `page.evaluate`.
- Measure fps with 160+ enemies, using `makeEnemy('fast')` and setting `x,y`, before and after. It must not get slower.
- Check offline still works after rebuilding the cache.
- In the PR, say plainly what you couldn't hear or check on a real phone.
