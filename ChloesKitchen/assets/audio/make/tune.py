# measure the real pitch of every sample used and store a correction (cents), so the band is in tune
from band import *
import json
def f0(x,m):                                # refine around the expected pitch with harmonics, long window
    a=int(.09*SR); y=x[a:a+int(1.1*SR)]
    if len(y)<int(.25*SR): y=x[int(.03*SR):]
    y=y*np.hanning(len(y)); nf=1<<19; F=np.abs(np.fft.rfft(y,nf)); fr=SR/nf; f=440*2**((m-69)/12); best=(-1,0)
    H=[h for h in range(1,7) if h*f<5000]
    for c in np.arange(-80,81,1.0):
        g_=f*2**(c/1200); s=0
        for h in H:
            i=h*g_/fr; s+=F[int(round(i))]/ (np.max(F[int(h*f*2**(-90/1200)/fr):int(h*f*2**(90/1200)/fr)+2])+1e-9)*(1 if h<4 else .5)
        if s>best[0]: best=(s,c)
    # is an octave below / above clearly stronger? (wrong label check)
    e=lambda q:np.max(F[max(1,int(q*.98/fr)):int(q*1.02/fr)+2])
    return best[1],20*np.log10((e(f)+e(2*f))/(e(f*1.0595**.5*1.0)+1e-9) if False else (e(f)+1e-9)/(np.max(F)+1e-9))
if __name__=='__main__':
    B=INSTR(); out={}
    for n,I_ in B.items():
        if n=='kit': continue
        seen={}; dev=[]
        for q,l in I_.L:
            for m,fs in l.items():
                for p in fs:
                    if p in seen: continue
                    x=rd(p); x=x[start(x):]; c,h=f0(x,m); seen[p]=1; out[os.path.relpath(p,I)]=c; dev.append((c,h,m,os.path.basename(p)))
        d=np.array([a[0] for a in dev]); print(n,len(dev),'median cents',np.median(d),'p10/p90',np.percentile(d,10),np.percentile(d,90),'out of +-25:',[(a[3],a[0]) for a in dev if abs(a[0])>25][:14],'weak fundamental',[(a[3],round(a[1])) for a in dev if a[1]<-45][:8])
    json.dump(out,open(ROOT+'/build/tuning.json','w'),indent=0)
