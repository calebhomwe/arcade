#!/usr/bin/env python3
"""99996 - the owner wants nothing dark or devilish: friendlier names and icons. Usage: python3 99996_words.py index.html"""
import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
for a,b in [("evoName:'Death Ray',evoIcon:'☢️'","evoName:'Star Ray',evoIcon:'🌟'"),("'DOOM!'","'BOOM!'"),("name:'Void Power'","name:'Star Power'"),("name:'Sanguine Charm',icon:'🩸'","name:'Heart Charm',icon:'❤️'"),(">YOU DIED<",">KNOCKED OUT<"),("n:'Danger Pass',i:'\\ud83d\\udc80'","n:'Danger Pass',i:'\\ud83d\\udd25'"),("evoIcon:'👹'","evoIcon:'🔥'"),("'Zombies Hate This Beat'","'Everybody Loves This Beat'")]:
    if s.count(a)!=1:raise SystemExit('99996: %dx %r'%(s.count(a),a))
    s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s);print('99996: ok')
