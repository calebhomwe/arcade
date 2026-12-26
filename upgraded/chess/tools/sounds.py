"""Cuts the chess sounds from CC0 wood recordings (rubberduck / "lavender" packs).
python3 tools/sounds.py SRCDIR   (fetches any missing source into SRCDIR)"""
import sys, os, subprocess, json, wave
import numpy as np
SRC = sys.argv[1]; SR = 32000; OUT = 'audio/chess'
BASE = 'https://raw.githubusercontent.com/Robj1925/free-sfx-library/HEAD/sounds/lavender-cc0-sounds/'
used = set()

def load(name, rate=1.0, lp=9000, hp=60, ms=200):
    f = f'{SRC}/{name}.ogg'; used.add(name)
    if not os.path.exists(f):
        sub = '100-CC0-SFX' if name.startswith(('wooden', 'gong')) else '100-CC0-wood-metal-SFX'
        subprocess.run(['curl', '-sfL', '-o', f, f'{BASE}{sub}/{name}.ogg'], check=True)
    af = f'aresample=44100,asetrate={int(44100 * rate)},aresample={SR},highpass=f={hp},lowpass=f={lp}'
    a = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-ac', '1', '-af', af, '-f', 'f32le', '-'],
                                     capture_output=True, check=True).stdout, np.float32).astype(float)
    on = np.argmax(np.abs(a) > np.abs(a).max() * .08)
    a = a[max(0, on - SR // 500):][:int(SR * ms / 1000)].copy()
    k = int(len(a) * .45); a[-k:] *= np.linspace(1, 0, k) ** 2
    a[:32] *= np.linspace(0, 1, 32)
    return a / np.abs(a).max()

def mix(*parts):            # (delay_ms, gain, samples)
    n = max(int(SR * d / 1000) + len(a) for d, g, a in parts)
    o = np.zeros(n)
    for d, g, a in parts:
        i = int(SR * d / 1000); o[i:i + len(a)] += a * g
    return o

sounds = []
def save(cue, name, a, db):
    """level by the loudest 30 ms so every cue of a kind sits at the same volume; soft-limit the peaks"""
    w = int(SR * .03)
    rms = max(np.sqrt(np.mean(a[i:i + w] ** 2)) for i in range(0, max(1, len(a) - w // 2), w // 3))
    a = a * (10 ** (db / 20) / rms)
    t = .6; hot = np.abs(a) > t
    a[hot] = np.sign(a[hot]) * (t + (.89 - t) * np.tanh((np.abs(a[hot]) - t) / (.89 - t)))
    with wave.open(f'{OUT}/{name}.wav', 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((a * 32767).astype('<i2').tobytes())
    sounds.append(dict(id=cue if name == cue else f'{cue}_{name.split("-")[-1]}', file=f'{name}.wav'))

os.makedirs(OUT, exist_ok=True)
for i, (src, rate, lp) in enumerate([('wood_hit_07', 1.0, 7000), ('wood_hit_09', .97, 6500), ('wood_hammer_02', 1.0, 6500),
                                     ('wooden_01', 1.06, 7500), ('wood_hit_05', 1.1, 7000), ('wood_hit_08', .94, 4200)], 1):
    save('move', f'move-{i}', load(src, rate, lp, 80, 170), -15)
for i, (a, b) in enumerate([('wood_hit_01', 'wood_hit_07'), ('wood_hit_06', 'wood_hammer_02'), ('wood_hit_04', 'wood_hit_09'),
                            ('wood_hit_03', 'wooden_01')], 1):
    save('capture', f'capture-{i}', mix((0, .7, load(a, 1.0, 6500, 120, 110)), (38, 1, load(b, .9, 5500, 60, 230))), -13)
for i, (a, b) in enumerate([('wood_hit_07', 'wood_hit_09'), ('wood_hammer_02', 'wooden_01')], 1):
    save('castle', f'castle-{i}', mix((0, 1, load(a, 1.0, 6000, 80, 160)), (150, .9, load(b, .94, 6000, 80, 180))), -15)
for i, (src, rate) in enumerate([('wood_close_02', .9), ('wood_hammer_01', .92)], 1):
    k = load(src, rate, 5500, 90, 150)
    save('check', f'check-{i}', mix((0, .85, k), (120, 1, k)), -12)
save('promote', 'promote', mix((0, .5, load('wood_hit_09', .95)), (100, .7, load('wood_hit_07', 1.08)), (200, .85, load('wood_hit_03', 1.15)),
                               (330, 1, load('wood_close_01', 1.0, 6000, 90, 260))), -15)
rap = load('wood_hit_07', 1.05, 6000, 90, 150)
save('game-end-win', 'game-end-win', mix((0, .45, rap), (130, .55, load('wood_hit_09', 1.08)), (240, .65, rap), (330, .75, load('wood_hit_03', 1.1)),
                                         (520, 1, load('wood_close_01', .9, 5500, 60, 320)), (520, .16, load('gong_01', 1.0, 3500, 100, 1300))), -16)
save('game-end-loss', 'game-end-loss', mix((0, .9, load('wood_hit_08', .8, 2400, 50, 260)), (330, .7, load('wood_hit_07', .7, 2000, 50, 320))), -18)
k = load('wood_hit_09', .92, 4000, 60, 200)
save('game-end-draw', 'game-end-draw', mix((0, .9, k), (260, .9, k)), -17)
save('game-start', 'game-start', mix((0, .7, load('wood_hit_05', 1.0)), (140, 1, load('wooden_01', 1.0, 6000, 80, 220))), -18)
save('illegal', 'illegal', load('wood_hit_05', .72, 800, 70, 130), -21)
save('low-time-tick', 'low-time-tick', load('wood_misc_05', 1.3, 6500, 700, 55), -24)
save('ui-click', 'ui-click', load('wood_hit_06', 1.25, 3800, 250, 45), -27)
save('select', 'select', load('wood_hit_06', 1.0, 3000, 200, 60), -26)

# two sets share the recordings: "crisp" plays them a little higher and tighter
for name, rate in (('manifest-natural', None), ('manifest', 1.09)):
    json.dump(dict(licence='CC0', sounds=[dict(s, **({'rate': rate} if rate else {})) for s in sounds]), open(f'{OUT}/{name}.json', 'w'))
open(f'{OUT}/CREDITS.txt', 'w').write("""Chess sounds: cut and layered (tools/sounds.py) from real recordings released CC0 1.0 (public domain) by
rubberduck: "100 CC0 SFX" and "100 CC0 wood/metal SFX" (opengameart.org), as mirrored in
github.com/Robj1925/free-sfx-library under sounds/lavender-cc0-sounds.
Sources used: """ + ', '.join(sorted(used)) + "\n")
print(len(sounds), 'sounds', sum(os.path.getsize(f'{OUT}/{f}') for f in os.listdir(OUT) if f.endswith('.wav')) // 1024, 'KB')
