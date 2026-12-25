# zoom rows: "id:start-end" one per row, wide
import sys; sys.path.insert(0,'/home/claude/work/chloe-sound/tools')
import importlib.util
sp=importlib.util.spec_from_file_location('sheet','/home/claude/work/chloe-sound/tools/sheet.py'); S=importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
import numpy as np, soundfile as sf, os
from PIL import Image
out=sys.argv[1]; specs=' '.join(sys.argv[2:]).split(); ims=[]
os.makedirs('/tmp/zoom',exist_ok=True)
cols=1
for k,s in enumerate(specs):
    i,r=s.split(':') if ':' in s else (s,None); p=S.W+i+'.wav'; x,sr=S.load(p)
    a,b=(0,len(x)/sr) if r is None else map(float,r.split('-'))
    y=x[int(a*sr):int(b*sr)]; q=f'/tmp/zoom/{i}.wav'; sf.write(q,y,sr)
    o=f'/tmp/zoom/{k}.png'
    # draw with time offset: pass t0 through labels
    old=S.load; S.load=lambda p,_y=y,_sr=sr:(np.concatenate([np.zeros(int(a*_sr),np.float32),_y]),_sr)
    S.sheet([q],o,1,None,14000,a,1560,30,84); S.load=old
    ims.append(Image.open(o))
H=sum(i.height for i in ims); I=Image.new('RGB',(ims[0].width,H),'white'); y=0
for i in ims: I.paste(i,(0,y)); y+=i.height
I.save(out)
