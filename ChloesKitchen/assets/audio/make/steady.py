# for each id: best steady window of `win` seconds, with loudness, colour and crackle figures
import sys; sys.path.insert(0,'/home/claude/work/chloe-sound/build')
import lib as L, numpy as np
from scipy.stats import kurtosis
def feat(x):
    n=int(.1*L.SR); m=len(x)//n; F=[]
    f=np.fft.rfftfreq(n,1/L.SR); bands=[(60,250),(250,700),(700,1500),(1500,3000),(3000,6000),(6000,12000)]
    for i in range(m):
        P=np.abs(np.fft.rfft(x[i*n:(i+1)*n]*np.hanning(n)))**2; F.append([10*np.log10(P[(f>=a)&(f<b)].sum()+1e-9) for a,b in bands])
    return np.array(F)
def best(i,win):
    x=L.src(i); D=len(x)/L.SR
    if D<win: win=D
    F=feat(x); w=max(2,int(win*10)); b=(1e9,0)
    for s in range(0,max(1,len(F)-w+1),2):
        G=F[s:s+w]; k=G.std(0).mean()+.5*np.abs(G[:w//2].mean(0)-G[w//2:].mean(0)).mean()+ .3*np.max(np.abs(np.diff(G,axis=0)),axis=0).mean()/3
        if k<b[0]: b=(k,s/10)
    s=b[1]; y=L.hp(x[int(s*L.SR):int((s+win)*L.SR)],60)
    P=np.abs(np.fft.rfft(y))**2; f=np.fft.rfftfreq(len(y),1/L.SR); T=P.sum()
    fr=[10*np.log10(P[(f>=a)&(f<c)].sum()/T+1e-9) for a,c in ((60,250),(250,1000),(1000,3000),(3000,6000),(6000,12000))]
    pk=np.sort(P)[::-1]; ton=10*np.log10(pk[:40].sum()/T)
    print(f"{i:>7} {D:5.1f}s best {s:5.1f}-{s+win:5.1f} unst {b[0]:4.1f} LUFS {L.lufs(y):6.1f} cen {(f*P).sum()/T:5.0f} kurt {kurtosis(L.hp(y,1500)):7.1f} tonal {ton:5.1f} bands {' '.join('%5.0f'%v for v in fr)} {L._cc0[str(i)]['title'][:34]}")
win=float(sys.argv[1])
for i in ' '.join(sys.argv[2:]).split(): best(i,win)
