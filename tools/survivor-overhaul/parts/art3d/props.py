# scenery sprites, same camera and light as the people. usage: props.py out [names...]
import sys; sys.path.insert(0,'/tmp/art3d'); from kit import *
import bmesh,random,json
from mathutils import noise
OUT=sys.argv[1]; ONLY=sys.argv[2:]; os.makedirs(OUT,exist_ok=True); PU=80
E="/home/claude/marcopaoletta/xogot---toon-shooter/assets/Toon Shooter Game Kit - Dec 2022/Environment/glTF/"; K='/home/claude/claires-big-life-adventure/'
kk=lambda n: sorted([p for p in glob.glob(K+f'**/{n}.glb',recursive=True) if '.godot' not in p],key=len)[0]
aa=lambda n: [p for p in glob.glob('/home/claude/georgeqle/assets-kaykit-3d-characters/**/*.g*',recursive=True) if os.path.basename(p).lower() in (n+'.glb',n+'.gltf')][0]
s=scene(512,14); co=cam(s,36,512/PU,1.4); base=set(bpy.data.objects); MT={}
lin=lambda c: tuple(((v/255)/12.92 if v/255<=.04045 else ((v/255+.055)/1.055)**2.4) for v in (int(c[i:i+2],16) for i in(1,3,5)))
def M(col,rough=.65,em=0):
    k=(col,rough,em)
    if k not in MT:
        m=bpy.data.materials.new(str(k)); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=rough; MT[k]=m
        if isinstance(col,tuple):   # (z0,z1,low,mid,high): colour climbs with height
            z0,z1,*cs=col; g=t.nodes.new('ShaderNodeNewGeometry'); x=t.nodes.new('ShaderNodeSeparateXYZ'); r=t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=z0; r.inputs[2].default_value=z1; c=t.nodes.new('ShaderNodeValToRGB'); e=c.color_ramp.elements
            while len(e)<len(cs): e.new(.5)
            for i,h in enumerate(cs): e[i].position=i/(len(cs)-1); e[i].color=(*lin(h),1)
            t.links.new(g.outputs['Position'],x.inputs[0]); t.links.new(x.outputs[2],r.inputs[0]); t.links.new(r.outputs[0],c.inputs[0]); t.links.new(c.outputs[0],b.inputs['Base Color'])
        else: b.inputs['Base Color'].default_value=(*lin(col),1)
        if em: b.inputs['Emission Color'].default_value=(*lin(col),1); b.inputs['Emission Strength'].default_value=em
    return MT[k]
def add(bm,m,smooth=True):
    me=bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('p',me); s.collection.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth=smooth
    return o
def blob(c,r,m,amp=.10,fr=3.4,sub=5,smooth=True,flat=None):
    r=r if isinstance(r,tuple) else (r,)*3; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
    for v in bm.verts:
        n=v.co.normalized(); w=Vector((n.x*r[0],n.y*r[1],n.z*r[2])); 
        if amp: w+=n*amp*(.7-1.5*noise.voronoi((w+Vector(c))*fr)[0][0])
        w+=Vector(c)
        if flat is not None and w.z<flat: w.z=flat
        v.co=w
    return add(bm,m,smooth)
def tube(pts,rs,m,n=9):
    bm=bmesh.new(); P=[Vector(p) for p in pts]; R=[]
    for i,p in enumerate(P):
        d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); q=d.to_track_quat('Z','Y'); R.append([bm.verts.new(p+q@Vector((math.cos(a/n*6.2832)*rs[i],math.sin(a/n*6.2832)*rs[i],0))) for a in range(n)])
    for a,b in zip(R,R[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    bm.faces.new(R[-1]); bm.faces.new(R[0][::-1]); return add(bm,m)
def box(c,sz,m,bev=.05,rot=0,tilt=0):
    bpy.ops.mesh.primitive_cube_add(location=c,rotation=(tilt,0,rot)); o=bpy.context.object; o.scale=[a/2 for a in sz]; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; o.data.materials.append(m); return o
def cone(c,r1,r2,h,m,n=24,smooth=True):
    bpy.ops.mesh.primitive_cone_add(location=(c[0],c[1],c[2]+h/2),radius1=r1,radius2=r2,depth=h,vertices=n); o=bpy.context.object; o.data.materials.append(m)
    if smooth: bpy.ops.object.shade_smooth()
    return o
def rock(c,r,m,seed=1,sq=.75):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1); random.seed(seed)
    for v in bm.verts:
        n=v.co.normalized(); k=1+.34*noise.noise(n*1.7+Vector((seed*3.1,0,0))); v.co=Vector((c[0]+n.x*r*k,c[1]+n.y*r*k,max(c[2]-.02,c[2]+n.z*r*k*sq+r*sq*.45)))
    return add(bm,m,False)
G={'g0':('#1c5c31','#358f3e','#86cc52'),'g1':('#14533a','#28804a','#5fc065'),'g2':('#38691f','#6ea330','#bfdd58'),'a0':('#a8431a','#e07b28','#ffc552'),'a1':('#b06a10','#e8a628','#ffe27a'),'a2':('#8f2a24','#d24a33','#ff9a5e'),'a3':('#6d3a5e','#c2577e','#ffb0b8')}
def leaf(p,z0,z1): return M((z0,z1)+G[p],.8)
def trunk(h,r=.2,lean=0):
    m=M((0,h,'#5a3a22','#7a5030','#8a5f3c'),.9); tube([(0,0,0),(lean*.2,0,h*.12),(lean*.5,0,h*.5),(lean,0,h)],[r*1.75,r*1.1,r*.85,r*.75],m,11)
    for i in range(5): a=i*1.257+.4; tube([(math.cos(a)*r*.7,math.sin(a)*r*.7,.16),(math.cos(a)*r*2.3,math.sin(a)*r*2.3,.02)],[r*.45,r*.16],m,7)
def tree(p,v):
    random.seed(v)
    if v==0: trunk(1.7); m=leaf(p,1.3,4.2); [blob(c,r,m,.17,2.9) for c,r in (((0,0,2.75),1.12),((-.80,-.10,2.35),.74),((.82,.05,2.42),.76),((.15,-.62,2.2),.68),((-.1,.5,2.5),.8),((.1,0,3.45),.74))]
    elif v==1: trunk(1.35,.18); m=leaf(p,.9,4.4); [blob(c,r,m,.15,3.1) for c,r in (((0,0,1.95),(1.0,.98,.8)),((0,0,2.85),(.82,.8,.8)),((0,0,3.6),(.56,.55,.68)))]
    else: trunk(1.9,.22,.12); m=leaf(p,1.6,4.0); [blob(c,r,m,.16,2.9) for c,r in (((-.62,0,2.75),(.98,.9,.72)),((.80,.1,2.95),(.92,.86,.68)),((.1,-.35,3.35),(.86,.8,.6)),((.12,-.62,2.4),(.7,.6,.5)))]
def bush(p):
    m=leaf(p,-.1,1.05); [blob(c,r,m,.11,4.2,5,True,0) for c,r in (((0,0,.42),.56),((-.48,.02,.3),.4),((.5,-.04,.32),.42),((.1,-.32,.24),.34))]
def pine(v):
    trunk(.8,.17); m=M((.4,3.9,'#1f5f4c','#2f8a63','#58b980'),.8); sn=M('#f4f9ff',.5)
    for i,(z,r,h) in enumerate(((.55,1.12,1.25),(1.25,.92,1.15),(1.95,.70,1.05),(2.65,.46,1.0))[v:]):
        z-=v*.6
        for q,(rr,zz,mm) in enumerate(((r,z,m),(r*.80,z+h*.22,sn))):
            bm=bmesh.new(); n=36; tip=bm.verts.new((0,0,zz+h*(1 if q==0 else .82))); L=[]
            for ring in (.5,1):
                L.append([bm.verts.new((math.cos(a/n*6.2832)*rr*ring*(1+.10*math.cos(a/n*6.2832*9)*ring),math.sin(a/n*6.2832)*rr*ring*(1+.10*math.cos(a/n*6.2832*9)*ring),zz+h*(1-ring)*(.9 if q==0 else .74)-(.12*(math.cos(a/n*6.2832*9)*.5+.5) if ring==1 else 0)+(0 if q==0 else .04))) for a in range(n)])
            for a in range(n): bm.faces.new((tip,L[0][a],L[0][(a+1)%n])); bm.faces.new((L[0][a],L[1][a],L[1][(a+1)%n],L[0][(a+1)%n]))
            bm.faces.new(L[1][::-1]); o=add(bm,mm)
def palm(v):
    m=M((0,3,'#8a6238','#b98a55','#d9b27c'),.85); b=.55*(1 if v else -1); P=[(b*(t/9)**1.7,0,.05+t*.31) for t in range(10)]; tube(P,[.20-.008*i+(.025 if i%2 else 0) for i in range(10)],m,10); tx,tz=P[-1][0],P[-1][2]; lm=M((tz-1.0,tz+.6,'#1f7a43','#3dab51','#9ade5f'),.7)
    for i in range(9):
        a=i/9*6.2832+.2*v; L=1.28+.12*math.sin(i*2.1); bm=bmesh.new(); rows=[]
        for t in range(9):
            f=t/8; r=L*f; z=tz+.12+.52*math.sin(f*2.2)-.95*f*f; w=.24*max(0,math.sin(min(1,f*.9+.1)*3.1416))**.7+.01; cx,cy=tx+math.cos(a)*r,math.sin(a)*r; nx,ny=-math.sin(a),math.cos(a); rows.append([bm.verts.new((cx+nx*w,cy+ny*w,z-.13*f-.05)),bm.verts.new((cx,cy,z+.03)),bm.verts.new((cx-nx*w,cy-ny*w,z-.13*f-.05))])
        for p,q in zip(rows,rows[1:]):
            for j in(0,1): bm.faces.new((p[j],q[j],q[j+1],p[j+1]))
        o=add(bm,lm); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.04
    for i in range(3): blob((tx+math.cos(i*2.1)*.17,math.sin(i*2.1)*.17,tz-.04),.13,M('#6b4527',.6),0,1,3)
def cactus(v):
    m=M((0,2.6,'#2c7d4f','#46a55f','#8ad46e'),.7)
    def arm(P,r):
        tube(P,[r]*len(P),m,14); blob(P[-1],r,m,0,1,3)
        for k in range(6): a=k*1.047; tube([(p[0]+math.cos(a)*r*.98,p[1]+math.sin(a)*r*.98,p[2]) for p in P if 1],[.026]*len(P),M('#d9f2a0',.6),5) if len(P)==2 else 0
    arm([(0,0,0),(0,0,1.9)],.34); arm([(.3,0,.85),(.72,0,.9),(.80,0,1.05),(.80,0,1.6)],.2)
    if v==0: arm([(-.3,0,.6),(-.66,0,.65),(-.74,0,.8),(-.74,0,1.2)],.18)
    for a in range(5): blob((math.cos(a*1.257)*.12,math.sin(a*1.257)*.12-.04,2.26),(.10,.10,.06),M('#ff7fb0',.5),0,1,3)
    blob((0,-.04,2.29),.06,M('#ffd23f',.5),0,1,2)
def dead(c0,c1):
    m=M((0,3,c0,c1,c1),.9); tube([(0,0,0),(.04,0,.5),(-.05,0,1.2),(.12,0,1.9)],[.30,.19,.16,.11],m,9)
    for P,r in (([(-.04,0,1.1),(-.5,.05,1.6),(-.72,0,2.2)],.10),([(.10,0,1.75),(.5,-.05,2.2),(.58,0,2.8)],.09),([(.1,0,1.85),(-.15,.1,2.4),(-.12,0,2.9)],.08),([(-.5,.05,1.6),(-.95,0,1.75)],.06),([(.42,-.04,2.1),(.92,-.1,2.3)],.055),([(0,0,.8),(.45,-.1,1.15),(.6,-.1,1.5)],.08)): tube(P,[r*(1-.55*i/(len(P)-1)) for i in range(len(P))],m,7)
    for i in range(5): a=i*1.257; tube([(math.cos(a)*.18,math.sin(a)*.18,.14),(math.cos(a)*.6,math.sin(a)*.6,.01)],[.11,.03],m,6)
RK={'k':('#6d7684','#98a2b0','#c9d2dc'),'s':('#a87443','#d39a5e','#f3cf94'),'i':('#6fa4cf','#a9d3ee','#f2fbff'),'l':('#2b2430','#4a3d49','#74606a')}
def rocks(p,v):
    m=M((0,.9)+RK[p],.85)
    if v==0: rock((0,0,0),.62,m,3); rock((.62,-.2,0),.3,m,5)
    elif v==1: rock((-.22,0,0),.52,m,8,1.15); rock((.42,-.1,0),.42,m,9); rock((.05,-.45,0),.22,m,11)
    else: rock((0,0,0),.42,m,14); 
    if p=='k' and v<2: blob((-.12,-.05,.60 if v==0 else .82),(.34,.30,.09),M('#63b04c',.9),.05,5)
def imp(path,sc=1,rot=0,hue=None,drop=()):
    o,_=load(path); r=bpy.data.objects.new('r',None); s.collection.objects.link(r)
    for x in o:
        if x.parent is None: x.parent=r
    for x in o:
        if any(d in x.name.lower() for d in drop): bpy.data.objects.remove(x,do_unlink=True)
    r.scale=(sc,)*3; r.rotation_euler=(0,0,math.radians(rot)); bpy.context.view_layer.update(); ms=[x for x in r.children_recursive if x.type=='MESH']; V=[m.matrix_world@Vector(c) for m in ms for c in m.bound_box]; lo=[min(v[i] for v in V) for i in range(3)]; hi=[max(v[i] for v in V) for i in range(3)]; r.location=(-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2])
    if hue is not None:
        for m in {sl.material for x in ms for sl in x.material_slots if sl.material}:
            t=m.node_tree; b=next((n for n in t.nodes if n.type=='BSDF_PRINCIPLED'),None); i=b.inputs['Base Color']; h=t.nodes.new('ShaderNodeHueSaturation'); h.inputs['Hue'].default_value=(.5+hue)%1
            if i.links: t.links.new(i.links[0].from_socket,h.inputs['Color'])
            else: h.inputs['Color'].default_value=i.default_value
            t.links.new(h.outputs[0],i)
def crystal(cols,seed):
    m=M((0,1.7)+cols,.18); random.seed(seed)
    for x,y,h,r,a in ((0,0,1.55,.28,0),(.36,.05,1.0,.2,.35),(-.36,-.02,1.15,.22,-.3),(.12,-.32,.7,.17,.2),(-.18,-.3,.5,.14,-.4)): o=cone((0,0,0),r,r*1.06,h*.72,m,6,False); q=cone((0,0,h*.72),r*1.06,.0,h*.28,m,6,False); [setattr(z,'rotation_euler',(0.0,a,.4)) or setattr(z,'location',Vector((x,y,0))+Matrix.Rotation(a,3,'Y')@Vector((0,0,z.location.z))) for z in(o,q)]
def pumpkin():
    m=M((0,.7,'#b34a10','#f07f1c','#ffb445'),.55)
    for i in range(9): a=i/9*6.2832; blob((math.cos(a)*.26,math.sin(a)*.26,.33),(.25,.25,.33),m,0,1,4)
    tube([(0,0,.6),(.03,0,.76),(.10,0,.86)],[.07,.05,.045],M('#5d7a2c',.8)); 
def mush():
    for x,y,k in ((0,0,1),(.42,-.12,.62),(-.32,-.2,.5)):
        tube([(x,y,0),(x,y,.42*k)],[.13*k,.10*k],M('#fff2dc',.7),12); blob((x,y,.44*k),(.38*k,.38*k,.30*k),M('#e2483d',.4),0,1,4,True,.40*k)
        for i in range(6): a=i*1.047+.3; blob((x+math.cos(a)*.24*k,y+math.sin(a)*.24*k,.62*k),(.062*k,.062*k,.045*k),M('#fff',.5) if 0 else M('#ffffff',.5),0,1,2)
def log():
    m=M((0,.6,'#5b3a22','#7e5532','#9a6f45'),.9); tube([(-.8,0,.28),(.8,0,.28)],[.28,.27],m,14); 
    for sx in(-1,1): tube([(sx*.8,0,.28),(sx*.815,0,.28)],[.225,.225],M('#e0b57c',.8),14); tube([(sx*.815,0,.28),(sx*.825,0,.28)],[.11,.11],M('#b98550',.8),12)
    blob((.1,0,.54),(.42,.17,.06),M('#63b04c',.9),.04,6); tube([(.3,-.05,.45),(.42,-.12,.72)],[.075,.06],m,8)
def umbrella(c):
    tube([(0,0,0),(.1,0,1.9)],[.045,.045],M('#f3ead8',.6),8)
    for i in range(10):
        bm=bmesh.new(); a0,a1=i/10*6.2832,(i+1)/10*6.2832; t=bm.verts.new((.1,0,2.18)); R=[[bm.verts.new((.1+math.cos(a)*r,math.sin(a)*r,z)) for a in (a0,(a0+a1)/2,a1)] for r,z in ((.5,2.07),(.95,1.80),(1.2,1.52))]; bm.faces.new((t,R[0][0],R[0][1])); bm.faces.new((t,R[0][1],R[0][2]))
        for p,q in zip(R,R[1:]):
            for j in(0,1): bm.faces.new((p[j],q[j],q[j+1],p[j+1]))
        o=add(bm,M(c if i%2 else '#fff7e8',.6)); o.modifiers.new('s','SOLIDIFY').thickness=.03
    blob((.1,0,2.2),.07,M(c,.5),0,1,2); box((.75,-.5,.05),(.62,1.15,.06),M('#4fc3dd',.8),.03,.3); box((.62,-.12,.12),(.5,.24,.10),M('#ffffff',.7),.04,.3)
def ruin(v):
    m=M((0,2.2,'#a98a63','#d3b78a','#f0ddb5'),.9)
    if v==0:
        box((0,0,.09),(1.3,.95,.18),m,.04); cone((-.32,0,.18),.25,.22,1.55,m,14); box((-.32,0,1.80),(.6,.6,.16),m,.03); cone((.36,.02,.18),.25,.235,.62,m,14); rock((.72,-.42,0),.2,m,4); rock((.2,-.55,0),.14,m,6)
    else:
        for i,(x,z,w) in enumerate(((-.55,0,.5),(0,0,.55),(.55,0,.45),(-.3,.32,.52),(.25,.32,.5),(-.42,.64,.48))): box((x,0,z+.16),(w,.42,.31),m,.05)
        rock((.7,-.4,0),.22,m,4)
def fountain():
    st=M((0,1.6,'#9aa5b5','#c9d2de','#f2f5fa'),.7); wt=M('#4fc0ee',.12); cone((0,0,0),1.75,1.62,.42,st,40); cone((0,0,.421),1.42,1.42,.03,wt,40); cone((0,0,.3),.30,.20,.85,st,20); cone((0,0,1.10),.32,.82,.22,st,30); cone((0,0,1.322),.70,.70,.03,wt,30); cone((0,0,1.3),.12,.10,.42,st,14); blob((0,0,1.86),.17,wt,0,1,3)
    for i in range(10): a=i*.6283; tube([(math.cos(a)*.76,math.sin(a)*.76,1.32),(math.cos(a)*1.02,math.sin(a)*1.02,1.12),(math.cos(a)*1.14,math.sin(a)*1.14,.46)],[.05,.045,.06],M('#b8ecff',.15),6)
def bench(rot):
    w=M('#b9793f',.7); d=M('#3b4456',.5); r=bpy.data.objects.new('r',None); s.collection.objects.link(r); b=set(bpy.data.objects)
    for y in (-.24,0,.24): box((0,y,.55),(1.9,.2,.09),w,.03)
    for z in (.86,1.1): box((0,.42,z),(1.9,.08,.19),w,.03)
    for sx in(-1,1): box((sx*.72,-.22,.26),(.11,.11,.52),d,.02); box((sx*.72,.36,.6),(.11,.11,1.2),d,.02); box((sx*.72,.05,.49),(.11,.62,.08),d,.02)
    for x in set(bpy.data.objects)-b: x.parent=r
    r.rotation_euler=(0,0,math.radians(rot))
def planter(cols):
    m=M('#c9794a',.8); box((0,0,.24),(1.5,.7,.46),m,.06); box((0,0,.46),(1.62,.82,.09),M('#df9562',.8),.03); g=M('#4a9c46',.9); random.seed(3)
    for i in range(11): x=-.62+i*.125; y=(-1)**i*.13; blob((x,y,.60),(.16,.16,.14),g,.03,6,3); blob((x,y-.03,.76+.03*(i%3)),.105,M(cols[i%len(cols)],.5),.03,9,3)
def lamp():
    d=M('#39445c',.45); cone((0,0,0),.24,.17,.22,d,20); tube([(0,0,.2),(0,0,2.75)],[.075,.06],d,10); box((0,0,2.80),(.40,.40,.07),d,.02); box((0,0,3.04),(.30,.30,.42),M('#ffe9a3',.3,1.6),.04); cone((0,0,3.25),.30,.05,.24,d,4,False)
def snowbush(): m=M((-.1,.9,'#2a6a58','#58a987','#f4faff'),.7); [blob(c,r,m,.09,4.4,5,True,0) for c,r in (((0,0,.4),.54),((-.45,0,.28),.38),((.46,-.04,.3),.4))]
def castle():
    m=M((0,1.3,'#d5a45e','#efcb87','#fff0c4'),.95); box((0,0,.2),(1.2,.9,.4),m,.08)
    for x,y in((-.48,-.3),(.48,-.3),(-.48,.32),(.48,.32),(0,.05)): h=.62 if x else .95; cone((x,y,0),.23,.19,h,m,16); [box((x+math.cos(a)*.15,y+math.sin(a)*.15,h+.04),(.09,.09,.10),m,.02,a) for a in (0,1.571,3.14,4.71)]
    tube([(0,.05,.95),(0,.05,1.5)],[.02,.02],M('#7a5030',.8),5); box((.14,.05,1.4),(.27,.02,.17),M('#ff5470',.6),.005)
def jet():
    w=M('#f3f6fc',.35); r=M('#ff4d5e',.35); d=M('#39445c',.4); g=M('#ffc21a',.35)
    for sx in(-1,1):
        x=sx*.34; tube([(x,0,.45),(x,0,1.25)],[.27,.27],w,20); blob((x,0,1.25),(.27,.27,.34),r,0,1,4); cone((x,0,.26),.25,.18,.22,d,20); tube([(x,0,.72),(x,0,.86)],[.285,.285],g,20)
        o=box((x+sx*.33,0,.62),(.20,.07,.42),r,.03); o.rotation_euler=(0,sx*.35,0)
    box((0,.02,.86),(.34,.30,.50),d,.05); box((0,-.17,.90),(.18,.06,.18),g,.03)
P={}
for p in G:
    for v in range(3): P[f'tree{v}_{p}']=(lambda p=p,v=v:tree(p,v))
    P[f'bush_{p}']=lambda p=p:bush(p)
for v in(0,1): P[f'pine{v}']=lambda v=v:pine(v); P[f'palm{v}']=lambda v=v:palm(v); P[f'cactus{v}']=lambda v=v:cactus(v); P[f'ruin{v}']=lambda v=v:ruin(v)
P['dead0']=lambda:dead('#6b4a30','#a27a52'); P['dead1']=lambda:dead('#1f1a22','#4b3f48')
for p in RK:
    for v in range(3): P[f'rock{v}_{p}']=lambda p=p,v=v:rocks(p,v)
P.update(drum=lambda:imp(E+'ExplodingBarrel.gltf',1.25,-20),jet=jet,crate=lambda:imp(E+'Crate.gltf',1.25,-20),boxes=lambda:imp(E+'CardboardBoxes_3.gltf',.8,-20),box=lambda:imp(E+'CardboardBoxes_1.gltf',1.2,-25),barrel=lambda:imp(E+'ExplodingBarrel.gltf',1.05,-20,.55),tires=lambda:imp(E+'Debris_Tires.gltf',.75,-15),gas=lambda:imp(E+'GasTank.gltf',.9,-15,.02),dumpster=lambda:imp(E+'TrashContainer.gltf',.8,-14),cone=lambda:imp(E+'TrafficCone.gltf',1,-15),sofa=lambda:imp(E+'Sofa_Small.gltf',.75,-25),sandbags=lambda:imp(E+'SackTrench.gltf',.7,0),hydrant=lambda:imp(aa('firehydrant'),.85,-20),stopsign=lambda:imp(aa('stopsign'),.95,-15),
  ice=lambda:crystal(('#4f9fe0','#9fdcff','#ffffff'),1),obsidian=lambda:crystal(('#1a1226','#4a2f6e','#c08bff'),2),pumpkin=pumpkin,mushroom=mush,log=log,umb0=lambda:umbrella('#ff6b5e'),umb1=lambda:umbrella('#2fb3d6'),umb2=lambda:umbrella('#ffb52e'),fountain=fountain,bench0=lambda:bench(0),bench1=lambda:bench(-62),planter0=lambda:planter(('#ff6f91','#ffd23f','#ffffff')),planter1=lambda:planter(('#b48bff','#ff9ec7','#fff1a8')),lamp=lamp,snowbush=snowbush,castle=castle)
for c,h in (('b',0),('r',.40),('y',.55)):
    for i in range(8): P[f'car_{c}{i}']=lambda c=c,h=h,i=i:imp(aa('car'),.62,i*45,h or None)
for n,f in P.items():
    if ONLY and not any(n.startswith(o) for o in ONLY): continue
    if os.path.exists(f'{OUT}/{n}.png'): continue
    f(); s.render.filepath=f'{OUT}/{n}.png'; bpy.ops.render.render(write_still=True); print('ok',n,flush=True)
    for x in list(bpy.data.objects):
        if x not in base: bpy.data.objects.remove(x,do_unlink=True)
