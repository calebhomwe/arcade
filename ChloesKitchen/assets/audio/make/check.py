# harmony check: which notes rub against each other, and how long
import sys; from songs import *
NM=['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B']; nn=lambda m:NM[m%12]+str(m//12-1)
S0=Song.mix; got=[]
def fake(s,*a,**k): got.append(s); return np.zeros((SR,2))
Song.mix=fake
class Dummy:
    def note(s,m,v,r): return np.zeros(64)
B={k:Dummy() for k in ('nylon','arch','piano','bass','uke')}; B['kit']=dict(tap=[['x']]*6,hat=[['x']]*5,ride=[['x']]*6,kick=[['x']]*6,stir=[['x']]*4)
Song.drum=lambda *a,**k:None; Song.stir=lambda *a,**k:None
import songs; songs.sleigh=lambda:[np.zeros(64)]; songs.bells=lambda *a,**k:None
for n,(f,al) in PIECES.items():
    for c in al:
        got.clear(); f(c,B); E=sorted(got[0].ev); nb=got[0].nb; L=[]
        lead=[e for e in E]
        for i,a in enumerate(E):
            for b in E[i+1:]:
                if b[0]>=a[0]+a[1]: 
                    if b[0]>a[0]+4: break
                    continue
                iv=abs(a[2]-b[2]); ov=min(a[0]+a[1],b[0]+b[1])-b[0]; secs=ov*60/got[0].bpm
                if iv in(1,13) and secs>.28 and min(a[4],b[4])>.2 : L.append((round(b[0]//nb)+1,round(b[0]%nb,2),a[3],nn(a[2]),b[3],nn(b[2]),round(secs,2)))
        r={k:(min(e[2] for e in E if e[3]==k),max(e[2] for e in E if e[3]==k)) for k in {e[3] for e in E}}
        print(f'== {n} {c}: {len(E)} notes, ranges',{k:nn(v[0])+'-'+nn(v[1]) for k,v in r.items()},'rubs',len(L))
        for l in L[:14]: print('   bar',*l)
