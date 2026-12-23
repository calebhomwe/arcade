#!/usr/bin/env python3
"""Pack rendered creatures (cs/NAME_DIR_FRAME.png) into foes_<map>.webp + .json. Usage: pack_creatures.py cs outdir
json: name -> {"d_f":[x,y,w,h,ax,ay,u]}  u = pixels that equal one body width"""
import sys,os,json,glob
from PIL import Image,ImageFilter,ImageChops
from math import cos,radians
src,out=sys.argv[1:3]
exec(open('/tmp/art3d/sizes.py').read())   # PU: name -> pixels per unit, BIG: names drawn on the larger canvas
SETS=dict(streets='snake rat boar toad gorilla cobra',autumn='hedgehog squirrel bear shroom gorilla kingyak',desert='scarab lizard rhino cact scorpion scorpking',coast='crab gull walrus octo scorpion kingcrab',tundra='penguin fox yak snowman yeti mammoth',neon='bot roller heavy tvbot mechape mech',ember='magma salam golem snail lavape dragon',all='jelly hornet blimp nest thief core hmech',giant='giant',pets='pup cat owl drake turtle lamb')
SETS['elah']='hedgehog fox boar toad scorpion cobra';SETS['jericho']='scarab rat rhino cact scorpion scorpking'
INK=(24,20,48)
def edge(im):
    a=im.split()[3]; big=a.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.6))
    o=Image.new('RGBA',im.size,INK+(0,)); o.putalpha(big); o.alpha_composite(im); return o
for S,names in SETS.items():
    it=[];J={}
    for n in names.split():
        Z=.8 if S=='pets' else .86 if PU[n]<76 and S!='all' else 1
        fs=sorted(glob.glob(f'{src}/{n}_*_*.png'))
        if not fs: print('missing',n); continue
        for f in fs:
            d,fr=os.path.basename(f)[:-4].rsplit('_',2)[1:]
            im=edge(Image.open(f).convert('RGBA')); W=im.width; b=im.getbbox(); ay=W/2+1.4*cos(radians(36))*PU[n]
            c=im.crop(b)
            if Z!=1: c=c.resize((max(1,round(c.width*Z)),max(1,round(c.height*Z))),Image.LANCZOS)
            it.append((n,d+'_'+fr,c,(W/2-b[0])*Z,(ay-b[1])*Z))
    it.sort(key=lambda q:-q[2].height); MW=2560; x=y=h=0; pos=[]
    for q in it:
        w,hh=q[2].size
        if x+w+2>MW: x=0;y+=h+2;h=0
        pos.append((x,y)); x+=w+2; h=max(h,hh)
    if not it: continue
    A=Image.new('RGBA',(MW if y else x,y+h))
    for (n,k,im,ax,ay),(px,py) in zip(it,pos): A.paste(im,(px,py)); J.setdefault(n,{})[k]=[px,py,im.width,im.height,round(ax,1),round(ay,1),round(PU[n]*Z,1)]
    A.save(f'{out}/foes_{S}.webp',quality=84,method=6,alpha_quality=88); json.dump(J,open(f'{out}/foes_{S}.json','w'),separators=(',',':')); print(S,A.size,os.path.getsize(f'{out}/foes_{S}.webp')//1024,'KB',len(it))
