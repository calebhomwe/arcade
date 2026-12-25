# The edit list: which piece of which recording becomes which sound.
from lib import *
G={}                                       # name -> dict(pack, takes, loud, ...)
LIFT=4.0                                    # overall level of the one-shots, dB
def group(name,pack,loud,takes,peak=-2.5,hipass=75,wet=None,ld=.06,**kw):
    NOW[0]=name; out=[]; loud+=LIFT
    for k,f in enumerate(takes):
        x=f() if callable(f) else f
        if hipass: x=hp(np.concatenate([np.zeros(200),x]),hipass)[200:]
        if ld: x=lead(x,ld)
        if wet is not None: x=room(x,wet)
        x=x[:max(1,np.max(np.nonzero(np.abs(x)>np.max(np.abs(x))*db(-56))[0]))]
        x=fade(x,.001,min(.05,len(x)/SR*.3)); out.append(level(x,loud,peak))
    h=[hit(x) for x in out]; lo=min(h)+2.2; out=[x*db(min(0,lo-v)) for x,v in zip(out,h)]   # nobody sticks out by more than 2.2 dB
    G[name]=dict(pack=pack,takes=out,**kw); NOW[0]=None
def looped(name,pack,loud,x,**kw):         # a seamless loop, already prepared; loudness = LUFS
    y=np.tile(x,int(np.ceil(3*SR/len(x)))+1); g=loud-lufs(y); x=x*db(g); p=np.max(np.abs(x))
    if p>db(-3): z=limit(np.concatenate([x,x,x]),-3); x=z[len(x):2*len(x)]
    G[name]=dict(pack=pack,takes=[x],loop=True,**kw)
def tk(i,a,b,**k): return trim(cut(i,a,b),**k)

# ---- wood of the chopping board, laid under every cut
BOARD=[('103999',.005,.2),('103999',.245,.44),('103999',.465,.66),('103999',.69,.92),('406278',0,.25),('406277',0,.3)]
def board(k,f=1900,r=1.0): i,a,b=BOARD[k%len(BOARD)]; return speed(lp(hp(fade(cut(i,a,b),.0005,.06),110),f),r)/.35
def on_board(x,k,g=-9,r=1.0,f=1900):       # put the wood exactly under the loudest moment of the cut
    x=x/np.max(np.abs(x)); p=int(np.argmax(env(x,3))); b=board(k,f,r); b=b/np.max(np.abs(b)); q=int(np.argmax(env(b,2)))
    return mix((x,0,0),(b,g,max(0,(p-q)/SR)))

def cuts():
    H=lambda x:shelf(x,5200,-6)
    group('chop_hard','cut',-18,[
        lambda:on_board(H(tk('360794',.5,1.1)),0,-6), lambda:on_board(H(tk('360794',2.5,3.1)),1,-6,.94), lambda:on_board(H(tk('360794',3.78,4.25)),2,-7,1.05),
        lambda:on_board(H(tk('360794',5.42,5.95)),3,-6,.97), lambda:on_board(H(hp(tk('87984',8.1,8.6),90)),0,-9,1.03), lambda:on_board(H(hp(tk('87984',5.5,5.85),90)),2,-9,.92)],wet=-24)
    let=lambda a,b:shelf(tk('125521',a,b,thr=-22),5000,-4)
    leek=lambda a,b:shelf(tk(denoise(cut('360786',a,b),cut('360786',.55,1.2),22),thr=-20) if False else trim(denoise(cut('360786',a,b),cut('360786',.55,1.2),22),thr=-20),5000,-5)
    def C(a,b,k,crunch,g=-10,cg=-13):
        def f():
            x=on_board(lead(shelf(tk('360649',a,b),5200,-3),.05),k,g); y=crunch(); return mix((nrm(x),0,0),(nrm(lead(y,.05)),cg,0))
        return f
    group('chop_crisp','cut',-18,[C(8.28,8.72,0,lambda:let(4.3,4.6)),C(9.6,9.95,1,lambda:leek(.12,.36)),C(9.94,10.32,2,lambda:let(7.25,7.6)),C(10.36,10.72,3,lambda:leek(2.52,2.8)),
        C(11.08,11.5,0,lambda:let(8.6,8.9)),C(11.52,11.95,1,lambda:leek(3.76,4.0)),C(12.1,12.5,2,lambda:let(5.95,6.3))],wet=-25)
    group('chop_soft','cut',-19,[lambda:tk('360788',.42,.82),lambda:tk('360788',.8,1.2),lambda:tk('360788',1.2,1.62),lambda:tk('360790',.98,1.42),lambda:tk('360790',1.58,2.0),
        lambda:on_board(tk('188192',1.82,2.12),1,-8)],wet=-26)
    def herb(a,b,c,d,g): x=cut('378689',a,b); y=let(c,d); return mix((fade(x/np.max(np.abs(x)),.001,.05),0,0),(y/np.max(np.abs(y)),g,0))
    group('chop_herb','cut',-20,[lambda:herb(.445,.75,4.3,4.6,-11),lambda:herb(1.085,1.41,7.25,7.6,-12),lambda:herb(1.735,2.04,5.95,6.3,-10),lambda:herb(2.23,2.56,8.6,8.9,-12)],wet=-25)
    B=lambda a,b,k:lambda:mix((fade(cut('272223',a,b),.01,.03)/.12,0,0),(board(k,1500),-9,b-a-.02))
    group('chop_bread','cut',-19,[B(.5,1.06,0),B(1.05,1.53,1),B(1.72,2.24,2),B(7.42,7.95,3)],wet=-25,ld=0)
    nz=cut('348081',.4,.75)
    P=lambda a,b,r:lambda:hump(trim(shelf(hp(speed(denoise(cut('348081',a,b),cut('348081',.4,.75),20),r),420),4300,-10),thr=-22),.45,.6)
    group('peel','cut',-22,[P(.1,.36,.82),P(.82,1.05,.86),P(1.53,1.8,.8),P(2.61,2.82,.8),P(.82,1.05,.74)],hipass=300,wet=-26,ld=0)
    def gr(a,b,c,d,r): x=shelf(cut('420061',a,b),4600,-9); y=cut('104008',c,d); return speed(mix((fade(hp(x,300),.03,.06)/.25,-3,0),(fade(hp(y,200),.03,.08)/.3,0,.02)),r)
    group('grate','cut',-21,[lambda:gr(3.02,3.45,.2,.6,1.0),lambda:gr(4.02,4.42,.24,.62,1.08),lambda:gr(5.15,5.6,.18,.58,.95),lambda:gr(6.2,6.66,.22,.6,1.03)],hipass=180,wet=-26,ld=0)
    S=lambda a,b,k:lambda:mix((tk('360791',a,b,thr=-20)/.2,0,0),(board(k,2500,1.3),-14,(b-a)*.6))
    group('skewer','cut',-23,[S(.2,.42,4),S(1.22,1.45,5),S(2.38,2.62,4),S(3.65,3.9,5)],wet=-26,ld=.16)

def eggs():
    T=lambda i,a,b,r=1.0:lambda:shelf(speed(tk(i,a,b),r),6000,-5)
    group('eggtap','egg',-20,[T('429498',.09,.34),T('429498',.48,.8),T('429498',.09,.34,.92),T('429498',.48,.8,1.08)],wet=-24)
    K=lambda i,a,b,r=1.0,g=-6:lambda:shelf(bell(speed(tk(i,a,b,thr=-26),r),1600,2.5,.8),4800,g)
    group('crack','egg',-18,[K('250133',.98,1.42),K('429498',2.36,2.86),K('336625',.27,.62,.9,-8),K('336619',0,.2,.8,-10),K('336615',.05,.52,.92,-7)],hipass=110,wet=-24)
    group('eggopen','egg',-21,[K('336619',.23,.75,.86,-10),K('336628',.34,.78,.88,-10),K('336615',.05,.62,.85,-7),K('336621',.08,.52,.8,-11)],hipass=130,wet=-24)
    body=lambda k,r:lp(speed(tk('156907',*[(.1,.4),(1.05,1.35),(2.0,2.3),(3.1,3.4),(4.08,4.4)][k]),r),1400)/.25
    W=lambda i,a,b,r,k,g=-9,f=5200:lambda:mix((lp(speed(tk(i,a,b,thr=-26),r),f)/.35,0,0),(body(k,.62),g,.012))
    group('plop_egg','egg',-19,[W('166971',0,.4,.86,0),W('166972',0,.27,.8,1),W('166985',.56,.98,.88,2),W('166966',.04,.45,.85,3)],wet=-24)
    group('plop_berry','egg',-22,[W('166966',.04,.3,1.15,1,-4,3600),W('166972',0,.2,1.1,2,-4,3600),W('166950',.1,.3,1.0,3,-4,3400),W('166961',.1,.33,1.0,4,-4,3400)],wet=-24)
    group('plop_water','egg',-20,[W('166969',0,.5,.9,0,-14,6500),W('166980',0,.46,.9,1,-14,6500),W('166984',.08,.62,.92,2,-14,6500),W('166961',.08,.4,.86,4,-12,6500)],wet=-23)
    thud=lambda k,r=1.0:lp(speed(tk('104002',*[(.27,.5),(.5,.72),(.73,1.0)][k]),r),1500)/.12
    group('plop_dough','egg',-20,[lambda:mix((thud(0,.8),0,0),(lp(speed(cut('361717',0,.12),.6),1500)/.4,-6,0)),lambda:mix((thud(2,.85),0,0),(lp(speed(cut('361733',0,.12),.55),1400)/.15,-6,0)),
        lambda:mix((thud(1,.78),0,0),(lp(speed(cut('361738',0,.12),.58),1500)/.5,-6,0))],wet=-25)
    group('plop_heavy','egg',-20,[lambda:mix((lp(speed(tk('166969',0,.5),.68),4200)/.35,0,0),(thud(0,.7),-5,.01)),lambda:mix((lp(speed(tk('166980',0,.46),.64),4200)/.35,0,0),(thud(2,.7),-5,.01)),
        lambda:mix((lp(speed(tk('166984',.08,.62),.7),4200)/.35,0,0),(thud(1,.66),-5,.01))],wet=-23)
    V=lambda a,b:lambda:shelf(hp(fade(cut('325366',a,b),.004,.05),170),7000,-4)
    group('whisk','egg',-21,[V(13.0,13.18),V(13.19,13.375),V(13.385,13.57),V(13.58,13.765),V(13.78,13.955),V(14.16,14.37),V(14.555,14.73)],hipass=150,wet=-24)
    group('squeeze_lemon','egg',-21,[lambda:shelf(speed(tk('148972',.12,.5),.8),5000,-6),lambda:mix((shelf(speed(tk('148972',.12,.42),.66),5000,-7),0,0),(lp(tk('166950',.05,.6),4000)/.4,-10,.16)),
        lambda:shelf(speed(tk('402402',0,.36),.75),5000,-5)],hipass=130,wet=-24)
    puff=lambda i,a,b,r,f:hump(lp(speed(cut(i,a,b),r),f),.35,.8)
    wetb=lambda a,b,r,f:lp(speed(tk('148972',a,b),r),f)
    group('squeeze_sauce','egg',-22,[lambda:mix((nrm(puff('406647',2.2,2.46,.8,3000)),-3,0),(nrm(wetb(.14,.36,.55,2600)),0,.05)),lambda:mix((nrm(puff('406646',1.2,1.5,.82,3000)),-3,0),(nrm(wetb(.2,.45,.6,2400)),0,.07)),
        lambda:mix((nrm(puff('406647',2.2,2.46,.7,2800)),-3,0),(nrm(lp(speed(tk('166971',0,.4),.62),2200)),-1,.06))],hipass=140,wet=-25,ld=0)
    group('squeeze_cream','egg',-24,[lambda:mix((nrm(puff('406646',1.2,1.55,.6,1900)),0,0),(nrm(lp(speed(tk('166972',0,.2),.8),1700)),-9,.36)),lambda:mix((nrm(puff('406647',2.2,2.5,.55,1900)),0,0),(nrm(lp(speed(tk('166966',.04,.3),.85),1700)),-9,.34)),
        lambda:mix((nrm(puff('406646',1.2,1.55,.52,1800)),0,0),(nrm(lp(speed(tk('166950',.1,.3),.8),1700)),-9,.4))],hipass=140,wet=-25,ld=0)
    group('scrape','egg',-23,[lambda:shelf(fade(cut('398396',.3,.78),.03,.08),4500,-6),lambda:shelf(fade(speed(cut('413720',.01,.34),.85),.02,.08),4200,-9),
        lambda:fade(hp(cut('104008',.82,1.12),200),.02,.06),lambda:shelf(fade(speed(cut('398396',.34,.78),1.12),.03,.08),4500,-6)],hipass=160,wet=-25,ld=.14)

def dough():
    low=lambda k,r=1.0:lp(speed(tk('104002',*[(.27,.5),(.5,.72),(.73,1.0)][k%3]),r),1700)/.12
    cl=lambda i,a,b,r,f:lp(speed(tk(i,a,b),r),f)
    N=lambda i,a,b,r,k:lambda:mix((cl(i,a,b,r,2100)/np.max(np.abs(cl(i,a,b,r,2100))),0,0),(low(k,.82),-3,.002))
    group('slap','dough',-18,[N('361717',0,.2,.6,0),N('361733',0,.2,.56,1),N('361738',0,.2,.58,2),N('409614',0,.12,.55,0),N('399666',.6,.8,.52,2)],wet=-24)
    group('press','dough',-23,[lambda:mix((low(0,1.1),0,.05),(lp(cut('13849',2.42,2.6),2600)/.1,-9,0)),lambda:mix((low(1,1.16),0,.05),(lp(cut('13849',1.6,1.8),2600)/.1,-9,0)),
        lambda:mix((low(2,1.08),0,.06),(lp(cut('13849',.62,.82),2600)/.1,-9,0)),lambda:mix((low(0,1.22),0,.04),(lp(cut('14186',1.7,1.85),2600)/.3,-9,0))],wet=-26)
    group('fold','dough',-24,[lambda:hump(cut('13849',.02,.36),.3),lambda:hump(cut('13849',.42,.84),.6),lambda:hump(cut('13849',1.62,2.1),.35),lambda:hump(cut('13849',2.0,2.34),.55)],hipass=140,wet=-26,ld=0)
    group('season_salt','dough',-23,[lambda:shelf(fade(speed(cut('100006',.01,.42),r),.01,.1),6000,-5) for r in (1.0,)]+[lambda:shelf(fade(speed(cut('100006',.01,.42),1.12),.01,.1),6000,-5),
        lambda:shelf(hump(cut('416908',.9,1.16),.3,.8),5200,-9),lambda:shelf(hump(cut('416908',2.8,3.08),.3,.8),5200,-9)],hipass=300,wet=-27,ld=.09)
    group('season_pepper','dough',-23,[lambda:shelf(fade(cut('419991',1.38,1.84),.02,.08),6000,-6),lambda:shelf(fade(cut('419991',2.42,2.74),.002,.08),6000,-7),lambda:shelf(fade(cut('419991',3.12,3.52),.02,.08),6000,-6)],hipass=200,wet=-27,ld=.12)
    group('season_sprinkle','dough',-23,[lambda:shelf(tk('398892',.5,.68),5500,-5),lambda:shelf(tk('398892',.82,1.03),5500,-5),lambda:shelf(tk('398892',.24,.42),5500,-5),
        lambda:shelf(speed(tk('398892',.82,1.03),1.14),5500,-6)],hipass=240,wet=-26)
    group('season_flour','dough',-25,[lambda:lp(fade(cut('395357',.02,.4),.03,.14),3400),lambda:lp(fade(cut('395356',.02,.42),.03,.14),3400),lambda:lp(fade(speed(cut('395357',.02,.4),1.15),.03,.12),3600)],hipass=180,wet=-26,ld=.09)

def cook():
    Z=lambda i,a,b,g=-3,o=.5:lambda:shelf(fade(cut(i,a,b),.004,o),5200,g)
    group('sizzle','cook',-20,[Z('405753',.825,2.9,-3,1.3),Z('405754',.9,2.35,-3,.8),Z('405755',1.35,2.8,-3,.7),Z('45579',6.75,8.4,-7,1.1)],hipass=160,ld=0)
    sw=lambda a,b,f=3800:nrm(hump(lp(hp(cut('394103',a,b),220),f),.5,.8))
    sc=lambda a,b:nrm(shelf(hump(cut('398396',a,b),.6,.7),3800,-8))
    group('flip_up','cook',-23,[lambda:mix((sc(.34,.7),-4,0),(sw(.2,.36),0,.17)),lambda:mix((sc(.42,.72),-4,0),(sw(.4,.6),0,.14)),lambda:mix((nrm(shelf(hump(speed(cut('413720',.02,.34),1.1),.6),3800,-9)),-5,0),(sw(.86,1.05),0,.13))],hipass=170,wet=-25,ld=0)
    fl=lambda i,a,b,r:nrm(lp(speed(tk(i,a,b),r),2300))
    group('flip_land','cook',-19,[lambda:mix((fl('361717',0,.2,.62),0,0),(nrm(shelf(fade(cut('405754',.9,1.7),.01,.55),5200,-3)),-9,.02)),lambda:mix((fl('361733',0,.2,.6),0,0),(nrm(shelf(fade(cut('405755',1.35,2.2),.01,.5),5200,-3)),-9,.02)),
        lambda:mix((fl('409614',0,.12,.58),0,0),(nrm(shelf(fade(cut('45579',6.75,7.5),.01,.5),5200,-8)),-9,.02))],wet=-25)
    dl=lambda x,k:x*np.exp(-np.arange(len(x))/SR*k)            # damp the ring, as a hand on the lid does
    group('lid_open','cook',-23,[lambda:shelf(dl(cut('142329',.47,.95),2),4200,-7),lambda:shelf(tk('389685',.98,1.6),4000,-4)],hipass=130,wet=-25)
    group('lid_close','cook',-22,[lambda:shelf(tk('389685',.72,.98),4000,-4),lambda:mix((shelf(dl(cut('33923',0,.6),9),3500,-6),0,0),(lp(tk('257937',.38,.7),2500),4,.004))],hipass=110,wet=-25)
    group('knob','cook',-24,[lambda:lp(tk('249931',.67,.86),6500),lambda:lp(tk('249931',1.03,1.22),6500),lambda:lp(hp(tk('426225',.3,.52),140),6000)],hipass=140,wet=-24)
    group('oven_open','cook',-21,[lambda:mix((lp(tk('426389',.42,.72),4000),4,0),(lp(tk('382665',1.15,1.3),4500),-2,.05)),lambda:mix((lp(tk('400687',1.36,1.62),4500),-6,0),(lp(tk('386445',.25,.5),3500),6,.08))],hipass=80,wet=-23)
    group('oven_close','cook',-19,[lambda:shelf(tk('426389',.76,1.5),4500,-4),lambda:shelf(tk('426390',.23,.95),4500,-4),lambda:shelf(tk('372542',0,.55),4200,-6)],hipass=70,wet=-23)
    group('cupboard_open','cook',-22,[lambda:tk('386445',.25,.95),lambda:tk('386445',3.08,3.5),lambda:lp(tk('427296',.85,1.25),5000)],wet=-24,ld=.1)
    group('cupboard_close','cook',-20,[lambda:tk('386445',3.55,4.1),lambda:tk('79386',0,.5),lambda:tk('79386',1.2,1.75),lambda:tk('382665',2.5,3.1),lambda:tk('214194',0,.55)],wet=-24,ld=.12)
    group('drawer_open','cook',-22,[lambda:tk('347788',2.0,2.85),lambda:shelf(tk('347788',5.35,6.15),5000,-5),lambda:tk('364106',0,1.0)],wet=-25,ld=0)
    group('drawer_close','cook',-20,[lambda:lead(tk('347788',.95,1.85),.3),lambda:lead(tk('347788',3.8,4.85),.3),lambda:lead(tk('347788',6.6,7.45),.3)],wet=-25,ld=0)
    group('fridge_open','cook',-22,[lambda:shelf(tk('427089',1.08,1.75),5000,-4)],wet=-25,ld=.1)
    group('fridge_close','cook',-20,[lambda:shelf(tk('427089',4.36,4.85),5000,-4),lambda:tk('426363',.08,.7)],wet=-24)
    group('timer','cook',-28,[lambda a=a:shelf(lp(tk('142593',a,a+.1),8000),4500,-4) for a in (.03,.265,.495,.73,.965,1.2)],hipass=250,wet=-26)
    group('ding','cook',-23,[lambda:shelf(lp(fade(cut('366677',12.27,14.6),.0008,1.2),7500),3600,-8),lambda:shelf(lp(fade(cut('394625',.11,2.6),.0008,1.4),6500),3600,-8)],hipass=300,ld=0)
    group('steam','cook',-26,[lambda:shelf(hump(cut('334674',2.0,3.2),.2),4000,-6),lambda:shelf(hump(cut('424971',3,4.0),.25),4000,-6)],hipass=250,ld=0)

def water():
    Q=lambda i,a,b,f,r=1.0,o=.18:lambda:lp(fade(speed(cut(i,a,b),r),.02,o),f)
    group('pour_water','water',-21,[Q('188430',.24,1.55,9000),Q('188430',3.52,5.15,9000),Q('188430',11.58,12.1,9000,1,.1),Q('188430',13.82,14.45,9000,1,.12)],hipass=130,ld=0)
    group('pour_milk','water',-22,[Q('274777',.44,1.75,3600,.86),Q('423493',.1,1.5,3200,.84),Q('276948',9.45,11.2,3400,.88,.3)],hipass=130,ld=0)
    group('pour_batter','water',-22,[Q('162894',5.55,6.8,1700,.8,.25),Q('162894',7.05,8.5,1700,.78,.3),Q('274777',.44,1.3,1500,.6,.25)],hipass=110,ld=0)
    group('pour_syrup','water',-26,[Q('432350',5.2,6.6,1500,.72,.4),Q('423493',.9,2.2,1400,.66,.4)],hipass=130,ld=0)

def serve():
    soft=lambda k,r,f:lp(speed(tk('104002',*[(.27,.5),(.5,.72),(.73,1.0)][k]),r),f)
    group('place_soft','serve',-23,[lambda:mix((nrm(soft(0,.95,1300)),0,0),(nrm(lp(cut('13849',2.44,2.62),2600)),-14,0)),lambda:mix((nrm(soft(1,1.05,1400)),0,0),(nrm(lp(cut('13849',.04,.2),2600)),-14,0)),
        lambda:mix((nrm(soft(2,1.0,1300)),0,0),(nrm(lp(cut('14186',1.72,1.9),2600)),-13,0)),lambda:mix((nrm(soft(0,1.15,1500)),0,0),(nrm(lp(cut('13849',1.6,1.8),2600)),-14,0))],wet=-25)
    cr=lambda a,b,f=5200:lp(cut('406336',a,b),f)
    group('place_bread','serve',-23,[lambda:mix((nrm(soft(0,1.1,1700)),0,0),(nrm(fade(cr(.05,.24),.002,.08)),-10,.004)),lambda:mix((nrm(soft(2,1.12,1700)),0,0),(nrm(fade(cr(.72,.95),.002,.1)),-10,.004)),
        lambda:mix((nrm(soft(1,1.2,1800)),0,0),(nrm(fade(cr(1.22,1.4),.002,.08)),-10,.004))],wet=-25)
    group('place_leaf','serve',-26,[lambda:shelf(hump(cut('125521',2.0,2.35),.3),5000,-6),lambda:shelf(hump(cut('125521',5.9,6.25),.3),5000,-6),lambda:shelf(hump(cut('125521',7.2,7.5),.35),5000,-6)],hipass=200,wet=-26,ld=0)
    group('place_board','serve',-21,[lambda:lp(tk('103999',0,.24),4200),lambda:lp(tk('103999',.24,.46),4200),lambda:lp(tk('103999',.46,.69),4200),lambda:lp(tk('103999',.69,1.0),4200)],wet=-24)
    group('place_pan','serve',-22,[lambda:shelf(tk('257937',.38,.84),4500,-4),lambda:shelf(tk('257937',.84,1.4),4500,-4)],wet=-25)
    group('plate','serve',-20,[lambda:shelf(tk('418523',2.13,2.62),4200,-4),lambda:shelf(tk('377500',.49,.98),4200,-3),lambda:shelf(tk('272022',.16,.6),4200,-4),lambda:shelf(tk('51161',.16,.3),3800,-9)],hipass=100,wet=-23)
    CU=lambda i,a,b,g=-12:lambda:shelf(tk(i,a,b),3600,g)
    group('cutlery','serve',-23,[CU('418520',1.98,2.29,-3),CU('406437',.08,.5),CU('406443',.04,.45),CU('406441',.02,.5),CU('406436',.02,.45)],hipass=160,wet=-24)
    group('glass','serve',-22,[lambda:lp(hp(tk('32912',1.87,2.35),110),6000),lambda:lp(hp(tk('32912',4.78,5.05),110),6000),lambda:shelf(tk('377046',1.41,1.62),4000,-7)],hipass=100,wet=-24)
    group('napkin','serve',-26,[lambda:shelf(tk('334201',.06,.34),4800,-6),lambda:shelf(hump(cut('13844',3.62,4.3),.6),4800,-4),lambda:shelf(hump(cut('398897',.22,.62),.35),4800,-5)],hipass=200,wet=-27,ld=0)
    group('towel','serve',-25,[lambda:lp(hump(cut('14186',.9,1.55),.6),5000),lambda:lp(hump(cut('13849',.4,.86),.6),4200),lambda:lp(hump(cut('14186',1.95,2.4),.5),5000)],hipass=150,wet=-27,ld=0)
    group('bite_crunchy','serve',-20,[lambda:shelf(tk('235905',.22,.8),4600,-6),lambda:shelf(fade(cut('320675',.42,1.0),.004,.15),4600,-5),lambda:shelf(tk('364924',.08,.56),4200,-9),lambda:shelf(tk('215639',.12,.68),5000,-4)],hipass=130,wet=-27,ld=.12)
    group('bite_soft','serve',-23,[lambda:lp(fade(cut('320675',.5,.86),.01,.14),2100),lambda:lp(fade(speed(cut('235905',.26,.62),.85),.01,.14),1900),lambda:lp(fade(speed(cut('379345',2.12,2.38),.9),.01,.1),2400)],hipass=130,wet=-27,ld=.1)
    group('sip','serve',-25,[lambda:lp(tk('344145',.84,1.36),4500),lambda:lp(speed(tk('166950',.05,.6),.9),3000)],hipass=140,wet=-27,ld=.1)

def ui():
    group('tap','ui',-28,[lambda:lp(tk('406277',0,.16),3400),lambda:lp(tk('406278',0,.16),3400),lambda:lp(tk('406274',0,.16),3200),lambda:lp(tk('406275',0,.16),3000),lambda:lp(hp(tk('250139',.98,1.16),120),3600)],hipass=140,wet=-28,ld=.02)
    group('back','ui',-28,[lambda:lp(speed(tk('406278',0,.18),.8),2400),lambda:lp(speed(tk('406277',0,.18),.8),2400)],hipass=120,wet=-28,ld=.02)
    group('toggle_on','ui',-28,[lambda:lp(tk('249931',1.03,1.2),5200)],hipass=200,wet=-28,ld=.02)
    group('toggle_off','ui',-28,[lambda:lp(speed(tk('249931',.67,.84),.88),4600)],hipass=180,wet=-28,ld=.02)
    group('open','ui',-29,[lambda:lp(hump(cut('13849',.42,.72),.35),5200),lambda:lp(hump(cut('13849',1.66,1.95),.35),5200)],hipass=200,wet=-28,ld=0)
    group('close','ui',-29,[lambda:lp(hump(cut('13849',.04,.28),.25),3800),lambda:lp(hump(cut('13849',2.12,2.36),.25),3800)],hipass=180,wet=-28,ld=0)
    group('page','ui',-27,[lambda:shelf(hump(cut('82383',.19,.42),.35),4600,-8),lambda:shelf(hump(cut('334201',.1,.3),.35),4600,-7),lambda:shelf(hump(cut('13844',3.75,4.1),.5),4600,-4)],hipass=220,wet=-28,ld=0)
    pp=lambda a,b,w,r:lambda:mix((nrm(lp(speed(tk('156907',a,b),r),2600)),-5,0),(nrm(lp(speed(tk(w,0,.16),1.25),2600)),0,.002),(nrm(lp(hump(cut('13849',.06,.18),.2),3600)),-11,0))   # a finger pop on wood and cloth: no single tone
    group('pop','ui',-25,[pp(.1,.3,'406274',.92),pp(1.05,1.24,'406277',.86),pp(2.0,2.2,'406275',.98),pp(3.1,3.3,'406278',.9),pp(4.08,4.28,'406271',.84)],hipass=130,wet=-26,ld=.03)
    group('whoosh','ui',-26,[lambda:lp(hump(hp(cut('394103',.18,.36),180),.5,.8),4200),lambda:lp(hump(hp(cut('394103',.38,.62),180),.4,.8),4200),lambda:lp(hump(hp(cut('394103',.85,1.06),180),.4,.8),4200),lambda:lp(hump(hp(cut('395019',.42,.86),180),.45,.8),3800)],hipass=170,wet=-26,ld=0)
    group('tick','ui',-30,[lambda a=a:lp(tk('142593',a,a+.09),4200) for a in (.03,.265,.495,.73)],hipass=300,wet=-28,ld=.03)
    CO=lambda a,b,r=.94:lambda:shelf(speed(fade(cut('187143',a,b),.002,.12),r),4600,-7)
    group('coin','ui',-24,[CO(3.14,3.5),CO(4.02,4.42),CO(6.1,6.5),CO(8.98,9.36),CO(10.44,10.86),CO(13.12,13.5)],hipass=220,wet=-26)
    kn=lambda k,r:lp(speed(tk('104002',*[(.27,.5),(.5,.72),(.73,1.0)][k]),r),1500)
    group('buzz','ui',-24,[lambda:mix((nrm(kn(0,.95)),0,0),(nrm(kn(2,.86)),-2,.15)),lambda:mix((nrm(kn(1,.95)),0,0),(nrm(kn(0,.86)),-2,.15)),lambda:mix((nrm(kn(2,.93)),0,0),(nrm(kn(1,.85)),-2,.15))],hipass=100,wet=-25,ld=.4)
    group('bell','ui',-26,[lambda:shelf(lp(fade(speed(cut('192761',.09,.92),.84),.002,.3),5600),3000,-7)],hipass=300,wet=-24,ld=0)
    SP=lambda i,b,r=1.0,f=5200:lambda:lp(speed(tk(i,0,b),r),f)
    group('spoon','ui',-22,[SP('406270',.3),SP('406273',.3),SP('406276',.3),SP('406275',.3,.96),SP('406274',.3,1.06),lambda:shelf(tk('406285',.04,.15),4500,-5)],hipass=130,wet=-24,ld=.02)
    CL=lambda i,a,b,f=5200,r=1.0:lambda:lp(speed(tk(i,a,b),r),f)
    group('clap','ui',-21,[CL('361738',0,.25,5200,.95),CL('361717',0,.25,5200,.94),CL('361733',0,.25,5200,.95),CL('399666',.86,1.1,4200,.92),CL('399666',2.08,2.3,4200,.94),CL('409614',.48,.72,4000,.9)],hipass=160,wet=-22,ld=.03)
    group('clap_few','ui',-24,[lambda:lp(fade(cut('347034',.28,2.5),.01,1.1),6000),lambda:lp(fade(cut('138113',.9,3.3),.12,1.3),5600)],hipass=160,ld=0)
    M=lambda i,a,b:lambda:shelf(lp(hump(hp(denoise(cut(i,a,b),cut(i,a-.55,a-.05),14),110),.3,.5),5200),2500,-1)
    group('mm','ui',-20,[M('320675',4.52,5.12),M('320673',5.0,5.68),M('320674',3.88,4.42)],hipass=120,wet=-27,ld=0)
    pat=lambda k:nrm(lp(speed(tk(['361717','361733','361738'][k],0,.2),.7),1800))
    sp=lambda k:nrm(lp(tk(['406270','406273','406276'][k],0,.3),4600))
    group('done','ui',-23,[lambda:mix((sp(0),-3,0),(sp(1),0,.13)),lambda:mix((sp(1),-3,0),(sp(2),0,.12)),lambda:mix((sp(2),-3,0),(sp(0),0,.14))],hipass=120,wet=-22,ld=0)
    CT=lambda i,a,b:nrm(shelf(tk(i,a,b),3600,-13))
    group('star','ui',-23,[lambda:mix((pat(0),0,0),(CT('406437',.08,.5),-9,.004)),lambda:mix((pat(1),0,0),(CT('406443',.04,.45),-9,.004)),lambda:mix((pat(2),0,0),(CT('406441',.02,.5),-9,.004))],hipass=120,wet=-22,ld=.03)

def extra():                               # asked for by gameplay
    rub=lambda a,b,r=1.0:shelf(hp(hump(speed(cut('378310',a,b),r),.45,.7),200),4000,-6)
    dr=lambda a,b:nrm(shelf(tk('166969',a,b),5000,-5))
    group('wash','egg',-22,[lambda:mix((nrm(rub(1.2,1.62)),0,0),(dr(0,.5),-9,.05)),lambda:mix((nrm(rub(2.1,2.45)),0,0),(nrm(shelf(tk('166980',0,.46),5000,-5)),-9,.04)),
        lambda:mix((nrm(rub(2.95,3.35)),0,0),(nrm(shelf(tk('166984',.08,.62),5000,-5)),-9,.05)),lambda:mix((nrm(rub(1.2,1.62,1.12)),0,0),(nrm(shelf(tk('166961',.08,.4),5000,-5)),-9,.05))],hipass=150,wet=-24,ld=0)
    sq=lambda i,a,b,r,f:nrm(lp(speed(cut(i,a,b),r),f))
    group('mash','egg',-21,[lambda:mix((sq('148972',.13,.4,.62,2600),0,0),(nrm(lp(cut('104002',.27,.5),900)),-5,.03)),lambda:mix((sq('148972',.18,.5,.55,2300),0,0),(nrm(lp(cut('104002',.5,.72),900)),-5,.04)),
        lambda:mix((sq('402402',.02,.34,.6,2500),0,0),(nrm(lp(cut('104002',.73,1.0),900)),-5,.03))],hipass=110,wet=-25,ld=.1)
    group('drip','egg',-25,[lambda:lp(tk('166950',.05,.34),4200),lambda:lp(speed(tk('166950',.05,.34),.88),3800),lambda:lp(tk('166958',0,.3),4200),lambda:lp(speed(tk('166955',0,.3),.93),4000)],hipass=180,wet=-21,ld=.05)
    pa=lambda i,a,b,at=.4:nrm(shelf(hump(cut(i,a,b),at,.7),4600,-5))
    group('gift','ui',-24,[lambda:mix((pa('13844',3.62,4.45,.55),0,0),(nrm(lp(hump(cut('13849',.42,.84),.6),4200)),-3,.5),(nrm(lp(cut('406274',0,.2),2600)),-9,.86)),
        lambda:mix((pa('398897',.2,.95,.4),0,0),(nrm(lp(hump(cut('13849',1.62,2.1),.4),4200)),-3,.42),(nrm(lp(cut('406277',0,.2),2600)),-9,.84))],hipass=170,wet=-25,ld=0)
    hc=lambda i,a,b,r:nrm(lp(speed(tk(i,a,b),r),4200))
    group('pass','ui',-22,[lambda:mix((hc('361717',0,.25,.86),-2,0),(hc('361738',0,.25,.84),0,.21)),lambda:mix((hc('361733',0,.25,.86),-2,0),(hc('399666',.86,1.1,.84),0,.2)),lambda:mix((hc('361738',0,.25,.88),-2,0),(hc('409614',.48,.72,.84),0,.22))],hipass=140,wet=-20,ld=0)

def beds():                                # loops that follow a value
    def L(name,pack,loud,i,a,b,f=None,xf=.5,st=.8,**k):
        NOW[0]=name; x=cut(i,a,b); x=f(x) if f else x; NOW[0]=None; looped(name,pack,loud,loop(steady(x,700,st),xf),**k)
    def J(name,pack,loud,make,xf=.06,**k): NOW[0]=name; x=make(); NOW[0]=None; looped(name,pack,loud,loop(x,xf),**k)
    def seq(parts,step,vary=(0,-1.5,.5,-1,.8,-.5,0)):   # strokes one after the other, as a hand does them
        return mix(*[(nrm(p),vary[k%7],k*step) for k,p in enumerate(parts)])[:int(len(parts)*step*SR)+int(.06*SR)]
    warm=lambda f,g,h=70:lambda x:shelf(hp(x,h),f,g)
    # heat
    L('siz_lo','cook',-29,'239639',4.7,11.3,warm(4200,-5,120))
    L('siz_mid','cook',-24,'417913',14.4,21.0,warm(4200,-3,130))
    L('siz_hi','cook',-21,'188234',1.7,8.1,lambda x:shelf(bell(hp(x,150),700,4,.6),4600,-7))
    L('sim_lo','cook',-28,'137229',2.2,8.6,lambda x:shelf(hp(denoise(x,cut('137229',10.6,11.6) if False else x[int(4.3*SR):int(4.7*SR)],8),110),3000,-6),st=.35)
    L('sim_mid','cook',-24,'353111',7.6,14.0,warm(3600,-4,90),st=.5)
    L('sim_hi','cook',-21,'248296',20.0,26.6,lambda x:shelf(bell(hp(x,90),450,3,.7),3800,-5),st=.7)
    J('oven','cook',-29,lambda:mix((nrm(hp(cut('413566',2.4,6.9),70)),0,0),(nrm(lp(hp(cut('415925',1.2,5.7),180),1800)),-9,0)),xf=.6)
    L('mixer','cook',-23,'170745',7.4,11.4,lambda x:shelf(shelf(hp(x,150),2600,-7),500,3,False),xf=.4,st=1)
    L('blender','cook',-22,'234883',8.8,12.8,lambda x:shelf(shelf(hp(x,120),2400,-7),500,4,False),xf=.4,st=1)
    # water
    L('tap_lo','water',-26,'418017',13.2,17.6,warm(3800,-6,150),st=.6)
    L('tap_hi','water',-22,'119130',2.8,7.6,lambda x:shelf(bell(hp(x,140),800,2,.7),3400,-8),st=1)
    L('pr_water','water',-22,'414077',3.5,7.1,warm(4200,-3,140),xf=.45)
    L('pr_milk','water',-23,'276948',10.7,14.3,lambda x:lp(hp(speed(x,.88),130),3300),xf=.45)
    L('pr_batter','water',-23,'213737',2.1,5.7,lambda x:lp(hp(speed(x,.72),120),1700),xf=.5)
    L('pr_syrup','water',-28,'199488',7.8,11.5,lambda x:lp(hp(speed(x,.74),140),1500),xf=.5)
    # hands
    def swirl(T,step,r,f,g=1,spoon=(),sg=-15,sf_=1500):   # strokes of a spoon through liquid: pieces of water moving in a metal pot, one per stroke
        q=[nrm(steady(hump(lp(hp(speed(cut('165197',t,t+step*r*1.25),r),150),f),.42,.6),160,.45)) for t in T]
        m=mix(*[(y,(0,-1.5,.6,-.8,.4,-1.2)[k%6],k*step) for k,y in enumerate(q)],*[(nrm(lp(speed(cut(w,0,.22),sr),sf_)),sg+dg,t0) for t0,w,sr,dg in spoon]); return m[:int(len(T)*step*SR)+int(.12*SR)]
    J('st_batter','dough',-23,lambda:mix((swirl((11.0,11.45,3.55,1.15,24.6),.62,.66,1500,spoon=((.18,'406274',.72,0),(1.46,'406275',.7,-3),(2.62,'406274',.68,-1))),0,0),(nrm(lp(hp(speed(cut('378310',2.0,3.4),.6),200),1300)),-15,.2)),xf=.12)
    J('st_eggs','dough',-23,lambda:swirl((11.0,3.55,11.5,1.15,6.1,24.6),.46,.86,2600,spoon=((.12,'406277',.9,-2),(1.02,'406278',.86,-4),(1.94,'406277',.88,-1)),sg=-17,sf_=2200),xf=.1)
    J('st_dough','dough',-23,lambda:seq([lp(hump(speed(cut('13849',a,b),.62),.45,.8),1400) for a,b in ((.02,.36),(.42,.84),(1.62,2.05),(2.0,2.34))],.62),xf=.12)
    J('st_pot','dough',-24,lambda:swirl((11.0,3.55,11.45,1.15,6.1),.58,.94,3200,spoon=((.3,'406275',.8,0),(1.7,'406274',.76,-2)),sg=-14,sf_=1700),xf=.12)
    lf=lambda a,b:shelf(hump(cut('125521',a,b),.4,.7),4600,-6)
    J('st_salad','dough',-24,lambda:seq([lf(2.0,2.5),lf(5.85,6.35),lf(2.6,3.1),lf(7.15,7.62),lf(4.2,4.6)],.4),xf=.1)
    J('whisk_l','dough',-23,lambda:seq([shelf(hp(fade(cut('325366',a,b),.006,.03),170),6500,-4) for a,b in ((13.0,13.19),(13.19,13.38),(13.385,13.575),(13.58,13.77),(13.78,13.96),(14.16,14.35),(14.555,14.74))],.19),xf=.03)
    L('roll_l','dough',-23,'420402',1.1,4.1,lambda x:lp(hp(speed(x,.8),75),1500),xf=.6)
    J('knead_l','dough',-24,lambda:seq([mix((nrm(lp(hump(speed(cut('13849',a,b),.6),.5),1300)),0,0),(nrm(lp(speed(cut('104002',c,d),.8),800)),-7,.16)) for a,b,c,d in ((.02,.36,.27,.5),(1.62,2.05,.5,.72),(.42,.84,.73,1.0),(2.0,2.34,.27,.5))],.66),xf=.12)
    def gr(a,b,c,d,r): return speed(mix((nrm(fade(hp(shelf(cut('420061',a,b),4600,-9),300),.03,.06)),-5,0),(nrm(fade(hp(cut('104008',c,d),200),.02,.08)),0,.02)),r)
    J('grate_l','dough',-23,lambda:seq([gr(3.02,3.4,.2,.56,1.05),gr(4.02,4.4,.24,.6,1.1),gr(5.15,5.52,.18,.54,1.0),gr(6.2,6.6,.22,.58,1.08)],.39),xf=.05)
    pn=lambda a,b,r:hump(trim(shelf(hp(speed(denoise(cut('348081',a,b),cut('348081',.4,.75),20),r),420),4300,-10),thr=-22),.45,.6)
    J('peel_l','dough',-26,lambda:seq([pn(.82,1.05,.8),pn(1.53,1.8,.78),pn(2.61,2.82,.76),pn(.82,1.05,.74)],.42),xf=.05)
    J('spread_l','dough',-26,lambda:seq([lp(hump(cut('104008',.82,1.12),.4,.8),3600),shelf(hump(cut('398396',.32,.62),.6,.7),3600,-9),lp(hump(cut('104008',.24,.56),.45,.8),3200)],.42),xf=.05)
    L('shake_l','dough',-26,'416908',.4,3.4,lambda x:lp(shelf(hp(x,350),3600,-13),7000),xf=.2,st=.3)
    def amb():                             # an open window somewhere, very quiet
        b=lp(hp(cut('392635',0,16.5),900),5200); t=nrm(lp(hp(cut('413566',2.4,8.4),70),900)); r=np.tile(loop(t,.8),4)[:len(b)]
        return mix((nrm(steady(b,2500,.6)),-7,0),(r,-9,0))
    J('room_l','ui',-36,amb,xf=2.0)

def voice():                               # real voices, short and kind; none of them says who the cook is
    def V(i,a,b,r=1.0,at=.3,f=5200,red=14,nz=None):
        def g_():
            x=cut(i,a,b); 
            if nz: x=denoise(x,cut(i,*nz),red)
            return shelf(lp(hump(hp(speed(x,r),130),at,.35),f),2600,-1.5)
        return g_
    group('mm','ui',-22,[V('320675',4.52,5.12,1.17,nz=(3.9,4.4)),V('320673',5.0,5.68,1.15,nz=(4.4,4.9)),V('320674',3.88,4.42,1.10,nz=(3.3,3.8))],hipass=150,wet=-26,ld=0)
    group('mm_big','ui',-22,[V('320675',4.52,5.12,.97,nz=(3.9,4.4)),V('320673',5.0,5.68,.95,nz=(4.4,4.9)),V('320674',3.88,4.42,.9,nz=(3.3,3.8))],hipass=130,wet=-26,ld=0)
    group('giggle','ui',-24,[V('427718',.17,.64,1,nz=(.64,.88)),V('367493',1.12,1.6,.97),V('365632',1.72,2.5,1),V('184618',.32,1.0,.96),V('203230',.2,1.15,.95)],hipass=180,wet=-24,ld=0)
    group('ooh','ui',-24,[V('416659',.09,.52,.92),V('416659',.09,.52,.84)],hipass=170,wet=-23,ld=0)
ALL=(cuts,eggs,dough,cook,water,serve,ui,extra,beds,voice)
