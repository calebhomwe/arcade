# The music. Three original pieces and two traditional carols (public domain tunes), written note by note and played by band.py.
from band import *
P={'C':0,'Db':1,'C#':1,'D':2,'Eb':3,'D#':3,'E':4,'F':5,'F#':6,'Gb':6,'G':7,'Ab':8,'G#':8,'A':9,'Bb':10,'A#':10,'B':11}
Q={'':(0,4,7),'m':(0,3,7),'7':(0,4,7,10),'m7':(0,3,7,10),'maj7':(0,4,7,11),'6':(0,4,7,9),'m6':(0,3,7,9),'dim':(0,3,6,9),'sus':(0,5,7,10),'add9':(0,4,7,14)}
def ch(s):
    s,_,b=s.partition('/'); m=re.match(r'([A-G][b#]?)(.*)',s); r=P[m[1]]; return r,[ (r+i)%12 for i in Q[m[2]]],P[b] if b else r
def near(pc,c):                             # the note of that name closest to c
    return min((o*12+pc for o in range(1,9)),key=lambda n:(abs(n-c),n))
def voicing(pcs,lo,hi,n=4,prev=None):       # close voicing between lo and hi that moves as little as possible
    c=[m for m in range(lo,hi+1) if m%12 in pcs]; best=None
    from itertools import combinations
    for v in combinations(c,n):
        if len({x%12 for x in v})<min(n,len(set(pcs))): continue
        if any(b-a<3 for a,b in zip(v,v[1:])) or v[-1]-v[0]>19: continue
        k=sum(abs(a-b) for a,b in zip(v,prev)) if prev else abs(np.mean(v)-(lo+hi)/2)*2
        if best is None or k<best[0]: best=(k,v)
    return best[1] if best else tuple(c[:n])
def mel(s,B,inst,line,v=.62,late=.012,gain=0,bus=None,legato=1.0,beat0=0,tr=0):
    # line: "note:beats note:beats ..." ; r = rest ; ! louder ; ~ grace from below
    t=beat0; T=[]
    for w in line.split():
        n,_,d=w.partition(':'); d=float(d)
        if n!='r': T.append((n,t,d))
        t+=d
    N=len(T)
    for i,(n,b,d) in enumerate(T):
        acc=1.18 if '!' in n else 1; gr='~' in n; m=num(n.strip('!~'))+tr; arc=.9+.2*np.sin(np.pi*(i+.5)/N); beat=1.06 if abs(b%s.nb)<.01 else .97 if abs(b%1)<.01 else .88
        if gr: s.play(B,inst,m-1,b-.09,.12,v*.5,late=late,gain=gain,bus=bus)
        s.play(B,inst,m,b,d*legato,v*acc*arc*beat,late=late,gain=gain,bus=bus,rel=.16,ring=inst in('nylon','uke','arch') and d>=1)
    return t
def bassline(s,B,chords,pat,v=.55,gain=0):  # pat: [(beat, 'r'|'5'|'a' approach|'o', dur, vel)]
    flat=[(b,c) for b,c in chords]; prev=None
    for i,(b,c) in enumerate(flat):
        r,pcs,bn=ch(c); nx=ch(flat[(i+1)%len(flat)][1])[2]; ln=(flat[i+1][0] if i+1<len(flat) else s.nb*s.bars)-b
        root=near(bn,33 if prev is None else np.clip(prev,30,38)); root=root+12 if root<28 else root-12 if root>43 else root
        for o,k,d,vv in pat:
            if o>=ln: continue
            fifth=near((r+7)%12,root+5) if (r+7)%12 in pcs else root
            nxr=near(nx,root); m={'r':root,'5':fifth,'o':root+12 if root<34 else fifth,'a':nxr+(1 if nxr<root else -1 if nxr>root else 2)}[k]
            m=m+12 if m<28 else m; s.play(B,'bass',m,b+o,min(d,ln-o),v*vv,late=-.004,gain=gain,rel=.09)
        prev=root

def home(sec,B):                            # "Sunday Kitchen", G major, easy swing
    S={'A':['G','Bm7','C','Cm6','G/D','E7',('Am7','D7'),'G'],'B':['C','G/B','Am7','G','C','G/B','A7','D7'],'C':['Em7','C','G','D7','Em7','A7',('Am7','D7'),'G']}[sec]
    s=Song(88,4,8,swing=.57,seed={'A':11,'B':12,'C':13}[sec]); C=[]
    for i,c in enumerate(S): C+= [(i*4,c)] if isinstance(c,str) else [(i*4,c[0]),(i*4+2,c[1])]
    prev=None
    for i,(b,c) in enumerate(C):            # fingerpicked guitar: thumb and fingers
        r,pcs,bn=ch(c); ln=(C[i+1][0] if i+1<len(C) else 32)-b; v=voicing(pcs,52,69,4,prev); prev=v; low=near(bn,45)
        pat=[(0,'b',.62),(1,1,.42),(1.5,2,.36),(2,'5',.52),(2.5,3,.40),(3,2,.44),(3.5,1,.32)] if sec!='B' else [(0,'b',.6),(.5,1,.3),(1,'s',.46),(2,'5',.5),(2.5,2,.3),(3,'s',.42)]
        for o,k,vv in pat:
            if o>=ln: continue
            if k=='s': s.strum(B,'nylon',v[1:],b+o,.9,vv,spread=.012,gain=-3); continue
            m=low if k=='b' else near((r+7)%12,low+5) if k=='5' else v[k]
            s.play(B,'nylon',m,b+o,min(2.6,ln-o+.3),vv,gain=-2 if isinstance(k,int) else -1,ring=True)
    bassline(s,B,C,[(0,'r',1.7,1),(2,'5',1.5,.86),(3.5,'a',.4,.6)] if sec!='C' else [(0,'r',2.6,.95),(3,'5',.9,.6)],v=.52,gain=0)
    for bar in range(8):                    # brushes: a stirred bed, soft taps on two and four
        s.stir(B,1 if sec=='C' else 2,bar*4,bar*4+4,-3 if sec=='C' else -2)
        if sec!='C':
            for o,l,gn in ((1,3,-4),(3,3,-3),(2.5,1,-9),(3.5,2,-10)): s.drum(B,'tap',bar*4+o,l,gn)
        s.drum(B,'hat',bar*4+1,2,-13); s.drum(B,'hat',bar*4+3,2,-12)
        if sec!='C': s.drum(B,'kick',bar*4,2,-9); s.drum(B,'kick',bar*4+2,1,-13)
    s.fill(B,(50,52,54) if sec!='B' else (45,47,48))
    if sec=='A':
        mel(s,B,'arch','b4:1 a4:.5 g4:.5 d5:1.5 b4:.5  a4:1.5 b4:.5 f#4:2  g4:1 a4:.5 g4:.5 e5!:1.5 d5:.5  c5:1 eb5:1 d5:.5 c5:.5 a4:1  b4:2 g4:.5 a4:.5 b4:1  d5!:1 b4:1 g#4:2  a4:1 c5:1 b4:.5 a4:.5 f#4:1  g4:3 r:1',v=.62,gain=2)
        for b,n in ((7,'d4 a4'),(23,'e4 d5'),(31,'d4 g4 b4')): s.strum(B,'piano',[num(x) for x in n.split()],b,.9,.3,spread=.006,gain=-3)
    if sec=='B':
        mel(s,B,'piano','e5:1.5 d5:.5 c5:1 g4:1  d5:2 b4:1 g4:1  c5:1.5 b4:.5 a4:1 e4:1  b4:3 d5:1  e5!:1 g5:1 e5:1 c5:1  d5:1.5 b4:.5 g4:2  a4:1 c#5:1 e5:1 c#5:1  d5:2 c5:1 a4:1',v=.52,gain=2)
        for i,c in enumerate(S): v=voicing(ch(c)[1],50,62,2); s.strum(B,'piano',v,i*4,3.4,.3,spread=.007,gain=-4)
    if sec=='C':
        mel(s,B,'piano','r:2 g4:.5 b4:.5 d5:1  r:2 e5:1 d5:1  b4:3 r:1  r:2 a4:.5 c5:.5 d5:1  r:2 b4:.5 d5:.5 g5:1  r:2 e5:1 c#5:1  c5:2 a4:1 f#4:1  g4:3 r:1',v=.42,gain=1)
    return s.mix(dict(nylon=(-2,0),arch=(0,1),piano=(-1,2),bass=(0,-7),kit=(-2.5,0)),wet=-12,pan=dict(nylon=-.35,arch=.12,piano=.3,kit=.2,bass=0))

def cook(sec,B):                            # "Little Hands", D major, light and moving, no big tune: it sits under the action
    S={'A':['D','D/F#','G','A7','D','Bm7','G','A7'],'B':['G','D/F#','Em7','A7','G','D/F#',('Em7','A7'),'D'],'C':['Bm7','G','D','A','Bm7','G','Em7','A7']}[sec]
    s=Song(106,4,8,swing=.54,seed={'A':21,'B':22,'C':23}[sec]); C=[]
    for i,c in enumerate(S): C+= [(i*4,c)] if isinstance(c,str) else [(i*4,c[0]),(i*4+2,c[1])]
    prev=None
    for i,(b,c) in enumerate(C):
        r,pcs,bn=ch(c); ln=(C[i+1][0] if i+1<len(C) else 32)-b; v=voicing(pcs,54,71,4,prev); prev=v; low=near(bn,44)
        pat=[(0,'b',.56),(.5,2,.30),(1,'5',.42),(1.5,3,.36),(2,'b',.5),(2.5,1,.32),(3,'5',.42),(3.5,3,.34)] if i%2==0 else [(0,'b',.56),(.5,3,.33),(1,'5',.42),(1.5,1,.32),(2,'b',.5),(2.5,2,.34),(3,'5',.4),(3.5,1,.30)]
        for o,k,vv in pat:
            if o>=ln: continue
            m=low if k=='b' else near((r+7)%12,low+5) if k=='5' else v[k]; s.play(B,'nylon',m,b+o,min(1.6,ln-o+.2),vv,gain=-2,ring=True)
    bassline(s,B,C,[(0,'r',1.5,1),(2,'5',1.2,.82),(3.5,'a',.4,.55)] if sec!='C' else [(0,'r',2.2,1),(2.5,'5',1.2,.7)],v=.5)
    for bar in range(8):
        s.stir(B,2,bar*4,bar*4+4,-4)
        for o,l,gn in ((1,3,-4),(3,4,-5),(1.5,1,-11),(2.5,1,-10),(3.5,2,-10)): s.drum(B,'tap',bar*4+o,l,gn)
        s.drum(B,'hat',bar*4+1,2,-12); s.drum(B,'hat',bar*4+3,2,-12); s.drum(B,'kick',bar*4,2,-8); s.drum(B,'kick',bar*4+2,2,-11)
    s.fill(B,(45,47,49) if sec!='B' else (54,52,50))
    if sec=='A': mel(s,B,'uke','r:2 a4:.5 b4:.5 d5:1  r:2 a4:.5 f#4:.5 a4:1  r:2 b4:.5 d5:.5 g5:1  e5:1 c#5:1 r:2  r:2 a4:.5 b4:.5 d5:1  r:2 f#5:.5 e5:.5 d5:1  b4:1 d5:1 r:2  c#5:1 e5:1 r:2',v=.46,gain=0)
    if sec=='B': mel(s,B,'piano','b4:1 d5:1 r:2  a4:1 d5:1 r:2  g4:.5 b4:.5 e5:1 r:2  e5:.5 c#5:.5 a4:1 r:2  b4:1 d5:1 g5:1 r:1  f#5:1 d5:1 r:2  e5:.5 d5:.5 b4:1 c#5:.5 b4:.5 a4:1  d5:2 r:2',v=.44,gain=1)
    if sec=='C':
        for i,c in enumerate(S): v=voicing(ch(c)[1],57,74,3); s.strum(B,'piano',v,i*4,2.8,.32,spread=.009,gain=-2); s.play(B,'piano',v[-1]+(0 if i%2 else 0),i*4+2.5,1.2,.26,gain=-4)
    return s.mix(dict(nylon=(0,-1),uke=(-3,1),piano=(-3,2),bass=(-.5,-8),kit=(-2,-1)),wet=-14,pan=dict(nylon=-.3,uke=.35,piano=.32,kit=.15))

def bake(sec,B):                            # "Flour Waltz", F major, three in a bar
    S={'A':['F','F','Bb','F','Dm','Gm7','C7','C7','F','F7','Bb','Bbm6','F/C','D7',('Gm7','C7'),'F'],'B':['Bb','Bb','F','F','C7','C7','F','F7','Bb','Bdim','F/C','D7','Gm7','C7','F','C7']}[sec]
    s=Song(112,3,16,swing=.55,seed={'A':31,'B':32}[sec]); C=[]
    for i,c in enumerate(S): C+= [(i*3,c)] if isinstance(c,str) else [(i*3,c[0]),(i*3+2,c[1])]
    prev=None
    for i,(b,c) in enumerate(C):
        r,pcs,bn=ch(c); ln=(C[i+1][0] if i+1<len(C) else 48)-b; v=voicing(pcs,55,70,3,prev); prev=v; low=near(bn,45)
        s.play(B,'nylon',low,b,min(ln,2.4),.52,gain=-1,ring=True)
        if ln>=3: s.strum(B,'nylon',v,b+1,.8,.40,spread=.011,gain=-3); s.strum(B,'nylon',v,b+2,.75,.34,spread=.011,gain=-3,down=(i%4!=3))
    bassline(s,B,C,[(0,'r',2.0,1)] if sec=='A' else [(0,'r',1.8,1),(2,'5',.8,.55)],v=.54)
    for bar in range(16):
        s.stir(B,2,bar*3,bar*3+3,-5); s.drum(B,'tap',bar*3+1,2,-6); s.drum(B,'tap',bar*3+2,3,-6); s.drum(B,'kick',bar*3,2,-10)
        if bar%2: s.drum(B,'tap',bar*3+2.5,1,-12)
        s.drum(B,'hat',bar*3+1,1,-14); s.drum(B,'hat',bar*3+2,2,-14)
    s.fill(B,(48,50,52))
    if sec=='A': mel(s,B,'piano','c5:2 a4:1 c5:2 f5:1 d5:2 bb4:1 c5:3 a4:2 d5:1 bb4:2 g4:1 bb4:1 a4:1 g4:1 c5:3 c5:2 a4:1 c5:2 eb5!:1 d5:2 f5:1 db5:2 bb4:1 c5:2 a4:1 f#4:2 a4:1 bb4:1 g4:1 e4:1 f4:3',v=.56,gain=2)
    if sec=='B':
        mel(s,B,'arch','f5:2 d5:1 bb4:2 d5:1 c5:2 a4:1 f4:3 e5:2 c5:1 bb4:2 g4:1 a4:1 bb4:1 b4:1 c5:2 eb5:1 f5!:2 d5:1 f5:2 d5:1 c5:2 a4:1 c5:1 a4:1 f#4:1 g4:2 bb4:1 e5:1 d5:1 bb4:1 a4:2 f4:1 g4:3',v=.6,gain=2)
        for i in range(0,16,2): v=voicing(ch(S[i])[1],57,69,2); s.strum(B,'piano',v,i*3+1,1.8,.26,spread=.006,gain=-4)
    return s.mix(dict(nylon=(-2,0),arch=(-1,1),piano=(0,1),bass=(0,-7),kit=(-2,0)),wet=-12,pan=dict(nylon=-.35,arch=.15,piano=.22,kit=.18))

_SL=[None]
def sleigh():                               # soft sleigh bells, recorded
    if _SL[0] is None:
        x=lp(hp(cut('127552',0,None),900),6500); e=env(x,6); o=[]; last=-1
        d=np.diff(np.log(env(x,12)+1e-6)); 
        k=int(.004*SR); idx=[i for i in range(0,len(x)-SR//3,k) if e[i:i+k].max()>e.max()*.30 and e[max(0,i-int(.05*SR)):i].max(initial=0)<e[i:i+k].max()*.55]
        for i in idx:
            if i-last>.16*SR: o.append(fade(x[max(0,i-40):i+int(.42*SR)],.001,.25)); last=i
        _SL[0]=[y*db(-22-hit(y,60)) for y in o[:12]] or [fade(x[:int(.4*SR)],.001,.2)]
    return _SL[0]
def bells(s,beats,gain):
    H=sleigh()
    for b,g_ in beats: s.add('bells',H[s.rng.integers(len(H))],s.t(b)+s.rng.normal(0,.006),gain+g_+s.rng.normal(0,1))
def xmas(sec,B):
    if sec in 'AB':                         # The First Noel (trad., 3/4) in D
        S={'A':['D','D','G','D','G',('D','A7'),('D','G'),'D']*2,'B':['D','D','G','D','G',('D','A7'),('D','G'),'D']}[sec]; n=len(S)
        s=Song(96,3,n,swing=.5,seed={'A':41,'B':42}[sec]); C=[]
        for i,c in enumerate(S): C+= [(i*3,c)] if isinstance(c,str) else [(i*3,c[0]),(i*3+(1 if c==('D','G') else 2),c[1])]
        prev=None
        for i,(b,c) in enumerate(C):
            r,pcs,bn=ch(c); ln=(C[i+1][0] if i+1<len(C) else n*3)-b; v=voicing(pcs,54,71,4,prev); prev=v; low=near(bn,42)
            for o,k,vv in ((0,'b',.52),(.5,1,.32),(1,2,.36),(1.5,3,.36),(2,2,.34),(2.5,1,.28)):
                if o<ln: s.play(B,'nylon',low if k=='b' else v[k],b+o,min(2.6,ln-o+.4),vv,gain=-2,ring=True)
        bassline(s,B,C,[(0,'r',2.3,1)],v=.46)
        for bar in range(n): bells(s,[(bar*3+1,-4),(bar*3+2,-2)] if sec=='B' or bar>=8 else [(bar*3+2,-5)],-16); s.stir(B,1,bar*3,bar*3+3,-6)
        v1='d4:1.5 e4:.5 f#4:.5 g4:.5  a4:2 b4:.5 c#5:.5  d5:1 c#5:1 b4:1  a4:2 b4:.5 c#5:.5  d5:1 c#5:1 b4:1  a4:1 b4:1 c#5:1  d5:1 a4:1 g4:1  f#4:2'
        if sec=='A': mel(s,B,'arch',v1+' f#4:.5 e4:.5',v=.58,gain=2); mel(s,B,'piano',v1+' r:1',v=.5,gain=2,beat0=24)
        else:
            mel(s,B,'piano','d4:1.5 e4:.5 f#4:.5 g4:.5  a4:2 d5:.5 c#5:.5  b4:2 b4:1  a4:3  d5!:1 c#5:1 b4:1  a4:1 b4:1 c#5:1  d5:1 a4:1 g4:1  f#4:3',v=.54,gain=2)
            mel(s,B,'arch','r:3 f#4:2 a4:.5 a4:.5 g4:2 g4:1 f#4:3 b4:1 a4:1 g4:1 f#4:1 f#4:1 e4:1 f#4:1 f#4:1 e4:1 d4:3',v=.4,gain=0)
        return s.mix(dict(nylon=(-1,0),arch=(0,1),piano=(0,1),bass=(-.5,-7),kit=(-5,0),bells=(8,1)),wet=-11,pan=dict(nylon=-.3,arch=.12,piano=.28,kit=.2,bells=-.1))
    # Deck the Halls (trad. Welsh, 4/4) in D, unhurried
    S=['D','D',('A7','D'),('A7','D')]*2+['A7',('D','A'),('D','A'),('E7','A'),'D','D',('G','D'),('A7','D')]
    s=Song(112,4,16,swing=.53,seed=43); C=[]
    for i,c in enumerate(S): C+= [(i*4,c)] if isinstance(c,str) else [(i*4,c[0]),(i*4+2,c[1])]
    prev=None
    for i,(b,c) in enumerate(C):
        r,pcs,bn=ch(c); ln=(C[i+1][0] if i+1<len(C) else 64)-b; v=voicing(pcs,54,71,4,prev); prev=v; low=near(bn,44)
        for o,k,vv in ((0,'b',.54),(.5,2,.28),(1,'s',.40),(2,'5',.48),(2.5,1,.28),(3,'s',.38),(3.5,3,.26)):
            if o>=ln: continue
            if k=='s': s.strum(B,'nylon',v[1:],b+o,.8,vv,spread=.012,gain=-3)
            else: s.play(B,'nylon',low if k=='b' else near((r+7)%12,low+5) if k=='5' else v[k],b+o,min(1.6,ln-o+.2),vv,gain=-2,ring=True)
    bassline(s,B,C,[(0,'r',1.6,1),(2,'5',1.4,.85)],v=.5)
    for bar in range(16):
        bells(s,[(bar*4+1,-3),(bar*4+3,-2),(bar*4+2,-7)],-16); s.stir(B,1,bar*4,bar*4+4,-6)
        for o,l,gn in ((1,2,-8),(3,3,-8)): s.drum(B,'tap',bar*4+o,l,gn)
    a='a4:1.5 g4:.5 f#4:1 e4:1  d4:1 e4:1 f#4:1 d4:1  e4:.5 f#4:.5 g4:.5 e4:.5 f#4:1.5 e4:.5  d4:1 c#4:1 d4:2'
    mel(s,B,'piano',a,v=.54,gain=2); mel(s,B,'arch',a,v=.58,gain=2,beat0=16)
    mel(s,B,'piano','e4:1.5 f#4:.5 g4:1 e4:1  f#4:1.5 g4:.5 a4:1 e4:1  f#4:.5 g#4:.5 a4:1 b4:.5 c#5:.5 d5:1  c#5:1 b4:1 a4:2',v=.52,gain=2,beat0=32)
    mel(s,B,'arch','a4:1.5 g4:.5 f#4:1 e4:1  d4:1 e4:1 f#4:1 d4:1  b4:.5 b4:.5 b4:.5 b4:.5 a4:1.5 g4:.5  f#4:1 e4:1 d4:2',v=.6,gain=2,beat0=48)
    return s.mix(dict(nylon=(-2,0),arch=(0,1),piano=(0,1),bass=(-.5,-7),kit=(-5,0),bells=(8,1)),wet=-12,pan=dict(nylon=-.3,arch=.12,piano=.28,kit=.2,bells=-.1))

def chord(kind,B):                          # the medal: one warm chord, no tune
    s=Song(60,4,1,seed={'bronze':51,'silver':52,'gold':53}[kind],tail=.2,drift=0)
    if kind=='bronze': s.strum(B,'nylon',[43,50,55,59,64],.05,3,.5,spread=.034,ring=True)
    if kind=='silver':
        s.strum(B,'nylon',[43,50,55,59,62,67],.05,3.4,.55,spread=.036,ring=True); s.strum(B,'piano',[55,62,66,71],.32,3.0,.36,spread=.02,gain=-1)
    if kind=='gold':
        s.strum(B,'nylon',[43,50,55,59,62,67],.05,3.6,.62,spread=.04,ring=True); s.play(B,'bass',31,.05,3.2,.5,gain=1); s.strum(B,'piano',[55,59,62,66,69],.34,3.2,.42,spread=.03); s.strum(B,'piano',[74,79],.78,2.6,.32,spread=.05,gain=-1)
    m=s.mix(dict(nylon=(0,1),piano=(0,1),bass=(0,-7),kit=(-3,0)),wet=-9,target=-21,pan=dict(nylon=-.2,piano=.25)); L={'bronze':2.6,'silver':3.1,'gold':3.7}[kind]; m=m[:int(L*SR)]; q=int(1.2*SR); m[-q:]*=(np.cos(np.linspace(0,np.pi/2,q))**2)[:,None]; return m
PIECES=dict(home=(home,'ABC'),cook=(cook,'ABC'),bake=(bake,'AB'),xmas=(xmas,'ABC'))
if __name__=='__main__':
    import sys,time; out=ROOT+'/build/music'; os.makedirs(out,exist_ok=True); B=INSTR()
    for a in sys.argv[1:]:
        n,_,secs=a.partition(':'); t=time.time()
        if n=='medal':
            for k in ('bronze','silver','gold'): sf.write(f'{out}/medal_{k}.wav',chord(k,B),SR)
            continue
        f,al=PIECES[n]
        for c in secs or al:
            y=f(c,B); sf.write(f'{out}/{n}_{c}.wav',y,SR); print(n,c,round(len(y)/SR,2),'s LUFS',round(lufs(y),1),'peak',round(20*np.log10(np.abs(y).max()),1),'took',round(time.time()-t,1),flush=True); t=time.time()
