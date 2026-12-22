import bpy,sys,os,math,glob
from mathutils import Vector,Matrix,Quaternion
A='/home/claude/georgeqle/assets-kaykit-3d-characters/assets/kaykit/'
def load(p):
    b=set(bpy.data.objects); a=set(bpy.data.actions); bpy.ops.import_scene.gltf(filepath=p); return [o for o in bpy.data.objects if o not in b],[x for x in bpy.data.actions if x not in a]
def scene(res,samples=14):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=samples; s.cycles.use_denoising=True; s.cycles.max_bounces=3; s.render.film_transparent=True; s.render.resolution_x=s.render.resolution_y=res; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.view_settings.view_transform='Standard'; s.render.use_persistent_data=True; s.render.threads_mode='FIXED'; s.render.threads=2
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.80,.88,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.85
    def sun(e,rot,c):
        l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=.12; l.color=c; o=bpy.data.objects.new('s',l); s.collection.objects.link(o); o.rotation_euler=rot
    sun(3.0,(math.radians(42),math.radians(-28),0),(1,.95,.86)); sun(1.1,(math.radians(60),math.radians(40),math.radians(180)),(.75,.86,1))
    return s
def cam(s,elev,size,z):
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=size; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; e=math.radians(elev); o.location=(0,-10*math.cos(e),z+10*math.sin(e)); o.rotation_euler=(math.radians(90-elev),0,0); return o
