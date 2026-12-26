#!/usr/bin/env python3
"""dc/*.png -> deco.webp + deco.json (n:[x,y,w,h,ax,ay]). Usage: pack_deco.py dc outdir"""
import sys,glob,os,json
from math import cos,radians
from PIL import Image,ImageFilter
src,out=sys.argv[1:3]; it=[]
for f in sorted(glob.glob(src+'/*.png')):
    im=Image.open(f).convert('RGBA'); a=im.split()[3].filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.5)).point(lambda v:int(v*.62)); o=Image.new('RGBA',im.size,(22,26,44,0)); o.putalpha(a); o.alpha_composite(im); b=o.getbbox(); it.append((os.path.basename(f)[:-4],o.crop(b),64-b[0],64+.24*cos(radians(36))*80-b[1]))
W=sum(i.width+2 for _,i,_,_ in it); A=Image.new('RGBA',(W,max(i.height for _,i,_,_ in it))); x=0; J={}
for n,i,ax,ay in it: A.paste(i,(x,0)); J[n]=[x,0,i.width,i.height,round(ax),round(ay)]; x+=i.width+2
A.save(out+'/deco.webp',quality=88,method=6); json.dump(J,open(out+'/deco.json','w'),separators=(',',':')); print(A.size,os.path.getsize(out+'/deco.webp')//1024,'KB')
