"""Planos ortográficos, celdas empaquetadas y claves nativas en Blender 4.5."""
from pathlib import Path
import math, json, sys, os
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

raiz=Path(__file__).resolve().parent
os.chdir(raiz)
bpy.ops.wm.read_factory_settings(use_empty=True)
esc=bpy.context.scene
esc.name='01 · Actuación'
datos=json.loads(Path('cache/planos.json').read_text())
N=len(datos[0]['claves'])
F=100.0
def camara(sc,w,h):
    sc.render.engine='CYCLES'
    sc.cycles.samples=6
    sc.cycles.max_bounces=1
    sc.cycles.transparent_max_bounces=24
    sc.cycles.use_denoising=False
    sc.cycles.use_adaptive_sampling=False
    sc.cycles.filter_width=1
    sc.render.resolution_x=w
    sc.render.resolution_y=h
    sc.render.resolution_percentage=100
    sc.render.fps=24
    sc.render.image_settings.file_format='PNG'
    sc.render.image_settings.color_mode='RGB'
    sc.render.filepath='//render/f_'
    sc.view_settings.view_transform='Standard'
    sc.render.dither_intensity=0
    sc.world=bpy.data.worlds.new('Fondo · '+sc.name)
    sc.world.color=(.91,.89,.98)
    sc.frame_start=1
    sc.frame_end=N if sc==esc else 1
    data=bpy.data.cameras.new(sc.name)
    data.type='ORTHO'
    data.ortho_scale=w/F
    ob=bpy.data.objects.new('Cámara fija · '+sc.name,data)
    sc.collection.objects.link(ob)
    ob.location=(w/(2*F),-h/(2*F),30)
    ob.lock_location=(True,True,True)
    ob.lock_rotation=(True,True,True)
    sc.camera=ob
camara(esc,1920,1080)
vistas=bpy.data.scenes.new('01 · Modelo')
camara(vistas,2600,1220)

def vacio(n,padre=None):
    e=bpy.data.objects.new(n,None)
    esc.collection.objects.link(e)
    e.empty_display_size=.46
    e.empty_display_type='CIRCLE'
    e.parent=padre
    return e
def claves(e,l,afecto=True):
    e.scale=(l[0][3],l[0][3],1)
    for i,(x,y,a,s,j) in enumerate(l,1):
        e.location=(x/F,-y/F,0)
        e.rotation_euler.z=-math.radians(a)
        if afecto:
            e.keyframe_insert(data_path='location',index=0,frame=i)
            e.keyframe_insert(data_path='location',index=1,frame=i)
        e.keyframe_insert(data_path='rotation_euler',index=2,frame=i)
def material(obj,info):
    n=info['nombre']
    mat=bpy.data.materials.new(n)
    mat.use_nodes=True
    mat.surface_render_method='BLENDED'
    mat.use_transparency_overlap=False
    tree=mat.node_tree
    tree.nodes.clear()
    def node(t,x,y):
        nd=tree.nodes.new(t)
        nd.location=(x,y)
        return nd
    link=tree.links.new
    uv=node('ShaderNodeTexCoord',-1000,120)
    sec=node('ShaderNodeVectorMath',-780,120)
    sec.operation='ADD'
    sec.label='Celda · posición'
    link(uv.outputs['UV'],sec.inputs[0])
    c,r=info['columnas'],info['filas']
    off=sec.inputs[1]
    prev=None
    for i,(*_,j) in enumerate(info['claves'],1):
        if j==prev: continue
        off.default_value=(j%c/c,(r-1-j//c)/r,0)
        if c*r>1:
            for a in range(2):off.keyframe_insert(data_path='default_value',index=a,frame=i)
        prev=j
    if tree.animation_data:
        for fc in tree.animation_data.action.fcurves:
            for k in fc.keyframe_points:k.interpolation='CONSTANT'
    tex=node('ShaderNodeTexImage',-537,120)
    tex.image=bpy.data.images.load(str(raiz/'cache'/(n+'.png')))
    tex.image.pack()
    tex.image.filepath='//cache/'+n+'.png'
    for recurso in tex.image.packed_files:
        recurso.filepath=tex.image.filepath
    tex.extension='EXTEND'
    tex.interpolation='Linear'
    link(sec.outputs[0],tex.inputs[0])
    emit=node('ShaderNodeEmission',-155,175)
    link(tex.outputs['Color'],emit.inputs['Color'])
    alpha=node('ShaderNodeBsdfTransparent',-155,35)
    mix=node('ShaderNodeMixShader',90,110)
    link(tex.outputs['Alpha'],mix.inputs[0])
    link(alpha.outputs[0],mix.inputs[1])
    link(emit.outputs[0],mix.inputs[2])
    end=node('ShaderNodeOutputMaterial',335,110)
    link(mix.outputs[0],end.inputs['Surface'])
    obj.data.materials.append(mat)

def plano(sc,info,padre,depth):
    x,y,w,h=info['box']
    n=info['nombre']
    me=bpy.data.meshes.new(n)
    me.from_pydata([((x+xx)/F,-(y+yy)/F,0) for xx,yy in ((0,h),(w,h),(w,0),(0,0))],[],[(0,1,2,3)])
    me.update()
    uv=me.uv_layers.new()
    for i,(u,v) in enumerate(((0,0),(1,0),(1,1),(0,1))):
        uv.data[i].uv=(u/info['columnas'],v/info['filas'])
    ob=bpy.data.objects.new(n,me)
    sc.collection.objects.link(ob)
    ob.parent=padre
    ob.location.z=depth
    if n=='Luz':
        ob.location.xy=(-.02,.02)
        ob.scale=(1924/1920,1084/1080,1)
    if sc==vistas:
        x,y,*_=info['claves'][0]
        ob.location.xy=(x/F,-y/F)
    material(ob,info)
    return ob

ra=vacio('Protagonista')
torso=vacio('01 · Torso',ra)
cabeza=vacio('02 · Cabeza',ra)
mano=vacio('03 · Muñeca',ra)
anillo=vacio('04 · Ajuste del puño',mano)
index={item['nombre']:item['claves'] for item in datos}
claves(torso,index['Sudadera'])
claves(cabeza,index['Cabeza'])
claves(mano,index['Guante'])
claves(anillo,[(0,0,c[2]-m[2],1,0) for c,m in zip(index['Puño'],index['Guante'])],False)
for i,info in enumerate(datos):
    if i>=15:
        plano(vistas,info,None,0)
        continue
    par=([None]+[torso]*3+[ra,torso,mano,anillo]+[cabeza]*6+[None])[i]
    plano(esc,info,par,i*.05)
for f,n in [(1,'Entrada'),(14,'Anticipación'),(36,'Extensión'),(56,'Ojos'),(68,'Pausa'),(77,'Párpados'),(86,'Palma'),(97,'A'),(105,'B'),(113,'A'),(128,'Salida')]:
    esc.timeline_markers.new(n,frame=f)
for a in bpy.context.screen.areas:
    if a.type=='VIEW_3D':
        sp=a.spaces.active
        sp.region_3d.view_perspective='CAMERA'
        sp.region_3d.view_camera_zoom=3
        sp.overlay.show_overlays=False
        sp.shading.type='MATERIAL'
        sp.shading.use_scene_world=True
        sp.shading.use_scene_lights=True

# Proyección de los orígenes locales y bases de cada plano en la cámara fija.
# Se conserva la geometría vectorial en el acabado de los trazos.
def proyeccion(sc,o):
    def xy(x,y):
        v=world_to_camera_view(sc,sc.camera,o.matrix_world @ Vector((x/F,-y/F,0)))
        return v.x*sc.render.resolution_x, (1-v.y)*sc.render.resolution_y
    x,y=xy(0,0)
    u,v=xy(100,0)
    a=math.degrees(math.atan2(v-y,u-x))
    s=math.hypot(u-x,v-y)/100
    return [round(x,3), round(y,3), round(a,4), round(s,5)]
pos=[]
for f in range(1,N+1):
    esc.frame_set(f)
    pos.append({d['nombre']:proyeccion(esc,esc.objects[d['nombre']]) for d in datos[:15]})
Path('cache/camara.json').write_text(json.dumps(pos))
esc.frame_set(1)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(raiz/'SYNR_01.blend'),compress=True)
if len(sys.argv)>1:
    for f in map(int,sys.argv[1:]):
        esc.frame_set(f)
        esc.render.filepath=str(raiz/'cache'/f'prueba-{f}.png')
        bpy.ops.render.render(write_still=True)
