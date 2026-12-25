# An offline band made of real, freely licensed instrument recordings (all CC0).
from lib import *
import glob, re
I=ROOT+'/inst/'
N={'c':0,'db':1,'c#':1,'d':2,'eb':3,'d#':3,'e':4,'f':5,'gb':6,'f#':6,'g':7,'ab':8,'g#':8,'a':9,'bb':10,'a#':10,'b':11}
def num(s): m=re.match(r'([a-g](?:#|b(?=\d))?)(\d)$',s.lower()); return 12*(int(m[2])+1)+N[m[1]]
_raw={}
try: TUNE=json.load(open(ROOT+'/build/tuning.json'))
except Exception: TUNE={}
def rd(p):
    if p not in _raw:
        x,sr=sf.read(p,always_2d=True); x=x.mean(1); x=x-np.mean(x)
        if sr!=SR: x=soxr.resample(x,sr,SR)
        _raw[p]=x
    return _raw[p]
def start(x,thr=-32):                       # drop silence before the attack
    e=env(x,2); k=int(np.argmax(e>e.max()*db(thr))); return max(0,k-int(.004*SR))
class Inst:                                 # layers: [(max velocity, {midi:[files]})]
    def __init__(s,layers,ms=250,ref=-20,shape=None,alt=0): s.alt=alt; s.L=layers; s.ms=ms; s.ref=ref; s.shape=shape; s.rr={}; s.c={}
    def one(s,p):
        if p not in s.c:
            x=rd(p); x=x[start(x):]; c=TUNE.get(os.path.relpath(p,I),0); c=0 if abs(c)>30 else c
            if abs(c)>1.5: x=speed(x,2**(-c/1200))
            s.c[p]=x*db(s.ref-hit(x[:int(1.5*SR)],s.ms))
        return s.c[p]
    def note(s,m,v,rng):
        lay=next((l for q,l in s.L if v<=q),s.L[-1][1]); ks=sorted(lay); d=min(abs(k-m) for k in ks)
        near=[k for k in ks if abs(k-m)<=d+s.alt]; near=[k for k in near if k!=s.rr.get('l')] or near; k=near[rng.integers(len(near))]; s.rr['l']=k; fs=lay[k]   # never the same string recording twice running
        i=(s.rr.get((id(lay),k),rng.integers(9))+1)%len(fs); s.rr[(id(lay),k)]=i
        x=s.one(fs[i]); r=2**((m-k)/12)*(1+rng.normal(0,.0006)); x=speed(x,r)
        return s.shape(x,m,v) if s.shape else x
g=lambda pat:sorted(glob.glob(I+pat))
def lay(files,rx):
    d={}
    for f in files:
        m=re.search(rx,os.path.basename(f))
        if m: d.setdefault(num(m[1]),[]).append(f)
    return d
SHG=I+'karoryfer.shinyguitar/Samples/acoustic/'
def INSTR():
    B={}
    nylon=lay(g('spanish-classical-guitar/samples/*.flac'),r'^([A-G]#?\d)\.flac')
    B['nylon']=Inst([(1.0,nylon)],alt=1,shape=lambda x,m,v:shelf(lp(x,3600+8000*v),2600,-1.5+2.5*v))
    arch=[lay(glob.glob(SHG+f'*_vl{k}_*_1.wav'),r'^([a-g]b?\d)_vl') for k in (1,2,3)]
    B['arch']=Inst([(.42,arch[0]),(.74,arch[1]),(1,arch[2])],shape=lambda x,m,v:shelf(shelf(lp(hp(x,75),4200+3200*v),1900,-4.5),4500,-5))
    pL,pH=[lay(g('upright-piano-KW/samples/*.flac'),r'^([A-G]#?\d)v%s\.flac'%c) for c in 'LH']
    B['piano']=Inst([(.66,pL),(1,pH)],ms=350,shape=lambda x,m,v:shelf(bell(lp(x,3400+9000*v),1700,1.5,.7),2600,-2.5+3*v))
    bs=[lay(g('dsmolken.double-bass/pizz/*.wav'),r'^pizz_([a-g]b?\d)_%s[a-d]\.wav'%c) for c in 'pmf']
    B['bass']=Inst([(.45,bs[0]),(.82,bs[1]),(1,bs[2])],ms=300,shape=lambda x,m,v:bell(shelf(hp(x,40),1800,-4),700,2.5,.8))
    B['uke']=Inst([(1,lay(g('ukulele1/samples/*.flac'),r'^([A-G]#?\d)\.flac'))],shape=lambda x,m,v:shelf(lp(x,2600+6000*v),2600,-3+2*v))
    S=I+'karoryfer.swirly-drums/Samples/'
    dr=lambda pat,k:[sorted(glob.glob(S+pat%i)) for i in range(1,k+1)]
    B['kit']=dict(tap=dr('snare_main/snare_hit_vl%d_*top.wav',6),hat=dr('hat_foot/hh_foot_vl%d_*.wav',5),ride=dr('ride/ride_vl%d_*.wav',6),kick=dr('kick_buzz/*vl%d_*.wav',6),stir=[sorted(glob.glob(S+'snare_stir/stir_dl%d_rr*.wav'%i)) for i in (1,2,3,4)])
    return B
KIT_REF=dict(tap=-20,hat=-20,ride=-20,kick=-18)
class Song:
    def __init__(s,bpm,beats,bars,swing=.5,seed=1,tail=2.2,drift=.004):
        s.bpm=bpm; s.nb=beats; s.bars=bars; s.sw=swing; s.rng=np.random.default_rng(seed); s.tail=tail
        s.len=beats*bars*60/bpm; n=int((s.len+tail+2)*SR); s.bus={}; s.n=n
        s.ph=s.rng.uniform(0,6.28,3); s.dr=drift; s.kc={}; s.ev=[]
    def t(s,beat):                          # beat -> seconds, with swing and a slowly breathing tempo; the ends stay on the grid
        b=int(np.floor(beat)); f=beat-b; f=f/.5*s.sw if f<=.5 else s.sw+(f-.5)/.5*(1-s.sw); u=(b+f)*60/s.bpm; w=u/s.len
        return u+s.dr*s.len*np.sin(np.pi*np.clip(w,0,1))*(.35*np.sin(2*np.pi*w+s.ph[0])+.2*np.sin(4*np.pi*w+s.ph[1]))*.35
    def add(s,bus,x,t,gain):
        L=s.bus.setdefault(bus,np.zeros(s.n)); a=int(max(0,t)*SR); m=min(len(x),s.n-a)
        if m>0: L[a:a+m]+=x[:m]*db(gain)
    def play(s,B,inst,m,beat,dur,v,bus=None,gain=0,late=0,jit=.008,rel=.12,ring=False):
        r=s.rng; w=beat/(s.nb*s.bars); v=float(np.clip(v*(1+r.normal(0,.055))*(.93+.13*np.sin(np.pi*min(1,w*1.05))),.08,1)); x=B[inst].note(m,v,r)
        s.ev.append((beat,min(dur,3 if not ring else dur+.5),m,bus or inst,v))
        t=s.t(beat)+late+r.normal(0,jit); e=s.t(beat+dur)+(0 if not ring else .6)+r.normal(0,.01); n=int(max(.05,e-t)*SR); q=int(rel*SR)
        if len(x)>n+q: x=x[:n+q].copy(); x[n:]*=np.cos(np.linspace(0,np.pi/2,len(x)-n))**2
        x=fade(x,.0008,.02); s.add(bus or inst,x,t,gain+18*np.log10(v/.6)+r.normal(0,.35))
    def strum(s,B,inst,notes,beat,dur,v,down=True,spread=.018,**k):
        ns=sorted(notes); ns=ns if down else ns[::-1]; sp=spread*(1+s.rng.normal(0,.2))
        for i,m in enumerate(ns): s.play(B,inst,m,beat,dur,v*(1-.05*i if down else .92-.04*i),late=k.get('late',0)+i*sp,jit=.003,**{a:b for a,b in k.items() if a not in('late','jit')})
    def drum(s,B,kind,beat,lv,gain=0,late=0,jit=.006,cutoff=7000):
        r=s.rng; fs=B['kit'][kind][lv-1]; p=fs[r.integers(len(fs))]
        if p not in s.kc: x=rd(p); x=x[start(x,-30):]; s.kc[p]=x*db(KIT_REF[kind]-hit(x,60))
        x=s.kc[p]; x=lp(speed(x,1+r.normal(0,.012)),cutoff); s.add('kit',fade(x,.0005,.05),s.t(beat)+late+r.normal(0,jit),gain+r.normal(0,.9))
    def fill(s,B,run=(),v=.36):               # the last bar leans into the next eight
        e=s.nb*s.bars
        for o,l,gn in ((1.0,2,-8),(.67,2,-7),(.34,3,-6)): s.drum(B,'tap',e-o,l,gn)
        for i,m in enumerate(run): s.play(B,'nylon',m,e-.5*(len(run)-i),.5,v*(1+.08*i),gain=-1,ring=True)
    def stir(s,B,layer,beat0,beat1,gain,cutoff=6500):
        fs=B['kit']['stir'][layer-1]; t=s.t(beat0); e=s.t(beat1); k=0
        while t<e-.05:
            x=rd(fs[s.rng.integers(len(fs))]); a=int(.3*SR); x=x[a:]; n=min(len(x),int((e-t+.35)*SR)); y=fade(x[:n],.25,.35); y=lp(hp(y,220),cutoff); y=y*db(-26-lufs(y)); s.add('kit',y,t,gain); t+=n/SR-.35
    def mix(s,levels,wet=-13,target=-24,pan=None,eq=None):
        Song.last=s.len
        pan=pan or {}; Ls=np.zeros(s.n); Rs=np.zeros(s.n); wL=np.zeros(s.n); wR=np.zeros(s.n)
        for k,x in s.bus.items():
            g_=levels.get(k,0); w=0
            if isinstance(g_,tuple): g_,w=g_
            if eq and k in eq: x=eq[k](x)
            x=x*db(g_); p=pan.get(k,0); a=(p+1)*np.pi/4; Ls+=x*np.cos(a)*1.414; Rs+=x*np.sin(a)*1.414; wL+=x*db(w); wR+=x*db(w)
        for src_,out,nm in ((wL,Ls,'roomL'),(wR,Rs,'roomR')):
            h=ir(nm); pre=int(.014*SR); r=signal.fftconvolve(hp(src_,160),h)[:s.n]; out[pre:]+=r[:s.n-pre]*db(wet)
        Y=np.stack([Ls,Rs],1); m=int((s.len+s.tail)*SR); Y=Y[:m]; q=int(1.3*SR); Y[-q:]*=(np.cos(np.linspace(0,np.pi/2,q))**2)[:,None]
        Y=np.stack([shelf(hp(Y[:,c],48),150,-2,False) for c in (0,1)],1); b=lufs(Y[:int(s.len*SR)]); Y*=db(target-b); pk=np.max(np.abs(Y))
        if pk>db(-3): G=limit(np.max(np.abs(Y),1),-3,look=.004,rel=.12)/np.maximum(np.max(np.abs(Y),1),1e-9); Y*=G[:,None]
        return Y
