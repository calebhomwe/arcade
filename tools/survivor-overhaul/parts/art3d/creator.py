# renders recolourable layers. usage: creator.py out heads|bodies|face [names...]
import sys; sys.path.insert(0,'/tmp/art3d'); from kit import *
import numpy as np, json, random
G="/home/claude/marcopaoletta/xogot---toon-shooter/assets/Toon Shooter Game Kit - Dec 2022/Guns/glTF/"
OUT=sys.argv[1]; MODE=sys.argv[2]; ONLY=sys.argv[3:]; FS=192; PU=60.0; CZ=1.15
s=scene(FS,12); co=cam(s,36,FS/PU,CZ); CAMG=(co.location.copy(),co.rotation_euler.copy())
C=lambda *a:set(a); STD={'skin':C((0,6),(0,7)),'hair':C((1,6),(1,7)),'eye':C((2,6),(2,7))}
# name: (models, meshes to use, cloth cells, overrides)
H={'quiff':('Driver',['Head'],()),'slick':('Paladin',['Head'],(),{'hair':C((2,1),(2,0),(1,6),(1,7))}),'curtains':('Ranger',['Head'],()),'long':('Rogue',['Head'],()),'topknot':('Ninja',['Head'],()),'veteran':('Survivalist',['Head'],()),'crop':('Werewolf_Man',['Head'],()),'sidepart':('SpaceRanger',['Head'],()),'wild':('Caveman',['Head'],()),'bigbun':('Hoarder',['Head'],()),'pigtails':('MagicalGirl',['Head'],C((6,4),(6,5))),'elder':('Lorekeeper',['Head'],()),'beard':('Engineer',['Head'],()),'fullbeard':('Hiker',['Head'],()),'ponytail':('Farmer_B',['Head'],()),'straight':('Mage',['Head'],()),'wavy':('Witch',['Head'],()),'lowpony':('Helper_A',['Head'],()),'tash':('ToySoldier',['Head'],()),'short':('Knight',['Head'],()),
 'cap':('Hiker',['Head','Hat'],C((3,5),(3,4))),'girlcap':('Protagonist_A',['Head'],C((0,4),(0,5))),'boycap':('Protagonist_B',['Head'],C((5,5),(5,4))),'straw':('Farmer_A',['Head','Hat'],()),'goggles':('Engineer',['Head','Goggles'],()),'ninja':('Ninja',['Head','Headband','Mask'],()),'knight':('Knight',['Head','Helmet'],()),'gold':('Paladin_with_Helmet',['*head'],(),{'hair':C((2,1),(2,0),(1,6),(1,7))}),'astro':('SpaceRanger_FlightMode',['Head','Helmet'],C((7,3),(7,2))),'drummer':('ToySoldier',['Head','Hat'],C((4,3),(4,2))),'elf':('Helper_B',['Head','Hat'],C((0,5),(0,4)),{'hair':C((1,2),(1,3))}),'bearhood':('Barbarian',['Head','BearHat'],C((7,6),(7,7))),'cleric':('Cleric',['Head'],C((1,4),(1,5))),'hood':('Rogue_Hooded',['Head','Mask'],C((1,4),(1,5),(0,4),(0,5))),'hero':('Superhero',['Head'],C((0,4),(0,5))),'dino':('Monster',['Head'],C((0,0),(0,1)),{'skin':C(),'hair':C()}),'bear':('Animatronic_Normal',['Head'],C((6,6),(6,7)),{'skin':C(),'hair':C()}),'jay':('AvianSwordsman',['Head'],C((0,6),(0,7)),{'skin':C(),'hair':C()}),
 'afro':('Hiker',['Head'],(),{},'afro'),'locs':('Hiker',['Head'],(),{},'locs'),'braids':('Hiker',['Head'],(),{},'braids'),'flattop':('Hiker',['Head'],(),{},'flattop'),'curls':('Hiker',['Head'],(),{},'curls'),'puffs':('Hiker',['Head'],(),{},'puffs'),'bald':('Lorekeeper',['Head'],(),{},'bald'),'crest':('Hiker',['Head'],(),{},'crest'),'buns':('Hiker',['Head'],(),{},'buns'),'buzz':('Hiker',['Head'],(),{},'buzz'),'highpuff':('Hiker',['Head'],(),{},'highpuff'),'locsup':('Hiker',['Head'],(),{},'locsup'),'twists':('Hiker',['Head'],(),{},'twists'),'halfbraid':('Hiker',['Head'],(),{},'halfbraid')}
SHAVE={'slick','curtains','veteran','crop','wild','beard','fullbeard','shoulder','cap','straw','goggles','tash','drummer','elder','bearhood','short','sidepart'}
B={'street':('Driver','AK',C((1,5),(1,4))),'tactical':('Survivalist','AK',C((4,2),(4,3))),'ranger':('Ranger','AK',C((0,5),(0,4))),'cloak':('Rogue','SMG',C((0,4),(0,5),(1,4),(1,5))),'ninja':('Ninja','SMG',C((0,4),(0,5))),'flannel':('Werewolf_Man','Shotgun',C((5,7),(5,6))),'flight':('SpaceRanger','SMG',C((7,3),(7,2))),'jetpack':('SpaceRanger_FlightMode','SMG',C((7,3),(7,2))),'hiker':('Hiker','SMG',C((2,4),(2,5))),'engineer':('Engineer','Shotgun',C((1,3),(7,4))),'cleric':('Cleric','Pistol',C((1,4),(1,5))),'paladin':('Paladin','AK',C((4,0),(4,1))),'knight':('Knight','AK',C((0,4),(0,5))),'farmer':('Farmer_A','Shotgun',C((1,5),(1,4))),'hero':('Superhero','Pistol',C((0,4),(0,5))),'drummer':('ToySoldier','AK',C((4,3),(4,2))),'varsity':('Protagonist_A','SMG',C((1,5),(1,4))),'hoodie':('Protagonist_B','SMG',C((5,4),(5,5))),'dino':('MonsterCostume','AK',C((0,0),(0,1)),{'skin':C()}),'bear':('Animatronic_Normal','SMG',C((4,3),(4,0),(4,1)),{'skin':C()}),'jay':('AvianSwordsman','AK',C((5,7),(5,6)),{'skin':C()}),'elf':('Helper_A','SMG',C((0,5),(0,4))),'fur':('Barbarian','Shotgun',C((7,6),(7,7))),'dress':('MagicalGirl','Pistol',C((4,4),(4,5),(5,4),(5,5)))}
F={'shades':('Driver',['Sunglasses']),'round':('Lorekeeper',['Glasses']),'frames':('Protagonist_A',['Glasses']),'bandana':('Hoarder',['FaceMask']),'mask':('Ninja',['Mask']),'goggles':('Engineer',['Goggles']),'phones':('Driver',[],'phones'),'patch':('Driver',[],'patch'),'b_full':('Hiker',['Head'],'beard'),'b_long':('Engineer',['Head'],'beard'),'b_wise':('Lorekeeper',['Head'],'beard'),'b_goatee':('Ranger',['Head'],'beard'),'b_neat':('Paladin',['Head'],'beard'),'b_tash':('ToySoldier',['Head'],'beard')}
def find(n): return [p for p in glob.glob(A+f'**/{n}.glb',recursive=True) if 'haracter' in p.split('kaykit/')[1]][0]
N={}
for f in ['General','MovementBasic','CombatRanged']:
    b=set(bpy.data.objects); _,ac=load(A+f'character-animations-1.1/Animations/gltf/Rig_Medium/Rig_Medium_{f}.glb')
    for a in ac: N[a.name]=a; a.use_fake_user=True
    for o in list(bpy.data.objects):
        if o not in b: bpy.data.objects.remove(o,do_unlink=True)
def basis(arm,act,fr):
    arm.animation_data_create(); arm.animation_data.action=act; arm.animation_data.action_slot=act.slots[0]; i=int(fr); s.frame_set(i,subframe=fr-i); return {p.name:p.matrix_basis.copy() for p in arm.pose.bones}
UP={'spine','chest','head','upperarm.l','lowerarm.l','wrist.l','hand.l','handslot.l','upperarm.r','lowerarm.r','wrist.r','hand.r','handslot.r'}
MC={'base':(0,0,0),'skin':(1,0,0),'hair':(0,1,0),'cloth':(0,0,1),'eye':(1,1,1)}; EM={}; REG=[]   # REG: (material slot owner, idx, shade mat, mask mat)
def emis(g):
    if g not in EM:
        m=bpy.data.materials.new('E'+g); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*MC[g],1); o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],o.inputs[0]); EM[g]=m
    return EM[g]
IMG={}
def solid(name,col,group='base',rough=.5):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*[((c/255)/12.92 if c/255<=.04045 else ((c/255+.055)/1.055)**2.4) for c in col],1); b.inputs['Roughness'].default_value=rough; m['g']=group; return m
MEAN={}
def split(m,groups):
    """give every face a material for its colour zone; zones that take a tint are rendered neutral grey, keeping their light-to-dark gradient"""
    me=m.data; im=None; src=None
    for sl in m.material_slots:
        for nd in sl.material.node_tree.nodes:
            if nd.type=='TEX_IMAGE': im=nd.image; src=sl.material
    if im is None or not me.uv_layers: return
    if im.name not in IMG: IMG[im.name]=np.array(im.pixels[:],dtype=np.float32).reshape(im.size[1],im.size[0],4)
    px=IMG[im.name]; h,w=px.shape[:2]; uv=me.uv_layers[0].data; lab=[]; acc={}
    for p in me.polygons:
        u=np.mean([uv[i].uv[:] for i in p.loop_indices],axis=0)%1; k=(int(u[0]*8),int(u[1]*8)); g=next((n for n in ('cloth','eye','skin','hair') if k in groups.get(n,())),'base'); lab.append(g)
        if g!='base': c=px[int(u[1]*(h-1)),int(u[0]*(w-1)),:3]; a=acc.setdefault(g,[0,np.zeros(3)]); a[0]+=p.area; a[1]+=c*p.area
    names=sorted(set(lab)); me.materials.clear()
    for g in names:
        if g=='base': mt=src
        else:
            mean=acc[g][1]/max(1e-9,acc[g][0]); q=MEAN.setdefault(g,[0,np.zeros(3)]); q[0]+=acc[g][0]; q[1]+=acc[g][1]
            mt=src.copy(); t=mt.node_tree; bs=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED'); fr=bs.inputs['Base Color'].links[0].from_socket; lin=np.where(mean<=.04045,mean/12.92,((mean+.055)/1.055)**2.4); L=float(lin@np.array([.2126,.7152,.0722]))
            bw=t.nodes.new('ShaderNodeRGBToBW'); mu=t.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.52/max(.004,L); mu.use_clamp=True; t.links.new(fr,bw.inputs[0]); t.links.new(bw.outputs[0],mu.inputs[0]); t.links.new(mu.outputs[0],bs.inputs['Base Color'])
        mt['g']=g; me.materials.append(mt)
    for p,g in zip(me.polygons,lab): p.material_index=names.index(g)
def passes(on):
    s.view_settings.view_transform='Raw' if on else 'Standard'; s.cycles.samples=6 if on else 12; s.cycles.use_denoising=not on
    for o in bpy.data.objects:
        if o.type=='MESH':
            for sl in o.material_slots:
                if on and not sl.material.name.startswith('E'): sl.material['k']=1; BK[(o.name,sl.slot_index)]=sl.material; sl.material=emis(sl.material.get('g','base'))
                elif not on and (o.name,sl.slot_index) in BK: sl.material=BK.pop((o.name,sl.slot_index))
BK={}
def attach(o,arm,bone):
    o.parent=arm; o.parent_type='BONE'; o.parent_bone=bone; b=arm.data.bones[bone]; o.matrix_parent_inverse=(b.matrix_local@Matrix.Translation((0,b.length,0))).inverted()
def prim(kind,loc,rot=(0,0,0),scale=(1,1,1),**k):
    getattr(bpy.ops.mesh,'primitive_'+kind+'_add')(location=loc,rotation=rot,**k); o=bpy.context.object; o.scale=scale; bpy.ops.object.shade_smooth(); return o
def cut_hair(head,keep):
    """delete hair-coloured faces for which keep(centre) is False"""
    import bmesh
    gi=[i for i,m in enumerate(head.data.materials) if m.get('g')=='hair']; bm=bmesh.new(); bm.from_mesh(head.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index in gi and not keep(f.calc_center_median())],context='FACES'); bm.to_mesh(head.data); bm.free()
def custom(kind,arm,head):
    """hair modelled by hand on a bare skull"""
    import bmesh
    from mathutils import noise
    random.seed(7); cy=.005; cz=1.61; R=(.53,.475,.585); out=[]; hm=solid('hair',(200,200,200),'hair',.6); hm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.52,.52,.52,1)
    cut_hair(head,(lambda c:c.z>1.64 and c.y<-.30) if kind=='bald' else (lambda c:not(c.z<1.56 and c.y<-.02)))
    def line(x,y):   # where hair starts: high on the forehead, low at the nape
        f=(1-y/max(1e-6,math.hypot(x,y)))/2 if y or x else .5   # 1 = front, 0 = back
        return 1.40+.20*min(1,f*2)+(.29*max(0,(f-.5)*2)**.8 if f>.5 else 0)
    def add(bm,m=hm):
        me=bpy.data.meshes.new('h'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('h',me); s.collection.objects.link(o); me.materials.append(m)
        for p in me.polygons: p.use_smooth=True
        out.append(o); return o
    def cap(g=.03,up=0):
        return
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=96,v_segments=64,radius=1)
        for v in bm.verts:
            v.co=Vector((v.co.x*(R[0]+g),v.co.y*(R[1]+g)+cy,v.co.z*(R[2]+g)+cz))
        kill=[]
        for v in bm.verts:
            d=v.co.z-line(v.co.x,v.co.y)-up
            if d<-.045: kill.append(v)
            elif d<0: v.co=Vector((v.co.x*.80,v.co.y*.80,v.co.z))   # rolled in to give the edge thickness
        bmesh.ops.delete(bm,geom=kill,context='VERTS'); return add(bm)
    def blob(c,r,amp,fr,face=True,sq=2,sub=6):
        """soft lump with curl texture; the part over the face is folded back into the head"""
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
        for v in bm.verts:
            n=v.co.normalized(); q=(abs(n.x)**sq+abs(n.y)**sq+abs(n.z)**sq)**(-1/sq); p=n*q; w=Vector((p.x*r[0],p.y*r[1],p.z*r[2])); ds=noise.voronoi((w+Vector(c))*fr)[0]; w+=n*amp*(.75-ds[0]*1.5); w+=Vector(c)
            if face:
                ln=line(w.x,min(w.y,-.001))-.02
                if w.y<.05 and w.z<ln and abs(w.x)<.56: w.y=.05
            v.co=w
        return add(bm)
    def ball(p,r,sc=(1,1,1)):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1)
        for v in bm.verts: v.co=Vector((v.co.x*r*sc[0]+p[0],v.co.y*r*sc[1]+p[1],v.co.z*r*sc[2]+p[2]))
        return add(bm)
    def rope(pts,r,twist=.16):
        """a chain of fat beads along a curve: reads as a loc or a braid"""
        P=[Vector(p) for p in pts]; L=[0]
        for i in range(1,len(P)): L.append(L[-1]+(P[i]-P[i-1]).length)
        n=max(2,int(L[-1]/(r*1.05)))
        for i in range(n+1):
            d=L[-1]*i/n; j=max(1,next((k for k in range(len(L)) if L[k]>=d),len(L)-1)); f=(d-L[j-1])/max(1e-6,L[j]-L[j-1]); q=P[j-1].lerp(P[j],f); ball(q,r*(1+twist*(i%2)-.18*(i/n)))
    S=lambda az,el,g=.03:Vector(((R[0]+g)*math.cos(el)*math.sin(az),cy-(R[1]+g)*math.cos(el)*math.cos(az),cz+(R[2]+g)*math.sin(el)))   # az 0 = front
    if kind=='fade': cap(.030)
    if kind=='buzz': cap(.012)
    if kind=='afro': cap(.04); blob((0,.10,1.98),(.80,.66,.66),.075,7.5)
    if kind=='curls': cap(.04); blob((0,.03,1.84),(.63,.58,.47),.15,4.6)
    if kind=='flattop': cap(.025); blob((0,.02,2.13),(.50,.45,.27),.030,9,False,5.5)
    if kind=='highpuff': cap(.022); ball((0,.10,2.17),.20,(1.15,1.1,.7)); blob((0,.12,2.44),(.42,.40,.34),.06,8,False)
    if kind=='puffs':
        cap(.022)
        for sx in(-1,1): blob((sx*.47,.10,2.15),(.31,.30,.30),.055,9,False,2,5)
    if kind=='buns':
        cap(.024)
        for sx in(-1,1): ball((sx*.38,.05,2.18),.20); ball((sx*.33,.04,2.04),.13)
    if kind=='crest':
        cap(.010)
        for i in range(34): t=i/33; e=math.radians(48+t*142); ball((0,cy-math.cos(e)*(R[1]+.05),cz+math.sin(e)*(R[2]+.09)),.155-.03*abs(t-.4),(.62,1,1.15))
    if kind=='locs':
        cap(.035)
        for i in range(30):
            az=math.radians(52+i/29*256); f=(1-math.cos(az))/2; a=S(az*1.0,1.05,.05); m=S(az,.35,.07); e=m+Vector((math.sin(az)*.05,-math.cos(az)*.05,-(.50+.32*f)*random.uniform(.88,1.06))); rope([a,m,e],.060)
        for i in range(9): az=math.radians(-50+i*12.5); rope([S(az,.98,.05),S(az,1.25,.10),S(math.pi+az*.6,1.15,.09)],.060)
    if kind=='locsup':
        cap(.035)
        for i in range(22): az=i/22*6.283; rope([S(az,.62 if math.cos(az)>.2 else .1,.03),S(az,1.05,.05),Vector((0,.10,2.24))],.056)
        ball((0,.10,2.24),.16)
        for i in range(12): az=i/12*6.283; r=random.uniform(.24,.34); rope([(0,.10,2.30),(math.sin(az)*.16,.10-math.cos(az)*.16,2.46),(math.sin(az)*r,.10-math.cos(az)*r,2.30-random.uniform(0,.12))],.058)
    if kind=='twists':
        cap(.035)
        for i in range(74):
            t=(i+.5)/74; el=math.asin(1-t*.86); az=i*2.39996; p=S(az,el,.02)
            if p.z<line(p.x,p.y)+.03: continue
            n=Vector((p.x,p.y-cy,(p.z-cz)*1.2)).normalized(); rope([p,p+n*.12,p+n*.20+Vector((random.uniform(-.05,.05),random.uniform(-.05,.05),-.02))],.058)
    if kind=='braids':
        cap(.018)
        for i in range(9):
            u=(i-4)/4.6; pts=[]
            for j in range(20): e=math.radians(50+j/19*122); q=math.sqrt(1-(u*.92)**2); pts.append((u*.92*(R[0]+.045),cy-math.cos(e)*(R[1]+.045)*q,cz+math.sin(e)*(R[2]+.045)*q))
            p=pts[-1]; pts+=[(p[0]*.98,p[1]+.02,p[2]-.22),(p[0]*.95,p[1]+.03,p[2]-.46)]; rope(pts,.056,.22)
    if kind=='halfbraid':
        cap(.020)
        for i in range(7):
            u=(i-3)/3.7; rope([(u*.9*(R[0]+.04)*math.cos(math.radians(k)*.5),cy-math.cos(math.radians(k))*(R[1]+.045)*math.sqrt(1-(u*.9)**2),cz+math.sin(math.radians(k))*(R[2]+.045)*math.sqrt(1-(u*.9)**2)) for k in range(50,131,10)]+[(0,.42,2.02)],.054,.2)
        ball((0,.46,2.00),.13); rope([(0,.50,1.98),(0,.66,1.80),(0,.62,1.45),(0,.58,1.15)],.105,.2)
    for o in out: attach(o,arm,'head')
def fit_face(kind,arm):
    hz=arm.data.bones['head'].head_local.z; out=[]
    if kind=='phones':
        hp=solid('phone',(230,230,230),'cloth',.35); hp.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.52,.52,.52,1); hd=solid('dark',(38,32,62),'base',.4)
        t=prim('torus',(0,.05,1.80),(math.radians(90),0,0),major_radius=.62,minor_radius=.055,major_segments=44,minor_segments=10); t.data.materials.append(hp); out.append(t)
        import bmesh; bm=bmesh.new(); bm.from_mesh(t.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y<-.12],context='VERTS'); bm.to_mesh(t.data); bm.free()
        for sx in(-1,1):
            for r,d,m,x in((.23,.15,hp,.60),(.145,.18,hd,.62)): c=prim('cylinder',(sx*x,.05,1.70),(0,math.radians(90),0),radius=r,depth=d,vertices=28); c.data.materials.append(m); out.append(c)
    if kind=='patch':
        d=solid('patch',(28,26,38),'base',.6); c=prim('uv_sphere',(.215,-.475,1.60),scale=(.17,.07,.17)); c.data.materials.append(d); out.append(c); t=prim('torus',(0,.03,1.76),(math.radians(8),math.radians(16),0),major_radius=.575,minor_radius=.024,major_segments=44,minor_segments=8); t.data.materials.append(d); out.append(t)
    for o in out: attach(o,arm,'head')
def pose(arm,low,lf,up,uf,armed=True):
    aim=basis(arm,N[up],uf); lo=basis(arm,N[low],lf); arm.animation_data.action=None
    for p in arm.pose.bones: p.matrix_basis=aim[p.name] if p.name in UP and armed else lo[p.name]
    bpy.context.view_layer.update(); hb=arm.pose.bones['head']; loc=hb.matrix.to_translation(); hb.matrix=Matrix.Translation(loc)@arm.data.bones['head'].matrix_local.to_3x3().to_4x4(); bpy.context.view_layer.update(); return arm.matrix_local@hb.matrix.to_translation()
def arms(arm,gn,wx=0):
    """bend both arms so the hands sit on the grip and the fore-end"""
    if 'ikr' not in bpy.data.objects:
        for k in 'rl': e=bpy.data.objects.new('ik'+k,None); s.collection.objects.link(e)
    sh=arm.matrix_local@((arm.pose.bones['upperarm.r'].head+arm.pose.bones['upperarm.l'].head)/2); r=arm.parent
    gn.location=(-.10,sh.y-.33,sh.z-.20); gn.rotation_quaternion=Quaternion((0,0,1),math.radians(90)); gn.scale=(.86,)*3
    for k,p in (('r',(-.13,sh.y-.22,sh.z-.26)),('l',(-.05,sh.y-.52,sh.z-.21))):
        e=bpy.data.objects['ik'+k]; e.parent=r; e.location=p; b=arm.pose.bones['lowerarm.'+k]
        c=b.constraints.get('IK') or b.constraints.new('IK'); c.name='IK'; c.target=e; c.chain_count=2; c.use_tail=True; c.use_stretch=False
    bpy.context.view_layer.update()
FR=[('Running_A',1+i*18/8,'Ranged_2H_Aiming',4) for i in range(8)]+[('Idle_A',1,'Ranged_2H_Aiming',2),('Idle_A',13,'Ranged_2H_Aiming',20)]
def shoot(path): s.render.filepath=path; bpy.ops.render.render(write_still=True)
def big(on):
    if on: el=math.radians(14); co.location=(0,-10*math.cos(el),1.22+10*math.sin(el)); co.rotation_euler=(math.radians(76),0,0); co.data.ortho_scale=3.05; s.render.resolution_x=s.render.resolution_y=420
    else: co.location,co.rotation_euler=CAMG[0],CAMG[1]; co.data.ortho_scale=FS/PU; s.render.resolution_x=s.render.resolution_y=FS
for k in 'rl': e=bpy.data.objects.new('ik'+k,None); s.collection.objects.link(e)
base=set(bpy.data.objects); info={}
if os.environ.get('QUICK'): FR=[FR[2],FR[8]]; s.cycles.samples=8
T={'heads':H,'bodies':B,'face':F}[MODE]
for key,sp in T.items():
    if ONLY and key not in ONLY: continue
    d=f'{OUT}/{MODE}/{key}'; os.makedirs(d,exist_ok=True); MEAN.clear()
    if os.path.exists(d+'/done'): continue
    o,_=load(find('Monster' if sp[0]=='MonsterCostume' else sp[0])); arm=[x for x in o if x.type=='ARMATURE'][0]; r=bpy.data.objects.new('r',None); s.collection.objects.link(r)
    for x in list(o):
        if x.name.startswith('Icosphere'): bpy.data.objects.remove(x,do_unlink=True)
    arm.parent=r; ms=[x for x in arm.children_recursive if x.type=='MESH']; isH=lambda n:any(k in n for k in('Head','Hat','Glass','Goggle','Mask','Helmet','Headband','Sunglass','Cigar','Visor')) and 'Jet' not in n
    gn=None
    if MODE=='heads':
        want=sp[1]; ov=sp[3] if len(sp)>3 else {}; gr=dict(STD); gr['cloth']=set(sp[2]); gr.update(ov); keep=[m for m in ms if (isH(m.name) if want==['*head'] else any(m.name.endswith('_'+w) or m.name.split('.')[0].endswith('_'+w) for w in want))]
        if not keep: print('NO MESH',key,[m.name for m in ms])
        for m in ms:
            if m in keep: split(m,gr)
            else: bpy.data.objects.remove(m,do_unlink=True)
        if len(sp)>4: custom(sp[4],arm,keep[0])
        if len(sp)>4 or key in SHAVE: [cut_hair(m,lambda c:not(c.z<1.56 and c.y<-.02)) for m in keep if m.name.split('.')[0].endswith('_Head')]; j=prim('uv_sphere',(0,-.01,1.49),scale=(.45,.395,.275),segments=40,ring_count=24); jm=solid('skin',(0,0,0),'skin',.6); jm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.50,.50,.50,1); j.data.materials.append(jm); attach(j,arm,'head')
        fr=[FR[8]]
    elif MODE=='face':
        want=sp[1]; ho=None
        for m in ms:
            if any(m.name.split('.')[0].endswith('_'+w) for w in want):
                split(m,STD if key[:2]=='b_' else {})
                if key[:2]=='b_':
                    import bmesh; cut_hair(m,lambda c:c.z<(1.58 if key!='b_wise' else 1.56) and c.y<.02); gi=[i for i,q in enumerate(m.data.materials) if q.get('g')=='hair']; bm=bmesh.new(); bm.from_mesh(m.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index not in gi],context='FACES'); bm.to_mesh(m.data); bm.free()
            else: bpy.data.objects.remove(m,do_unlink=True)
        if len(sp)>2 and sp[2]!='beard': fit_face(sp[2],arm)
        # a bare head hides what is behind it
        o2,_=load(find('Driver')); a2=[x for x in o2 if x.type=='ARMATURE'][0]
        for x in list(o2):
            if x.type=='MESH' and 'Head' in x.name: x.parent=arm; [setattr(md,'object',arm) for md in x.modifiers if md.type=='ARMATURE']; x.is_holdout=True; x.scale=(1,1,1)
            elif x is not a2: bpy.data.objects.remove(x,do_unlink=True)
        a2.hide_render=True; fr=[FR[8]]
    else:
        ov=sp[3] if len(sp)>3 else {}; gr={'skin':STD['skin'],'cloth':set(sp[2])}; gr.update(ov)
        for m in ms:
            if isH(m.name): bpy.data.objects.remove(m,do_unlink=True)
            else: split(m,gr)
        q,_=load(G+sp[1]+'.gltf'); gn=[x for x in q if x.parent is None][0]; gn.rotation_mode='QUATERNION'; gn.parent=r; fr=[(a,b,'Ranged_1H_Aiming',e) if sp[1]=='Pistol' and 0 else (a,b,c,e) for a,b,c,e in FR]
    off=[]
    for ps in (0,1):
        passes(ps==1)
        for fi,f in enumerate(fr):
            hp=pose(arm,*f)
            if gn:
                arms(arm,gn)
            for di in range(9):
                r.rotation_euler=(0,0,math.radians(di*22.5)); shoot(f'{d}/{"sm"[ps]}{di}_{fi}.png')
                if ps==0:
                    w=Matrix.Rotation(math.radians(di*22.5),3,'Z')@hp; e=math.radians(36); off.append((round(w.x*PU,2),round(-((w.z-CZ)*math.cos(e)+w.y*math.sin(e))*PU,2)))
        pose(arm,'Idle_A',6,'Ranged_2H_Aiming',4); 
        if gn:
            arms(arm,gn)
        r.rotation_euler=(0,0,math.radians(26)); big(True); shoot(f'{d}/{"sm"[ps]}p.png'); big(False)
    passes(False)
    json.dump({'off':off,'mean':{g:[int(round(255*float(min(1,v)))) for v in q[1]/max(1e-9,q[0])] for g,q in MEAN.items()}},open(d+'/info.json','w')); open(d+'/done','w').close(); print('done',MODE,key,flush=True)
    for x in list(bpy.data.objects):
        if x not in base: bpy.data.objects.remove(x,do_unlink=True)
