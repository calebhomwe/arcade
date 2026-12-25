# writes the sound part of ChloesKitchen/CREDITS.md (between two markers; everything else in the file is left alone)
import json, os, re, sys, collections, shutil
R='/home/claude/work/chloe-sound'; GAME=os.environ.get('CHLOE_GAME','/home/claude/arcade-chloe/ChloesKitchen')
cc={o['id']:o for o in json.load(open(R+'/fsd/meta/cc0.json'))}; U=json.load(open(R+'/build/used.json'))
for i,w in (('180785','room (all sounds)'),('180796','room (music)'),('180764','room (music)'),('127552','sleigh bells (music)')): U.setdefault(i,[]).append(w)
by=collections.defaultdict(list)
for i,w in U.items(): by[cc[i]['user']].append((i,cc[i]['title'],sorted({re.sub(r'_l$|^(st|pr)_','',x).replace('_',' ') for x in w})))
T=['<!-- sound:begin (written by assets/audio/make/credits.py) -->','## Sound','',
'Every sound is cut from recordings of real things, and every note is a recording of a real instrument: no synthesiser and no AI-generated audio. The notes themselves (the three tunes and the carol arrangements) were written by Claude, an AI assistant, for this game.','',
'All sources are **CC0 1.0 (public domain dedication)**: free to use and change, also commercially, no credit required. We thank the people anyway. Licence text: `assets/audio/CC0-1.0.txt`.','',
'### Music','',
'"Sunday Kitchen" (home), "Little Hands" (cooking) and "Flour Waltz" (baking) are original to this game (see above). The December music plays two traditional tunes in the public domain, *The First Noel* and *Deck the Halls*, in our own arrangement.','',
'| instrument | source |','|---|---|',
'| classical guitar | FreePats, "Spanish classical guitar" recorded by Roberto for the FreePats project, https://github.com/freepats/spanish-classical-guitar |',
'| upright piano | FreePats, "Upright piano KW", a Kawai in a living room, recorded by Gonzalo and Roberto, https://github.com/freepats/upright-piano-KW |',
'| ukulele | FreePats, "Ukulele", a Flight tenor ukulele recorded by Mateusz Dąbrowski, https://github.com/freepats/ukulele1 |',
'| archtop guitar | Karoryfer Samples, "Shinyguitar" by D. Smolken, https://github.com/sfzinstruments/karoryfer.shinyguitar |',
'| double bass | D. Smolken, 1958 Otto Rubner double bass, https://github.com/sfzinstruments/dsmolken.double-bass |',
'| brushes and drums | Karoryfer Samples, "Swirly Drums", https://github.com/sfzinstruments/karoryfer.swirly-drums |','',
'### Kitchen, voices and room','',
f'{len(U)} recordings by {len(by)} people, uploaded to freesound.org as CC0 and taken from the published research dataset FSD50K (Fonseca, Favory, Pons, Font, Serra; https://zenodo.org/records/4060432, copy at https://huggingface.co/datasets/Fhrozen/FSD50k). Only clips marked CC0 in the dataset were used. The number is the Freesound id.','']
for u in sorted(by,key=str.lower): T.append(f'- **{u}**: '+'; '.join(f'{i} "{t.strip()}" ({", ".join(w)})' for i,t,w in sorted(by[u],key=lambda z:int(z[0]))))
T+=['','Made with: ffmpeg/LAME, NumPy, SciPy, soxr. The edit list is in `assets/audio/make`.','<!-- sound:end -->']
p=GAME+'/CREDITS.md'; s=open(p,encoding='utf-8').read() if os.path.exists(p) else '# Credits\n\n'
b='\n'.join(T); m=re.search(r'<!-- sound:begin.*?<!-- sound:end -->',s,re.S); s=s[:m.start()]+b+s[m.end():] if m else s.rstrip()+'\n\n'+b+'\n'
open(p,'w',encoding='utf-8').write(s); shutil.copy(R+'/inst/spanish-classical-guitar/LICENSE',GAME+'/assets/audio/CC0-1.0.txt'); print(len(U),'recordings',len(by),'people',len(s),'bytes')
