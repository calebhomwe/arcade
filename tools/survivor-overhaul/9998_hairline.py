#!/usr/bin/env python3
"""9998 - ground tiles overlap by under a pixel, so no hairline shows between them while the camera moves. Usage: python3 9998_hairline.py index.html"""
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read(); a="ctx.drawImage(ch,cxx*CHUNK,cyy*CHUNK,CHUNK,CHUNK);"; b="ctx.drawImage(ch,cxx*CHUNK,cyy*CHUNK,CHUNK+.8,CHUNK+.8);/*no hairline*/"
if b in s: raise SystemExit('9998: already applied')
assert s.count(a)==1; open(p,'w',encoding='utf-8').write(s.replace(a,b)); print('9998: applied')
