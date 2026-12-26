# little things that grow and lie on the ground. usage: deco.py out
import sys; src=open('/tmp/art3d/creatures.py').read(); exec(src[:src.index("# ---------- everyday creatures")])
co2=cam(s,36,1.6,.24); s.camera=co2; keep=set(bpy.data.objects); R=random.Random
def tuft(sd,cs,n=11,h=.62,w=.055,sp=.30,bend=.22):
    r=R(sd)
    for i in range(n):
        a=r.uniform(0,TAU); q=r.uniform(.0,sp); x,y=cos(a)*q,sin(a)*q*.8; H=h*r.uniform(.6,1.05)*(1-.35*q/sp); lx,ly=cos(a)*bend*r.uniform(.5,1.3),sin(a)*bend*.8; tube([(x,y,0),(x+lx*.25,y+ly*.25,H*.45),(x+lx*.65,y+ly*.65,H*.82),(x+lx,y+ly,H)],[w,w*.95,w*.6,.006],M((0,h)+cs,.8),6)
def flower(x,y,h,pc,cc='#ffd23f',k=1,cs=('#2e7d3a','#58b84e')):
    tube([(x,y,0),(x+.03,y,h*.6),(x+.02,y-.02,h)],[.02,.018,.016],mm(cs[1]),6); [el((x+.02+cos(a)*.085*k,y-.05+sin(a)*.02*k,h+.02+sin(a)*.085*k),(.062*k,.035*k,.062*k),pc,None,2) for a in[i*TAU/5+.3 for i in range(5)]]; el((x+.02,y-.09*k,h+.02),.045*k,cc,None,2)
def peb(sd,cs,n=4): 
    r=R(sd); [rock((r.uniform(-.34,.34),r.uniform(-.2,.2),0),r.uniform(.07,.17),M((0,.24)+cs,.8),sd*10+i) for i in range(n)]
def leaves(sd,cs,n=16):
    r=R(sd)
    for i in range(n): a=r.uniform(0,TAU); q=.42*math.sqrt(r.random()); el((cos(a)*q,sin(a)*q*.75,.03+.10*(1-q/.42)+r.uniform(0,.03)),(.10,.065,.014),r.choice(cs),(r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(0,TAU)),2)
g1=('#1f6b33','#43a047','#9be15d'); g2=('#2f6b1f','#6fae33','#d2ec6a'); ga=('#7a4a12','#c98a26','#ffd76a'); gd=('#8a6a2c','#c9a352','#f3dc92'); gs=('#6d8fb5','#b9d6ee','#ffffff'); gb=('#2a1a1c','#5b3a34','#ff8a3d'); gn=('#123a5c','#1fb6c9','#a8fff0')
def shell(x,y,k,m): 
    for i in range(7): a=-1.0+i*.333; tube([(x,y,.03),(x+sin(a)*.17*k,y+.02,.05+.05*k),(x+sin(a)*.24*k,y+cos(a)*.20*k,.03)],[.015,.045*k,.03*k],mm(m if i%2 else W_),7)
D={'gr0':lambda:tuft(1,g1),'gr1':lambda:tuft(2,g2,9,.50),'gr2':lambda:tuft(3,g1,16,.46,.05,.42),'fw0':lambda:(tuft(4,g1,7,.36),[flower(x,y,h,'#ffffff') for x,y,h in((-.26,.05,.42),(.05,-.12,.50),(.28,.08,.38))]),'fw1':lambda:(tuft(5,g2,7,.36),[flower(x,y,h,'#ffd84a','#ff8a1f') for x,y,h in((-.22,-.08,.46),(.12,.06,.54),(.30,-.10,.36))]),'fw2':lambda:(tuft(6,g1,7,.36),[flower(x,y,h,'#ff8ac2','#fff0a8') for x,y,h in((-.28,.0,.38),(-.02,-.10,.52),(.24,.05,.44))]),'fw3':lambda:(tuft(7,g1,6,.34),[flower(x,y,h,'#8fa8ff','#ffffff') for x,y,h in((-.20,.0,.44),(.14,-.10,.40))]),
 'pk0':lambda:peb(1,('#59606e','#8b93a3','#c3cad6')),'pk1':lambda:peb(2,('#59606e','#8b93a3','#c3cad6'),3),
 'ag0':lambda:tuft(8,ga),'ag1':lambda:tuft(9,ga,14,.44,.05,.40),'lf0':lambda:leaves(1,['#e8702a','#ffb03a','#c9402a','#ffd25e']),'lf1':lambda:leaves(2,['#d9552a','#ff9a3a','#b8372f'],11),'ms0':lambda:(tuft(10,ga,5,.30),[f for x,y,k in((-.12,-.05,1),(.18,.03,.7)) for f in(tube([(x,y,0),(x,y,.24*k)],[.06*k,.05*k],mm('#fff1d8'),10),el((x,y,.26*k),(.17*k,.17*k,.11*k),'#e04a3a',None,3),el((x-.05*k,y-.13*k,.31*k),.03*k,W_,None,2),el((x+.07*k,y-.12*k,.30*k),.026*k,W_,None,2))]),
 'dg0':lambda:tuft(11,gd,10,.56),'dg1':lambda:tuft(12,gd,14,.40,.045,.40),'ps0':lambda:peb(3,('#9c7a4a','#c9a468','#f0d8a0')),'ps1':lambda:peb(4,('#9c7a4a','#c9a468','#f0d8a0'),3),
 'sh0':lambda:(shell(-.1,0,1.2,'#ff9d8a'),shell(.28,.08,.7,'#ffd29a')),'sh1':lambda:[f for i in range(5) for a in[i*TAU/5+.3] for f in(tube([(0,0,.05),(cos(a)*.18,sin(a)*.15,.05),(cos(a)*.33,sin(a)*.27,.02)],[.11,.085,.03],mm('#ff8a4a'),9),)],
 'sn0':lambda:[el((x,y,0),(r,r*.8,r*.5),M((0,.2,'#b9d2ec','#e8f3ff','#ffffff'),.6),None,3) for x,y,r in((0,0,.32),(-.30,.05,.20),(.28,-.04,.22))],'sn1':lambda:tuft(13,gs,10,.44),'ic0':lambda:[o for x,y,h,t in((-.10,0,.42,-.15),(.10,-.05,.30,.25),(-.26,-.03,.22,-.4)) for o in[cone((x,y,0),.09,.012,h,mm('#a8e0ff',.15),6,False)]],
 'bg0':lambda:tuft(14,gb,9,.44),'hk0':lambda:(peb(5,('#2a2026','#4a3a40','#6b565a'),4),[el((x,y,.02),(.06,.045,.02),M('#ff8a2a',.4,1.2),None,2) for x,y in((-.05,-.18),(.20,-.05),(-.28,.02))]),'hk1':lambda:peb(6,('#2a2026','#4a3a40','#6b565a'),3),
 'nb0':lambda:tuft(15,gn,9,.46),'nb1':lambda:(tuft(16,gn,6,.34),[flower(x,y,h,'#ff5fd0','#ffffff',1,('#1a6f8a','#1fb6c9')) for x,y,h in((-.15,0,.44),(.18,-.06,.38))])}
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); s.cycles.samples=12; s.render.resolution_x=s.render.resolution_y=128
    for n,f in D.items():
        if ONLY and n not in ONLY: continue
        f(); s.render.filepath=f'{OUT}/{n}.png'; bpy.ops.render.render(write_still=True)
        for x in list(bpy.data.objects):
            if x not in keep: bpy.data.objects.remove(x,do_unlink=True)
