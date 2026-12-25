# small-multiples of built takes: python outs.py out.png name name ...   (6 per row)
import sys, glob, os, numpy as np, soundfile as sf, importlib.util
sp=importlib.util.spec_from_file_location('sheet','/home/claude/work/chloe-sound/tools/sheet.py'); S=importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
from PIL import Image, ImageDraw
O='/home/claude/work/chloe-sound/build/out/'; out=sys.argv[1]; W=228; HW=40; HS=86; cell=HW+HS+16
rows=[]
for n in sys.argv[2:]:
    fs=sorted(glob.glob(O+n+'_[0-9]*.wav')); fs=[f for f in fs if os.path.basename(f)[len(n)+1:-4].isdigit()]; rows.append((n,fs[:7]))
img=Image.new('RGB',(7*(W+6)+6,len(rows)*cell+4),'white'); d=ImageDraw.Draw(img)
for r,(n,fs) in enumerate(rows):
    for c,f in enumerate(fs):
        x,sr=S.load(f); X=6+c*(W+6); Y=2+r*cell; D=max(.45,len(x)/sr); y=np.pad(x,(0,max(0,int(D*sr)-len(x))))
        d.text((X,Y),f"{os.path.basename(f)[:-4]}  {len(x)/sr:.2f}s",fill='black',font=S.F)
        e=np.linspace(0,len(y),W+1).astype(int)
        for k in range(W):
            s=y[e[k]:max(e[k]+1,e[k+1])]; d.line((X+k,Y+14+HW/2-s.max()*HW/2,X+k,Y+14+HW/2-s.min()*HW/2),fill=(35,51,68))
        img.paste(Image.fromarray(S.spec(y,sr,W,HS,14000,70)),(X,Y+14+HW))
        for q in (1000,3000,6000,10000): yy=Y+14+HW+HS*(1-q/14000); d.line((X,yy,X+3,yy),fill='white')
        for t in np.arange(0,D,.1 if D<1.2 else .5): k=X+t/D*W; d.line((k,Y+14+HW+HS-4,k,Y+14+HW+HS),fill='white')
img.save(out)
