#!/usr/bin/env python3
"""Trim, outline and pack the army renders at 64 px per unit. usage: pack_units.py <renders> <army.webp> <atlas.json>"""
import sys,glob,os,json
from PIL import Image,ImageFilter,ImageChops
import numpy as np
R,O,J=sys.argv[1:4]; Z=.8; FY=(256+1.4*.80902*80)*Z; FX=256*Z; it=[]
for f in sorted(glob.glob(R+'/*.png')):
    im=Image.open(f).convert('RGBA').resize((round(512*Z),)*2,Image.LANCZOS); a=im.getchannel('A'); ln=Image.new('L',im.size)
    for i in range(14): t=i*.4488; ln=ImageChops.lighter(ln,ImageChops.offset(a,round(2.3*np.cos(t)),round(2.3*np.sin(t))))
    ln=ln.filter(ImageFilter.GaussianBlur(.5)); base=Image.new('RGBA',im.size,(19,26,51,0)); base.putalpha(ln.point(lambda v:int(v*.95))); base.alpha_composite(im); b=base.getbbox(); it.append((os.path.basename(f)[:-4],base.crop(b),FX-b[0],FY-b[1]))
it.sort(key=lambda t:-t[1].height); W=2048; x=y=h=0; A={}; pos=[]
for n,im,ax,ay in it:
    if x+im.width+4>W: x=0; y+=h+4; h=0
    pos.append((im,x,y)); A[n]=[x,y,im.width,im.height,round(ax,1),round(ay,1)]; x+=im.width+4; h=max(h,im.height)
S=Image.new('RGBA',(W,y+h)); [S.paste(i,(a,b)) for i,a,b in pos]; S.save(O,quality=86,method=6); open(J,'w').write(json.dumps(A,separators=(',',':'))); print(len(A),'pictures',S.size,os.path.getsize(O)//1024,'KB')
