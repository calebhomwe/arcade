#!/usr/bin/env python3
"""Turn the layer renders from creator.py into the game's files. usage: pack.py <renders> <assets/looks> <looks_offsets.json>"""
import sys,os,glob,json
from PIL import Image
import numpy as np
R,O,J=sys.argv[1:4]; os.makedirs(O,exist_ok=True); C=192; off={}; tiles=[]
def mask(m,a):
    M=np.array(m.convert('RGBA'))[...,:3].astype(float); q=(np.round(M/85.)*85).astype('uint8'); q[np.array(a)[...,3]==0]=0; return Image.fromarray(q)
def put(im,mk,name):
    if os.path.exists(f'{O}/{name}_m.webp') and name!='t': return   # delete a file to repack it
    im.save(f'{O}/{name}.webp',quality=88,method=6); mk.save(f'{O}/{name}_m.webp',lossless=True,method=6)
def op(p): return Image.open(p).convert('RGBA')
for mode,pre in (('heads','h_'),('face','f_'),('bodies','b_')):
    for d in sorted(glob.glob(f'{R}/{mode}/*')):
        k=os.path.basename(d)
        if not os.path.exists(d+'/done') or k in ('fullbeard','goggles') and mode=='heads': continue
        n=9 if mode=='bodies' else 1; W=C*9; big=mode!='bodies'; S=Image.new('RGBA',(W,C*n+(420 if big else 0))); M=Image.new('RGB',S.size)
        for r in range(n):
            for i in range(9): a=op(f'{d}/s{i}_{r}.png'); S.paste(a,(i*C,r*C)); M.paste(mask(Image.open(f'{d}/m{i}_{r}.png'),a),(i*C,r*C))
        p=op(d+'/sp.png'); pm=mask(Image.open(d+'/mp.png'),p)
        if big: S.paste(p,(0,C*n)); M.paste(pm,(0,C*n))
        else: put(p,pm,'p_'+k)
        put(S,M,pre+k); tiles.append((('p_' if not big else pre)+k,p,pm,mode)); I=json.load(open(d+'/info.json'))['off'][:9*n]
        if mode=='bodies': off[k]=[[round(x,1),round(y,1)] for x,y in I]
        elif mode=='heads' and k=='buzz': off['_']=[[round(x,1),round(y,1)] for x,y in I]
z=120; N=12; T=Image.new('RGBA',(N*z,-(-len(tiles)//N)*z)); TM=Image.new('RGB',T.size); off['t']={}
for i,(k,p,m,mode) in enumerate(tiles):
    b=(65,20,345,300) if mode!='bodies' else (45,128,305,388)   # heads and faces share one frame so they line up
    a=p.crop(b).resize((z,z),Image.LANCZOS); T.paste(a,(i%N*z,i//N*z)); TM.paste(mask(m.crop(b).resize((z,z),Image.LANCZOS),a),(i%N*z,i//N*z)); off['t'][k]=i
put(T,TM,'t'); open(J,'w').write(json.dumps(off,separators=(',',':')))
fs=glob.glob(O+'/*.webp'); print(len(tiles),'items',len(fs),'files',round(sum(map(os.path.getsize,fs))/1048576,2),'MB')
