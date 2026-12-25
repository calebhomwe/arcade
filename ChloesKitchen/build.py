"""Puts src/ together into one index.html and lists every asset in files.json.
usage: python3 ChloesKitchen/build.py
The code, the styles and the two fonts are inside index.html; pictures and sounds stay separate files in assets/."""
import base64, glob, json, os
H = os.path.dirname(os.path.abspath(__file__))
R = lambda n: open(os.path.join(H, 'src', n), encoding='utf-8').read()
B = lambda n: base64.b64encode(open(os.path.join(H, 'src', 'fonts', n), 'rb').read()).decode()
font = lambda fam, f, w: "@font-face{font-family:'%s';font-style:normal;font-display:block;font-weight:%s;src:url(data:font/woff2;base64,%s) format('woff2')}\n" % (fam, w, B(f))
fonts = font('Baloo 2', 'baloo-2-latin-wght-normal.woff2', '400 800') + font('Nunito', 'nunito-latin-wght-normal.woff2', '200 1000')
js = '\n'.join(R(os.path.basename(p)) for p in sorted(glob.glob(os.path.join(H, 'src', '[0-9]*.js'))))
if '</script' in js.lower(): raise SystemExit('a script end tag inside the code would cut it in half')
out = R('head.html').rstrip() + '\n<style>\n' + fonts + R('style.css') + '</style>\n</head>\n' + R('body.html') + '<script>\n' + js + '</script>\n</body>\n</html>\n'
open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(out)
KEEP = ('.webp', '.png', '.jpg', '.svg', '.m4a', '.mp3', '.ogg', '.opus', '.wav', '.woff2', '.json')
files = []
for d, dirs, fs in os.walk(os.path.join(H, 'assets')):
    dirs[:] = sorted(x for x in dirs if x not in ('blender', '__pycache__', 'src'))
    files += [os.path.relpath(os.path.join(d, f), H).replace(os.sep, '/') for f in sorted(fs) if f.lower().endswith(KEEP)]
json.dump(files, open(os.path.join(H, 'files.json'), 'w'), indent=0)
mb = sum(os.path.getsize(os.path.join(H, f)) for f in files) / 1e6
print('index.html %d KB, %d asset files, %.1f MB' % (len(out) // 1024, len(files), mb))
