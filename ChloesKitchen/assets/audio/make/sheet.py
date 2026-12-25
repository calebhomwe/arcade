# fast contact sheet: waveform + spectrogram + onset marks, numpy + PIL only
import sys, os, json, numpy as np, soundfile as sf, argparse
from PIL import Image, ImageDraw, ImageFont
M='/home/claude/work/chloe-sound/fsd/meta/'; W='/home/claude/work/chloe-sound/fsd/wav/'
try: T={o['id']:o for o in json.load(open(M+'cc0.json'))}
except Exception: T={}
try: F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11); FS=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',9)
except Exception: F=FS=ImageFont.load_default()
C=np.array([[0,0,4],[40,11,84],[101,21,110],[159,42,99],[212,72,66],[245,125,21],[250,193,39],[252,255,164]],float)
LUT=np.stack([np.interp(np.linspace(0,7,256),range(8),C[:,k]) for k in range(3)],1).astype(np.uint8)
def load(p):
    x,sr=sf.read(p,always_2d=True,dtype='float32'); return x.mean(1),sr
def onsets(x,sr,thr=9):
    h=int(sr*.005); n=len(x)//h
    if n<6: return []
    P=(x[:n*h].reshape(n,h)**2).mean(1); e=10*np.log10((P[:-1]+P[1:])/2+1e-10); mx=e.max(); out=[]; last=-99
    for i in range(3,len(e)):
        if e[i]>mx-34 and (i-last)*h/sr>.07 and e[i]-np.median(e[max(0,i-12):i])>thr: out.append(i*h/sr); last=i
    return out
def stats(x,sr):
    pk=20*np.log10(np.max(np.abs(x))+1e-9); f=int(.05*sr); n=max(1,len(x)//f)
    r=np.sqrt((x[:n*f].reshape(n,-1)**2).mean(1))+1e-9 if len(x)>=f else np.array([np.sqrt((x**2).mean())+1e-9])
    X=np.abs(np.fft.rfft(x[:sr*30]))**2; fr=np.fft.rfftfreq(len(x[:sr*30]),1/sr); tot=X.sum()+1e-20
    return pk,20*np.log10(np.percentile(r,95)),20*np.log10(np.percentile(r,8)),10*np.log10(X[fr>6000].sum()/tot+1e-9),10*np.log10(X[fr<150].sum()/tot+1e-9),(fr*X).sum()/tot
def spec(x,sr,w,h,fmax,db=75):
    ns=1024 if len(x)/sr>1.2 else 512; ns=min(ns,2048)
    if len(x)<ns+8: x=np.pad(x,(0,ns+8-len(x)))
    win=np.hanning(ns); step=max(1,(len(x)-ns)/max(1,w-1)); 
    # several frames per pixel column, take the mean power
    sub=max(1,int(np.ceil(step/(ns/2)))); sub=min(sub,8); S=np.zeros((ns//2+1,w))
    for s in range(sub):
        idx=np.clip((np.arange(w)*step+s*step/sub).astype(int),0,len(x)-ns)
        fr=x[idx[:,None]+np.arange(ns)[None]]*win; S+=np.abs(np.fft.rfft(fr,axis=1)).T**2
    S=10*np.log10(S/sub+1e-12); top=S.max(); nb=int(fmax/sr*ns)
    rows=np.linspace(nb-1,0,h).astype(int); I=np.clip((S[rows]-top+db)/db*255,0,255).astype(np.uint8); return LUT[I]
def sheet(files,out,cols=2,maxs=None,fmax=16000,t0=0,w=790,hw=34,hs=92):
    n=len(files); rows=(n+cols-1)//cols; ch=hw+hs+30; img=Image.new('RGB',(cols*(w+10),rows*ch+4),'white'); d=ImageDraw.Draw(img)
    for k,p in enumerate(files):
        i=os.path.basename(p).split('.')[0]; pp=p if os.path.exists(p) else W+p+'.wav'
        x,sr=load(pp); D=len(x)/sr; x=x[int(t0*sr):]
        if maxs: x=x[:int(maxs*sr)]
        X0=(k%cols)*(w+10)+4; Y0=(k//cols)*ch+2; pk,lo,nf,hf,lf,cen=stats(x,sr)
        ti=(T.get(i,{}).get('title','') or i)[:40]
        d.text((X0,Y0),f"{i} {ti} | {D:.1f}s pk{pk:.0f} loud{lo:.0f} floor{nf:.0f} >6k{hf:.0f} <150{lf:.0f} cen{cen:.0f}",fill='black',font=F)
        y=Y0+15; m=np.max(np.abs(x))+1e-9; L=len(x)/sr
        e=np.linspace(0,len(x),w+1).astype(int)
        for c in range(w):
            s=x[e[c]:max(e[c]+1,e[c+1])]/m; d.line((X0+c,y+hw/2-s.max()*hw/2,X0+c,y+hw/2-s.min()*hw/2),fill=(35,51,68))
        for o in onsets(x,sr)[:90]: c=X0+o/L*w; d.line((c,y,c,y+hw),fill=(255,120,120))
        img.paste(Image.fromarray(spec(x,sr,w,hs,fmax)),(X0,y+hw))
        for fq in (1000,3000,6000,10000):
            if fq<fmax: yy=y+hw+hs*(1-fq/fmax); d.line((X0,yy,X0+4,yy),fill='white'); d.text((X0+6,yy-6),str(fq//1000),fill=(180,220,255),font=FS)
        st=[.05,.1,.2,.5,1,2,5,10][min(7,np.searchsorted([.6,1.2,2.6,6,13,26,60],L))]
        for j in range(int(L/st)+1): c=X0+j*st/L*w; d.line((c,y+hw+hs-5,c,y+hw+hs),fill='white'); d.text((c+1,y+hw+hs-1),f"{t0+j*st:g}",fill='black',font=FS)
    img.save(out)
if __name__=='__main__':
    q=argparse.ArgumentParser(); q.add_argument('out'); q.add_argument('files',nargs='+'); q.add_argument('--cols',type=int,default=2); q.add_argument('--max',type=float); q.add_argument('--t0',type=float,default=0); q.add_argument('--w',type=int,default=790); q.add_argument('--hs',type=int,default=92); q.add_argument('--fmax',type=float,default=16000)
    a=q.parse_args(); fs=[y for z in a.files for y in z.split()]
    if len(fs)==1 and fs[0].startswith('@'): fs=json.load(open('/home/claude/work/chloe-sound/tools/cands.json'))[fs[0][1:]].split()
    sheet(fs,a.out,a.cols,a.max,a.fmax,a.t0,a.w,hs=a.hs)
