"""Visor de dibujos enlazado a la proyección del rig. No exige scripts al abrir."""
from .movimiento import CACHE
import math,json
import bpy
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath=str(CACHE/'base.blend'),load_ui=False)
bpy.context.preferences.filepaths.save_version=0
s=bpy.context.scene
s.name='02 · Mostrador'
rig=s.objects['SYNR · Protagonista']
rig.show_in_front=False
datos=json.loads((CACHE/'celdas.json').read_text())
res=json.loads((CACHE/'resuelto.json').read_text())
nombres=json.loads((CACHE/'huesos.json').read_text())
for o in s.objects:
    if o.type in ('MESH','CURVE','LIGHT'):o.hide_render=True
s.render.engine='CYCLES'
s.cycles.samples=6
s.cycles.max_bounces=1
s.cycles.transparent_max_bounces=32
s.cycles.use_denoising=False
s.cycles.use_adaptive_sampling=False
s.cycles.filter_width=1
s.render.resolution_x=1920
s.render.resolution_y=1080
s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.render.dither_intensity=0
s.view_settings.view_transform='Standard'
s.view_settings.look='None'
s.view_settings.exposure=0
s.render.filepath='//render/f_'
pantalla=bpy.data.collections.new('02 · Dibujo en cámara')
s.collection.children.link(pantalla)
guia=bpy.data.collections.new('02 · Proyección del rig')
pantalla.children.link(guia)
cam=bpy.data.cameras.new('Plano general · acabado')
cam.type='ORTHO'
cam.ortho_scale=1.92
visor=bpy.data.objects.new(cam.name,cam)
pantalla.objects.link(visor)
visor.location=(0,-11,1.2)
visor.rotation_euler.x=math.pi/2
s.camera=visor

# Escala en pantalla. El mismo objetivo y la misma composición que CAM_general.
F=1920*53/36
ca,sa=math.cos(.055),math.sin(.055)
def proyectar(p):
    x,y,z=p
    d=ca*(y+8.17)-sa*(z-1.53)
    return (F*(x-.05)/d*.001,F*(sa*(y+8.17)+ca*(z-1.53))/d*.001,-1.5)
def ancla(k,live):
    ob=bpy.data.objects.new(('Proyección · ' if live else 'Original · ')+k,None)
    guia.objects.link(ob)
    ob.parent=visor
    ob.empty_display_size=.002
    ob.location.z=-1.5
    if live:
        for i,expr in enumerate(['(x-.05)',f'({sa}*(y+8.17)+{ca}*(z-1.53))']):
            dr=ob.driver_add('location',i).driver
            for ax in 'xyz':
                a=dr.variables.new();a.name=ax;a.type='TRANSFORMS'
                t=a.targets[0]
                if k in nombres:
                    t.id=rig;t.bone_target=nombres[k]
                else:t.id=s.objects['Maletin' if k=='maletin' else 'Agarre_asa']
                t.transform_type='LOC_'+ax.upper()
                t.transform_space='WORLD_SPACE'
            dr.expression=f'{F*.001}*{expr}/({ca}*(y+8.17)-{sa}*(z-1.53))'
    else:
        for i,p in enumerate(res,1):
            ob.location=proyectar(p[k])
            ob.keyframe_insert('location',frame=i)
    return ob
proy={k:ancla(k,True) for k in [*nombres,'maletin','asa']}
bases={k:ancla(k,False) for k in nombres}
def deformacion(ob,lista):
    # La variación de cada articulación arrastra la zona más cercana del dibujo.
    tree=bpy.data.node_groups.new('Ajuste · '+ob.name,'GeometryNodeTree')
    tree.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry')
    tree.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    def nodo(tipo,x,y):
        nd=tree.nodes.new(tipo);nd.location=(x,y);return nd
    link=tree.links.new
    def obj(o,x,y):
        n=nodo('GeometryNodeObjectInfo',x,y)
        n.transform_space='RELATIVE'
        n.inputs['Object'].default_value=o
        return n.outputs['Location']
    def op(tipo,a,b,x,y):
        n=nodo('ShaderNodeVectorMath',x,y)
        n.operation=tipo
        link(a,n.inputs[0]);link(b,n.inputs['Scale'] if tipo=='SCALE' else n.inputs[1])
        return n.outputs['Value' if tipo=='DISTANCE' else 'Vector']
    def mathop(tipo,a,b,x,y):
        n=nodo('ShaderNodeMath',x,y);n.operation=tipo
        for i,val in enumerate([a,b]):
            if isinstance(val,(float,int)):n.inputs[i].default_value=val
            else:link(val,n.inputs[i])
        return n.outputs[0]
    pos=nodo('GeometryNodeInputPosition',-1200,320).outputs[0]
    for j,k in enumerate(lista):
        y=-j*605
        ref=obj(bases[k],-1330,y)
        destino=obj(proy[k],-1330,y-282)
        r=op('DISTANCE',pos,ref,-1060,y)
        dr=op('SUBTRACT',destino,ref,-1060,y-235)
        peso=mathop('POWER',mathop('MAXIMUM',r,.004,-865,y),-3.1,-680,y)
        delta=op('SCALE',dr,peso,-454,y-120)
        suma=delta if j==0 else op('ADD',suma,delta,-248+190*j,y-56)
        pesos=peso if j==0 else mathop('ADD',pesos,peso,-248+190*j,y+160)
    offset=op('SCALE',suma,mathop('DIVIDE',1.,pesos,380,-265),580,-170)
    entrada=nodo('NodeGroupInput',525,90)
    salida=nodo('NodeGroupOutput',1060,90)
    fija=nodo('GeometryNodeSetPosition',815,90)
    link(entrada.outputs[0],fija.inputs['Geometry']);link(offset,fija.inputs['Offset'])
    link(fija.outputs[0],salida.inputs[0])
    mod=ob.modifiers.new('Articulaciones','NODES');mod.node_group=tree

def material(obj,info):
    n=info['nombre'] if info['nombre']=='fondo' else 'c_'+info['nombre']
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
    tex.image=bpy.data.images.load(str(CACHE/(n+'.png')))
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

def pintar(info):
    n=info['nombre'];b=info['ancla']
    deform=[]
    if n.startswith('Manga'):deform=[p+n[-1] for p in ('hombro','codo','mano')]
    if n.startswith('Pantalón'):deform=[p+n[-1] for p in ('cadera','rodilla','pie')]
    if n=='Tronco':deform=['pelvis','torso']
    tam=14 if deform else 1
    me=bpy.data.meshes.new(n)
    paso=tam+1
    puntos=[(i/tam,j/tam) for j in range(paso) for i in range(paso)]
    polys=[(q,q+1,q+paso+1,q+paso) for j in range(tam) for i in range(tam) for q in [j*paso+i]]
    me.from_pydata([(u*info['w']*.001,(v-1)*info['h']*.001,0) for u,v in puntos],[],polys)
    me.update()
    uv=me.uv_layers.new()
    for loop in me.loops:
        u,v=puntos[loop.vertex_index]
        uv.data[loop.index].uv=(u/info['columnas'],v/info['filas'])
    ob=bpy.data.objects.new('Dibujo · '+n,me)
    pantalla.objects.link(ob)
    ob.parent=visor if not b else (bases[b] if deform else proy[b])
    for i,(x,y,z,j) in enumerate(info['claves'],1):
        ob.location=(x*.001,-y*.001,-1.55 if not b else (z-9)*.0004)
        if b:ob.keyframe_insert('location',frame=i)
    if deform:deformacion(ob,deform)
    material(ob,info)
pintar(dict(nombre='fondo',ancla='',w=1920,h=1080,claves=[[-960,-540,0,0]],columnas=1,filas=1))
for info in datos:pintar(info)
for a in bpy.context.screen.areas:
    if a.type=='VIEW_3D':
        sp=a.spaces.active
        sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=1
        sp.overlay.show_overlays=False
        sp.shading.type='MATERIAL'
        sp.shading.use_scene_world=True
        sp.shading.use_scene_lights=True
bpy.ops.object.select_all(action='DESELECT')
bpy.context.view_layer.objects.active=rig
rig.select_set(True)
s.frame_set(114)
bpy.context.view_layer.update()
for k,x in proy.items():
    esperado=Vector(proyectar(res[113][k]))
    print(k,'desvío',round((x.location-esperado).length,7))
    assert (x.location-esperado).length<.00004
bpy.ops.wm.save_as_mainfile(filepath=str(CACHE/'SYNR_02.blend'),compress=True)
