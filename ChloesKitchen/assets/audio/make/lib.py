# Small audio toolbox for Chloe's Kitchen. Offline only; everything starts from recordings.
import json, os, numpy as np, soundfile as sf, soxr
from scipy import signal
SR=44100
ROOT=os.environ.get('CHLOE_SOUND','/home/claude/work/chloe-sound')
WAV=ROOT+'/fsd/wav/'; META=ROOT+'/fsd/meta/'
_cc0={o['id']:o for o in json.load(open(META+'cc0.json'))}
USED={}                                    # id -> set of sound names, for the credits
_cache={}
db=lambda g:10**(g/20)
def src(i):
    i=str(i)
    if i not in _cc0: raise SystemExit(i+' is not CC0')
    if i not in _cache:
        x,sr=sf.read(WAV+i+'.wav',always_2d=True); x=x.mean(1)
        if sr!=SR: x=soxr.resample(x,sr,SR)
        _cache[i]=x-np.mean(x)
    return _cache[i]
NOW=[None]
def cut(i,a=0,b=None):
    if NOW[0]: USED.setdefault(str(i),set()).add(NOW[0])
    x=src(i); return x[int(a*SR):None if b is None else int(b*SR)].copy()
def _bq(x,b,a): return signal.lfilter(b,a,x)
def hp(x,f,o=2): return signal.sosfilt(signal.butter(o,f,'hp',fs=SR,output='sos'),x)
def lp(x,f,o=2): return signal.sosfilt(signal.butter(o,min(f,SR*.49),'lp',fs=SR,output='sos'),x)
def shelf(x,f,g,hi=True,S=.7):             # high (or low) shelf, g in dB
    A=10**(g/40); w=2*np.pi*f/SR; c,s=np.cos(w),np.sin(w); al=s/2*np.sqrt((A+1/A)*(1/S-1)+2); q=2*np.sqrt(A)*al; k=1 if hi else -1
    b=[A*((A+1)+k*(A-1)*c+q),-2*k*A*((A-1)+k*(A+1)*c),A*((A+1)+k*(A-1)*c-q)]
    a=[(A+1)-k*(A-1)*c+q,2*k*((A-1)-k*(A+1)*c),(A+1)-k*(A-1)*c-q]
    return _bq(x,np.array(b)/a[0],np.array(a)/a[0])
def bell(x,f,g,q=1.0):
    A=10**(g/40); w=2*np.pi*f/SR; al=np.sin(w)/(2*q); c=np.cos(w)
    b=[1+al*A,-2*c,1-al*A]; a=[1+al/A,-2*c,1-al/A]; return _bq(x,np.array(b)/a[0],np.array(a)/a[0])
def speed(x,r):                            # r>1 = higher and shorter, like a tape
    return x if abs(r-1)<1e-4 else soxr.resample(x,SR,SR/r)
def fade(x,i=.002,o=.03):
    x=x.copy(); n=min(int(i*SR),len(x)//2); m=min(int(o*SR),len(x)//2)
    if n>0: x[:n]*=np.sin(np.linspace(0,np.pi/2,n))**2
    if m>0: x[-m:]*=np.cos(np.linspace(0,np.pi/2,m))**2
    return x
def env(x,ms=4):
    n=max(1,int(ms/1000*SR)); return np.sqrt(np.convolve(x*x,np.ones(n)/n,'same')+1e-14)
def trim(x,thr=-34,pre=.003,tail=-46,mn=.05,o=.04):   # start just before the event, end where it has died away
    e=20*np.log10(env(x,3)); p=int(np.argmax(e)); t=e[p]; i=p
    q=int(.012*SR)
    while i>0 and np.max(e[max(0,i-q):i+1])>t+thr: i-=1
    s=max(0,i-int(pre*SR)); w=int(.03*SR); j=len(x)-1
    f=20*np.log10(env(x,25))
    while j>p+int(mn*SR) and f[j]<t+tail: j-=1
    return fade(x[s:min(len(x),j+w)],.0015,o)
def lead(x,sec=.06):                       # the hit must come at once: at most `sec` after the start
    p=int(np.argmax(env(x,3))); s=max(0,p-int(sec*SR)); return fade(x[s:],min(.012,sec*.4),.01) if s>0 else x
def hump(x,at=.4,k=1.0):                   # shape a rubbing noise like a stroke of the hand
    n=len(x); t=np.linspace(0,1,n); w=np.where(t<at,np.sin(np.pi/2*t/at),np.cos(np.pi/2*(t-at)/(1-at))); return x*np.clip(w,0,1)**k
def nrm(x): return x/np.max(np.abs(x))
def denoise(x,noise,red=16,k=1.6,n=1024):   # gentle spectral gate against a noise sample
    h=n//4; w=np.hanning(n+1)[:-1]; pad=lambda y:np.pad(y,(n,n+(-len(y))%h))
    def st(y): y=pad(y); return np.array([np.fft.rfft(y[i:i+n]*w) for i in range(0,len(y)-n+1,h)])
    N=np.sqrt(np.mean(np.abs(st(noise))**2,0))+1e-9; X=st(x); M=np.abs(X)
    g=np.clip((M-k*N)/np.maximum(M,1e-9),0,1); g=np.maximum(g,db(-red))
    g=signal.convolve2d(g,np.outer([.25,.5,.25],[.2,.6,.2]),mode='same',boundary='symm')
    Y=X*g; out=np.zeros(len(pad(x))); nm=np.zeros_like(out)
    for a,i in enumerate(range(0,len(out)-n+1,h)): out[i:i+n]+=np.fft.irfft(Y[a],n)*w; nm[i:i+n]+=w*w
    return (out/np.maximum(nm,1e-6))[n:n+len(x)]
def mix(*L):                               # (x, dB, seconds)
    L=[(l+(0,0))[:3] if isinstance(l,tuple) else (l,0,0) for l in L]
    n=max(int(t*SR)+len(x) for x,g,t in L); y=np.zeros(n)
    for x,g,t in L: a=int(t*SR); y[a:a+len(x)]+=x*db(g)
    return y
# ---- loudness: K weighting (BS.1770), gated, plus a quick "how loud is the hit"
def kw(x):
    f0,G,Q=1681.974450955533,3.999843853973347,.7071752369554196; K=np.tan(np.pi*f0/SR); Vh=10**(G/20); Vb=Vh**.4996667741545416; a0=1+K/Q+K*K
    y=_bq(x,[(Vh+Vb*K/Q+K*K)/a0,2*(K*K-Vh)/a0,(Vh-Vb*K/Q+K*K)/a0],[1,2*(K*K-1)/a0,(1-K/Q+K*K)/a0])
    f0,Q=38.13547087602444,.5003270373238773; K=np.tan(np.pi*f0/SR); a0=1+K/Q+K*K
    return _bq(y,[1,-2,1],[1,2*(K*K-1)/a0,(1-K/Q+K*K)/a0])
def hit(x,ms=80):                          # loudest 80 ms, K weighted, dB
    y=kw(np.pad(x,(int(.1*SR),int(.1*SR)))); n=int(ms/1000*SR); c=np.cumsum(np.concatenate([[0],y*y])); r=(c[n:]-c[:-n])/n
    return -.691+10*np.log10(r.max()+1e-12)
def lufs(x):
    y=kw(x) if x.ndim==1 else None
    if y is None: P=[kw(x[:,c]) for c in range(x.shape[1])]
    else: P=[y]
    n,h=int(.4*SR),int(.1*SR); L=len(P[0])
    if L<n: P=[np.pad(p,(0,n-L)) for p in P]; L=n
    z=np.array([sum(np.mean(p[i:i+n]**2) for p in P) for i in range(0,L-n+1,h)])+1e-12; l=-.691+10*np.log10(z)
    g=z[l>-70]
    if len(g)==0: return -99
    r=-.691+10*np.log10(g.mean())-10; g=z[(l>-70)&(l>r)]; return -.691+10*np.log10(g.mean())
def limit(x,c=-1.5,look=.0015,rel=.018):     # look-ahead peak limiter
    t=db(c); n=int(look*SR); a=np.abs(x); g=np.minimum(1,t/np.maximum(a,1e-9))
    from scipy.ndimage import minimum_filter1d
    g=minimum_filter1d(g,2*n+1); r=np.exp(-1/(rel*SR)); o=np.empty_like(g); s=1.
    for i in range(len(g)): s=g[i] if g[i]<s else min(g[i],s+(1-s)*(1-r)); o[i]=s
    k=np.hanning(n+2)[1:-1]; o=np.convolve(o,k/k.sum(),'same'); return x*np.minimum(o,1)
def level(x,target,peak=-2.0):             # bring the hit to a target, limiting only the very top
    y=x*db(target-hit(x)); p=np.max(np.abs(y))
    return limit(y,peak) if p>db(peak) else y
# ---- one real room for everything: made from claps recorded in a landing and a living room (CC0)
def _ir(i,sec,skip=.004,slow=1.0,lo=170,hi=9000):
    x=src(i); p=int(np.argmax(env(x,1)>.5*env(x,1).max())); y=x[p:p+int(sec*SR*1.2)]
    F=np.fft.rfft(y,65536); m=np.abs(F); f=np.fft.rfftfreq(65536,1/SR); lf=np.log2(np.maximum(f,20)); grid=np.linspace(np.log2(20),np.log2(22000),120)
    s=np.array([np.sqrt(np.mean(m[(lf>g-.35)&(lf<=g+.35)]**2)+1e-12) for g in grid]); inv=np.interp(lf,grid,1/s); ref=np.median(inv[(f>400)&(f<3000)])
    inv=np.clip(inv/ref,db(-14),db(10)); y=np.fft.irfft(F*inv)[:len(y)]
    y=y[int(skip*SR):]; y=y[:int(sec*SR)]; y=fade(y,.002,sec*.45)
    if slow!=1: y=speed(y,1/slow)
    y=lp(hp(y,lo),hi); return y/np.sqrt(np.sum(y*y))
_IR={}
def ir(name):
    if name not in _IR:
        _IR[name]=dict(kitchen=lambda:_ir('180785',.32),roomL=lambda:_ir('180796',.62,slow=1.35,hi=6500),roomR=lambda:_ir('180764',.62,slow=1.35,hi=6500))[name]()
    return _IR[name]
def room(x,wet=-20,name='kitchen'):
    r=signal.fftconvolve(x,ir(name)); y=np.zeros(max(len(r),len(x))); y[:len(x)]+=x; y[:len(r)]+=r*db(wet); return y
# ---- loops
def steady(x,ms=600,amt=1.0):              # even out slow level drift
    n=int(ms/1000*SR); e=np.sqrt(signal.fftconvolve(np.pad(x*x,(n,n),'reflect'),np.hanning(n)/np.hanning(n).sum(),'same')[n:-n]+1e-12)
    return x*(np.median(e)/e)**amt
def loop(x,xf=.4):                         # equal-power crossfade of the end into the start: seamless
    n=int(xf*SR); a,b=x[:n],x[-n:]; t=np.linspace(0,np.pi/2,n); y=x[:-n].copy(); c=np.corrcoef(a,b)[0,1]
    y[:n]=(a*np.sin(t)+b*np.cos(t))/np.sqrt(1+max(0,c)*np.sin(2*t)); return y
