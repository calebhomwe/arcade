# who is how loud in the band, and how the energy is spread
import sys; sys.path.insert(0,'/home/claude/work/chloe-sound/build')
from songs import *
mx=Song.mix; rep={}
def spy(s,levels,**k):
    r={}
    for n,x in s.bus.items():
        g=levels.get(n,0); g=g[0] if isinstance(g,tuple) else g; r[n]=lufs(x[:int(s.len*SR)]*db(g)) if np.abs(x).max()>1e-5 else -99
    rep['r']=r; return mx(s,levels,**k)
Song.mix=spy; B=INSTR()
for n,(f,al) in PIECES.items():
    for c in al:
        y=f(c,B); r=rep['r']; top=max(r.values()); F=np.abs(np.fft.rfft(y.mean(1)))**2; q=np.fft.rfftfreq(len(y),1/SR); T=F.sum()
        bd=[10*np.log10(F[(q>=a)&(q<b)].sum()/T+1e-9) for a,b in ((40,120),(120,300),(300,800),(800,2000),(2000,5000),(5000,12000))]
        w=lambda z:20*np.log10(np.sqrt(np.mean((y[:,0]-y[:,1])**2))/np.sqrt(np.mean((y[:,0]+y[:,1])**2)))
        print(n,c,{k:round(v-top,1) for k,v in r.items()},'bands',' '.join('%.0f'%b for b in bd),'width',round(w(0),1))
