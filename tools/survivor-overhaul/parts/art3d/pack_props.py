#!/usr/bin/env python3
"""Trim, outline and pack the scenery renders. usage: pack_props.py <renders> <scenery.webp> <atlas.json>"""
import sys,glob,os,json
from PIL import Image,ImageFilter,ImageChops
import numpy as np
R,O,J=sys.argv[1:4]; Z=.8; FY=(256+1.4*.80902*80)*Z; FX=256*Z; it=[]
for f in sorted(glob.glob(R+'/*.png')):
    im=Image.open(f).convert('RGBA').resize((round(512*Z),)*2,Image.LANCZOS); a=im.getchannel('A')
    ln=Image.new('L',im.size); 
    for i in range(12): t=i*.5236; ln=ImageChops.lighter(ln,ImageChops.offset(a,round(1.9*np.cos(t)),round(1.9*np.sin(t))))
    ln=ln.filter(ImageFilter.GaussianBlur(.6)); base=Image.new('RGBA',im.size,(20,28,44,0)); base.putalpha(ln.point(lambda v:int(v*.82))); base.alpha_composite(im); b=base.getbbox(); A=np.array(a); y0=int(FY); foot=A[max(0,y0-26):y0+30].max(0)>90; w=int(foot.sum()) if foot.any() else b[2]-b[0]
    n=os.path.basename(f)[:-4]; tree=n.startswith(('tree','palm','pine')); it.append((n,base.crop(b),FX-b[0],FY-b[1],max(w,int((b[2]-b[0])*(.62 if tree else .5)))))
it.sort(key=lambda t:-t[1].height); W=2048; x=y=h=0; A={}; pos=[]
for n,im,ax,ay,fw in it:
    if x+im.width+4>W: x=0; y+=h+4; h=0
    pos.append((im,x,y)); A[n]=[x,y,im.width,im.height,round(ax,1),round(ay,1),fw]; x+=im.width+4; h=max(h,im.height)
S=Image.new('RGBA',(W,y+h)); [S.paste(i,(a,b)) for i,a,b in pos]; S.save(O,quality=86,method=6); open(J,'w').write(json.dumps(A,separators=(',',':'))); print(len(A),'props',S.size,os.path.getsize(O)//1024,'KB')
