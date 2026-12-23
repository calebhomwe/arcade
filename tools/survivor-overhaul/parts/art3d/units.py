# army sprites. usage: units.py out [names...]   same camera, light and helpers as props.py; forward is -Y; d0 faces the camera, d4 right, d8 away
import sys; src=open('/tmp/art3d/props.py').read(); exec(src[:src.index("P={}\nfor p in G:")]); base_set=base
AC=['#2f74f0','#9b4dff','#ffb81c']; ACD=['#1b4bb0','#6424b8','#d98206']; ME='#66768f'; DK='#2b3448'; LT='#e6ecf6'; SB=('#d9c391','#c3a973')
def ring(c,R,r,m,n=48,mn=10,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(location=c,rotation=rot,major_radius=R,minor_radius=r,major_segments=n,minor_segments=mn); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
def bags(part,v,R=1.02,n=11,layers=2):
    for L in range(layers+(1 if v==2 else 0)):
        for i in range(n):
            a=(i+.5*(L%2))/n*6.2832; y=math.sin(a)*R
            if part=='f' and y>-.05 or part=='b' and y<=-.05: continue
            b=blob((0,0,0),(.33,.19,.135),M(SB[(i+L)%2],.9),.02,6,3); b.location=(math.cos(a)*R,y,.13+L*.23); b.rotation_euler=(0,0,a+1.571)
def base(v,R=.82,h=.26): cone((0,0,0),R*1.06,R,h,M(DK,.5),32); ring((0,0,h),R*.93,.065,M(AC[v],.35)); cone((0,0,h),R*.86,R*.80,.10,M(ME,.45),32)
def cross(c,s,m,ax='y'):
    a=(s*.36,.05,s) ; b=(s,.05,s*.36)
    if ax=='z': a=(s*.36,s,.05); b=(s,s*.36,.05)
    box(c,a,m,.015); box(c,b,m,.015)
def nest(part,v):
    if part=='b': cone((0,0,0),1.02,1.02,.05,M('#8a6a44',.9),28)
    bags(part,v)
    if part=='b': tube([(.86,.62,0),(.86,.62,1.75)],[.045,.04],M('#7a5030',.8),8); box((.56,.62,1.52),(.58,.04,.36),M(AC[v],.6),.01)
def tower(part,v):
    w=M('#a9743f',.8); w2=M('#8a5a2e',.85); H=1.9
    if part=='b':
        for sx in(-1,1):
            for sy in(-1,1): tube([(sx*.82,sy*.74,0),(sx*.62,sy*.56,H)],[.11,.09],w2,9)
        for sx in(-1,1): tube([(sx*.8,-.7,.25),(sx*.66,.58,1.6)],[.05,.05],w,6)
        tube([(-.8,-.72,.25),(.66,-.6,1.55)],[.05,.05],w,6); tube([(.8,-.72,.25),(-.66,-.6,1.55)],[.05,.05],w,6)
        box((0,0,H),(1.62,1.46,.13),w,.03); [box((0,-.62+i*.31,H+.075),(1.60,.27,.05),M('#c08a50' if i%2 else '#b47d45',.8),.01) for i in range(5)]
        for x,y in((-.74,.66),(.74,.66)): box((x,y,H+.32),(.1,.1,.6),w2,.02)
        box((0,.66,H+.56),(1.6,.09,.11),w,.02); tube([(.74,.66,H+.5),(.74,.66,H+1.5)],[.04,.035],w2,8); box((.46,.66,H+1.28),(.54,.04,.34),M(AC[v],.6),.01)
        if v: [box((s_*.79,0,H+.16),(.06,1.3,.34),M(ME,.4),.02) for s_ in(-1,1)]
    else:
        for x in(-.74,.74): box((x,-.66,H+.30),(.1,.1,.56),w2,.02)
        box((0,-.66,H+.52),(1.6,.09,.11),w,.02); 
        if v: box((0,-.70,H+.24),(1.45,.06,.36),M(AC[v],.45),.03)
        if v==2: [blob((x,-.74,H+.24),.06,M('#fff3c4',.3),0,1,2) for x in(-.55,-.18,.18,.55)]
def mortar(v):
    for i in range(9):
        a=math.radians(20+i*17.5+0); a=math.radians(-10+i*25); b=blob((0,0,0),(.33,.19,.14),M(SB[i%2],.9),.02,6,3); b.location=(math.cos(a)*1.02,math.sin(a)*.95,.13); b.rotation_euler=(0,0,a+1.571)
    cone((0,0,0),.80,.76,.10,M(DK,.5),28)
    for k in range(v+1):
        x=(k-v/2)*.52; tube([(x,.22,.14),(x,-.34,1.18+.1*(v==2))],[.24,.21],M(ME,.4),18); ring((x,-.34,1.18+.1*(v==2)),.21,.055,M(AC[v],.35),24,8,(math.radians(28),0,0)); tube([(x-.16,.0,.1),(x-.1,-.22,.86)],[.035,.035],M(DK,.5),6); tube([(x+.16,.0,.1),(x+.1,-.22,.86)],[.035,.035],M(DK,.5),6); cone((x,-.345,1.185+.1*(v==2)),.165,.165,.02,M('#12161f',.6),18)
    for i in range(3): o=cone((.78+.02*i,.12-.30*i,.1),.11,.10,.26,M('#4b5a3a',.6),14); blob((.78+.02*i,.12-.30*i,.38),(.105,.105,.16),M('#e0523f',.45),0,1,3)
def tent(v):
    w=M('#f6f8fc',.75); a=M(AC[v],.6); r_=M('#e5383b',.5)
    bm=bmesh.new(); n=16; F=[bm.verts.new((math.cos(i/n*math.pi)*1.02,-.72,math.sin(i/n*math.pi)*1.22)) for i in range(n+1)]; B=[bm.verts.new((math.cos(i/n*math.pi)*1.02,.72,math.sin(i/n*math.pi)*1.22)) for i in range(n+1)]
    for i in range(n): bm.faces.new((F[i],B[i],B[i+1],F[i+1]))
    bm.faces.new(F); bm.faces.new(B[::-1]); add(bm,w)
    for y in(-.73,.0,.70): 
        for i in range(14): t0,t1=i/14*math.pi,(i+1)/14*math.pi; tube([(math.cos(t0)*1.03,y,math.sin(t0)*1.23),(math.cos(t1)*1.03,y,math.sin(t1)*1.23)],[.05,.05],a,6)
    bm=bmesh.new(); q=[bm.verts.new(c) for c in((-.40,-.745,0),(.40,-.745,0),(.10,-.745,.86),(-.10,-.745,.86))]; bm.faces.new(q); add(bm,M('#46506a',.8),False)
    cross((0,-.35,1.26),.46,r_,'z'); tube([(.95,-.62,0),(.95,-.62,1.7)],[.045,.04],M('#cfd6e4',.5),8); box((.66,-.62,1.48),(.54,.04,.40),w,.01); cross((.66,-.65,1.48),.26,r_)
    if v: box((-.92,-.62,.17),(.42,.36,.32),M('#f6f8fc',.6),.04); cross((-.92,-.81,.17),.2,r_)
    if v==2: ring((0,-.0,1.55),.34,.05,M('#ffd23f',.3))
def pig(v):
    p=M(['#ff9ec0','#c79bff','#ffce3d'][v],.35 if v<2 else .22); d=M(['#f2719f','#9b5fe8','#e39a12'][v],.4); cone((0,0,0),.88,.82,.16,M(DK,.5),32); ring((0,0,.16),.80,.05,M(AC[v],.35)); blob((0,.05,.86),(.70,.80,.62),p,0,1,5)
    for x in(-.34,.34):
        for y in(-.34,.42): cone((x,y,.14),.17,.19,.36,p,16)
    cone((0,0,0),.01,.01,.01,p,8); s_=cone((0,0,0),.26,.23,.20,d,22); s_.rotation_euler=(math.radians(90),0,0); s_.location=(0,-.80,.86); [blob((x,-.91,.86),(.05,.03,.08),M('#8f3560',.5),0,1,2) for x in(-.09,.09)]
    for x in(-1,1): e=cone((0,0,0),.17,.02,.30,d,4); e.location=(x*.36,-.32,1.42); e.rotation_euler=(-.35,x*.35,0); blob((x*.27,-.67,1.10),(.07,.05,.09),M('#231a2b',.25),0,1,3)
    box((0,.08,1.47),(.40,.09,.05),M('#4a2340',.6),.01); c=cone((0,0,0),.25,.25,.07,M('#ffd23f',.2),26); c.rotation_euler=(math.radians(90),0,0); c.location=(0,.08,1.72); ring((0,.08,1.72),.19,.022,M('#d98a06',.3),26,6,(math.radians(90),0,0))
def frost(v):
    base(v); tube([(0,0,.3),(0,0,.85)],[.36,.26],M(LT,.35),22); ring((0,0,.88),.33,.07,M(ME,.35)); m=M((.85,2.35+.3*v,'#3d9be8','#8fdcff','#ffffff'),.12)
    for x,y,h,r_,a in ((0,0,1.15+.22*v,.24,0),(.26,.03,.72+.15*v,.16,.42),(-.26,.0,.80+.15*v,.17,-.38),(.06,-.22,.55+.1*v,.13,.1)):
        for z0,h0,r0,r1 in((0,.70,.92,1.06),(.70,.30,1.06,0)):
            q=cone((0,0,0),r_*r0,r_*r1,h*h0,m,6,False); q.rotation_euler=(0,a,.4); q.location=Vector((x,y,.86))+Matrix.Rotation(a,3,'Y')@Vector((0,0,h*z0+h*h0/2))
    for i in range(3+v): a=i/(3+v)*6.2832; tube([(math.cos(a)*.62,math.sin(a)*.62,.34),(math.cos(a)*.56,math.sin(a)*.56,.78),(math.cos(a)*.42,math.sin(a)*.42,.92)],[.07,.06,.05],M(AC[v],.35),8)
def tesla(v):
    base(v); tube([(0,0,.3),(0,0,1.75+.25*v)],[.22,.14],M(DK,.5),18); cu=M('#e08a3c',.25)
    for i in range(6+v): ring((0,0,.46+i*.20),.40-.028*i,.062,cu,32,8)
    blob((0,0,1.98+.25*v),.33+.03*v,M(['#8fe9ff','#d9a8ff','#fff0a0'][v],.15,1.1),0,1,4); ring((0,0,1.98+.25*v),.44+.04*v,.055,M(AC[v],.25))
    for i in range(4): a=i*1.571+.785; tube([(math.cos(a)*.66,math.sin(a)*.66,.3),(math.cos(a)*.66,math.sin(a)*.66,.66)],[.09,.09],M(LT,.35),12); blob((math.cos(a)*.66,math.sin(a)*.66,.72),.11,M(AC[v],.3),0,1,3)
def radar(v):
    base(v,.9); tube([(0,0,.3),(0,0,1.05)],[.20,.15],M(ME,.4),16); m=M(LT,.35); bm=bmesh.new(); R_=[]
    for j in range(7): r_=.92*j/6; R_.append([bm.verts.new((math.cos(i/28*6.2832)*r_,math.sin(i/28*6.2832)*r_,.34*(r_/.92)**2)) for i in range(28)] if j else [bm.verts.new((0,0,0))])
    for i in range(28): bm.faces.new((R_[0][0],R_[1][i],R_[1][(i+1)%28]))
    for a,b in zip(R_[1:],R_[2:]):
        for i in range(28): bm.faces.new((a[i],b[i],b[(i+1)%28],a[(i+1)%28]))
    o=add(bm,m); o.modifiers.new('s','SOLIDIFY').thickness=.05; o.rotation_euler=(math.radians(48),0,math.radians(18)); o.location=(0,-.06,1.18); q=ring((0,0,0),.92,.05,M(AC[v],.3)); q.rotation_euler=o.rotation_euler; q.location=Vector((0,-.06,1.18))+o.rotation_euler.to_matrix()@Vector((0,0,.34)); n=o.rotation_euler.to_matrix()@Vector((0,0,1)); m2=M(['#c9dcf7','#e2d2fb','#ffe9b0'][v],.35); o.data.materials[0]=m2; p0=Vector((0,-.06,1.18)); tube([p0,p0+n*.62],[.04,.03],M(DK,.5),8); blob(tuple(p0+n*.66),.10,M('#ff5a4e',.3,.6),0,1,3)
    box((.62,.42,.62),(.42,.36,.56),M(ME,.45),.05); box((.62,.23,.72),(.30,.03,.22),M('#7df0b0',.3,.9),.01)
    for rr in(.34,.64):
        g=ring((0,0,0),rr,.022,M('#8ea0bf',.4),40,6); g.rotation_euler=o.rotation_euler; g.location=Vector((0,-.06,1.18))+n*(.34*(rr/.92)**2+.03)
    if v: tube([(-.62,.42,.3),(-.62,.42,1.9)],[.045,.03],M(DK,.5),8); blob((-.62,.42,1.95),.085,M('#ff5a4e',.3,.8),0,1,3)
def pad(v): cone((0,0,0),1.32,1.28,.10,M('#4a566d',.6),44); ring((0,0,.10),1.16,.05,M(AC[v],.35),44); w=M('#f4f7fd',.5); box((-.34,0,.115),(.17,1.0,.03),w,.01); box((.34,0,.115),(.17,1.0,.03),w,.01); box((0,0,.115),(.6,.17,.03),w,.01); [blob((math.cos(a)*1.16,math.sin(a)*1.16,.16),.07,M('#ffe27a',.3,1),0,1,2) for a in (.785,2.356,3.927,5.498)]
def flame(v):
    base(v); tube([(0,0,.3),(0,0,.66)],[.30,.26],M(DK,.5),20); blob((0,.06,.90),(.44,.52,.34),M(ME,.35),0,1,4); rd=M('#ef4a35',.35)
    for x in(-.40,.40): tube([(x,.46,.62),(x,.46,1.24)],[.21,.21],rd,18); blob((x,.46,1.24),(.21,.21,.16),rd,0,1,3); ring((x,.46,.94),.215,.03,M(AC[v],.3),22,6)
    for x in ((0,) if v<1 else (-.17,.17)): tube([(x,-.3,.92),(x,-1.12,.92)],[.11,.12],M(DK,.4),16); cone((0,0,0),.01,.01,.01,rd,6); ring((x,-1.12,.92),.13,.05,M('#ffb02e',.3,.8),20,8,(math.radians(90),0,0)); ring((x,-.62,.92),.14,.04,M(AC[v],.3),20,8,(math.radians(90),0,0))
    blob((0,-.18,1.18),(.17,.2,.10),M(AC[v],.3),0,1,3)
def rocket(v):
    base(v); tube([(0,0,.3),(0,0,.74)],[.28,.22],M(DK,.5),20); r=bpy.data.objects.new('tilt',None); s.collection.objects.link(r); b=set(bpy.data.objects); nx,nz=(2,2) if v==0 else (3,2) if v==1 else (3,3)
    W=.40*nx+.10; Hh=.40*nz+.10; box((0,0,0),(W,1.15,Hh),M(ME,.45),.07); box((0,.10,Hh/2+.03),(W*.7,.7,.06),M(AC[v],.35),.02); [box((x*(W/2+.03),.05,0),(.05,.8,Hh*.55),M(AC[v],.35),.02) for x in(-1,1)]
    for i in range(nx):
        for j in range(nz): x=(i-(nx-1)/2)*.40; z=(j-(nz-1)/2)*.40; tube([(x,-.56,z),(x,-.60,z)],[.165,.165],M('#161b27',.6),16); blob((x,-.64,z),(.12,.24,.12),M('#ff4d3d',.35),0,1,3)
    bpy.context.view_layer.update()
    for x in set(bpy.data.objects)-b: x.parent=r
    r.location=(0,-.02,1.08+.12*(v==2)); r.rotation_euler=(math.radians(-24),0,0)
def tank(v):
    g=M(['#5d8f3e','#4b6fc4','#e0a526'][v],.5); g2=M(['#46702d','#37539b','#b97f12'][v],.55); tr=M('#2a2f3c',.8)
    for sx in(-1,1):
        o=box((sx*.78,0,.34),(.42,2.1,.62),tr,.20); 
        for i in range(5): w=cone((0,0,0),.20,.20,.08,M(ME,.4),18); w.rotation_euler=(0,math.radians(90),0); w.location=(sx*1.0,-.72+i*.36,.30)
        box((sx*.78,0,.70),(.50,2.12,.09),g2,.03)
    box((0,.02,.62),(1.22,1.95,.46),g,.12); box((0,-.93,.60),(1.12,.22,.34),g2,.08); blob((0,.16,1.05),(.64,.72,.36),g,0,1,4); ring((0,.16,.90),.62,.05,M(AC[v],.3)); cone((.20,.30,1.30),.20,.17,.13,g2,18)
    for x in ((0,) if v<2 else (-.17,.17)): tube([(x,-.40,1.08),(x,-1.62,1.12)],[.125,.105],g2,16); tube([(x,-1.55,1.12),(x,-1.80,1.13)],[.16,.16],M(DK,.4),16)
    blob((-.28,-.93,.80),.09,M('#fff2b0',.2,1),0,1,3); blob((.28,-.93,.80),.09,M('#fff2b0',.2,1),0,1,3); tube([(-.42,.55,1.2),(-.46,.62,2.0)],[.022,.015],M(DK,.5),6); box((0,.98,.72),(.8,.22,.26),M('#8a6a44',.8),.05)
    if v: [box((x,-.98,.62),(.28,.06,.22),M(AC[v],.3),.02) for x in(-.32,.32)]
def heli(v):
    b=M(['#3f8f58','#6d49c9','#f0a81e'][v],.35); b2=M(['#2b6a3f','#4a2f96','#b97410'][v],.4); gl=M('#7fd8ff',.08); blob((0,-.12,0),(.56,.84,.56),b,0,1,5); blob((0,-.46,.10),(.45,.56,.40),gl,0,1,5); tube([(0,.55,.10),(0,1.75,.26)],[.24,.10],b,16); box((0,1.80,.52),(.09,.42,.62),b2,.04); box((0,1.52,.24),(.80,.24,.06),b2,.03)
    tube([(0,.0,.5),(0,.0,.86)],[.12,.09],M(DK,.4),12); blob((0,0,.86),(.15,.15,.08),M(DK,.4),0,1,3)
    for sx in(-1,1):
        tube([(sx*.46,-.72,-.62),(sx*.46,.60,-.62)],[.055,.055],M(DK,.4),8); tube([(sx*.34,-.36,-.40),(sx*.46,-.38,-.62)],[.04,.04],M(DK,.4),6); tube([(sx*.34,.28,-.40),(sx*.46,.30,-.62)],[.04,.04],M(DK,.4),6)
        box((sx*.66,-.02,-.10),(.44,.34,.08),b2,.03); tube([(sx*.80,.18,-.20),(sx*.80,-.62,-.20)],[.11,.09],M(ME,.35),14); tube([(sx*.80,-.56,-.20),(sx*.80,-.78,-.20)],[.05,.05],M(DK,.4),8)
        if v: tube([(sx*.62,.20,-.26),(sx*.62,-.40,-.26)],[.10,.10],M('#f4f7fd',.35),14); blob((sx*.62,-.42,-.26),(.10,.16,.10),M('#ff4d3d',.35),0,1,3)
    ring((0,.62,.12),.235,.035,M(AC[v] if v!=2 else '#ffffff',.3),24,8,(math.radians(82),0,0))
def sub(v):
    b=M(['#f2683c','#8b5cf6','#ffc22e'][v],.28); b2=M(['#c2431d','#5f35c0','#d98a06'][v],.3); blob((0,0,.10),(.52,1.30,.50),b,0,1,5,True,-.06); blob((0,.10,.60),(.27,.46,.40),b2,0,1,5); box((0,.10,.98),(.36,.62,.08),b2,.04); tube([(0,.0,1.0),(0,.0,1.46),(0,-.20,1.52)],[.055,.055,.06],M(DK,.4),10); blob((0,-.24,1.52),(.085,.05,.085),M('#8fe9ff',.1,.5),0,1,3)
    for sx in(-1,1):
        for y in(-.52,-.12,.36): q=ring((sx*.44,y,.28),.10,.03,M('#ffe9a8',.3),18,6,(0,math.radians(68*sx),0)); blob((sx*.43,y,.28),(.05,.09,.09),M('#8fe9ff',.1,.4),0,1,3)
        box((sx*.56,1.0,.10),(.46,.30,.07),b2,.03)
    box((0,1.16,.42),(.08,.36,.56),b2,.03); ring((0,-.62,.10),.445,.035,M('#ffffff',.3),30,6,(math.radians(90),0,0))
    if v: [tube([(sx*.30,-.92,.16),(sx*.30,-1.26,.16)],[.10,.10],M(DK,.4),14) for sx in(-1,1)]
def jet(v):
    b=M(['#dfe6f2','#b9a4f5','#ffd257'][v],.3); a=M(AC[v],.35); blob((0,.05,0),(.34,1.35,.30),b,0,1,5); cone((0,0,0),.01,.01,.01,b,6); blob((0,-1.22,-.02),(.17,.46,.16),a,0,1,4); blob((0,-.55,.22),(.20,.42,.18),M('#5cc8f5',.08),0,1,4)
    def wing(P,z,t,m): bm=bmesh.new(); q=[bm.verts.new((x,y,z)) for x,y in P]; bm.faces.new(q); o=add(bm,m,False); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=t; so.offset=0
    for sx in(-1,1):
        wing([(sx*.24,-.30),(sx*1.42,.62),(sx*1.42,.86),(sx*.24,.74)],-.02,.08,b); wing([(sx*1.16,.42),(sx*1.42,.62),(sx*1.42,.86),(sx*1.16,.83)],-.015,.095,a); wing([(sx*.18,.88),(sx*.72,1.26),(sx*.72,1.42),(sx*.18,1.34)],.02,.07,a)
        f=box((sx*.26,1.08,.36),(.06,.46,.56),a,.02); f.rotation_euler=(-.35,sx*.22,0); tube([(sx*.16,1.14,0),(sx*.16,1.42,0)],[.15,.13],M(DK,.4),14); blob((sx*.16,1.44,0),(.10,.12,.10),M('#ffb347',.3,2),0,1,3); tube([(sx*.74,.30,-.14),(sx*.74,.86,-.14)],[.08,.08],M('#ff6a52',.35),12); blob((sx*.74,.28,-.14),(.08,.14,.08),M('#ffffff',.35),0,1,3)
Q={}
for v in range(3):
    for p in 'bf': Q[f'nest_{p}{v}']=lambda p=p,v=v:nest(p,v); Q[f'tower_{p}{v}']=lambda p=p,v=v:tower(p,v)
    for n,f in dict(mortar=mortar,tent=tent,pig=pig,frost=frost,tesla=tesla,radar=radar,pad=pad).items(): Q[f'{n}{v}']=lambda f=f,v=v:f(v)
    for n,f in dict(flame=flame,rocket=rocket,tank=tank,heli=heli,sub=sub,jet=jet).items():
        for d in range(9): Q[f'{n}{v}_{d}']=(lambda f=f,v=v:f(v),d)
for n,f in Q.items():
    if ONLY and not any(n==o or n.startswith(o) and o[-1]!='$' for o in ONLY): continue
    if os.path.exists(f'{OUT}/{n}.png'): continue
    f,d=f if isinstance(f,tuple) else (f,0); f(); bpy.context.view_layer.update()
    if d:
        r=bpy.data.objects.new('turn',None); s.collection.objects.link(r)
        for x in list(bpy.data.objects):
            if x not in base_set and x.parent is None and x is not r: x.parent=r
        r.rotation_euler=(0,0,math.radians(d*22.5))
    s.render.filepath=f'{OUT}/{n}.png'; bpy.ops.render.render(write_still=True); print('ok',n,flush=True)
    for x in list(bpy.data.objects):
        if x not in base_set: bpy.data.objects.remove(x,do_unlink=True)
