"""Escenarios y cámara de la segunda parte de One Little Star. Unidades en metros."""
from biblioteca.muelle.arte import *
from biblioteca.muelle import muelle,pueblo,noche,actores
from biblioteca.muelle.toma import grupo
from biblioteca.muelle.actores import claves,paso
from .dibujos import BASE,CACHE,TOMAS,DEST,NOMBRES
from math import atan2
import time,sys

def crear(nombre,a,b,muestras=10):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    s.name='One Little Star • '+nombre
    s.frame_start=a;s.frame_end=b
    s.render.engine='BLENDER_EEVEE_NEXT'
    s.eevee.shadow_pool_size='1024';s.eevee.taa_render_samples=muestras
    s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
    s.render.fps=24;s.render.use_persistent_data=True
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
    s.render.image_settings.compression=11
    s.view_settings.view_transform='Standard'
    grupo(s,'01 • Muelle',muelle.construir)
    grupo(s,'02 • Caseta y puerto',pueblo.construir)
    grupo(s,'03 • Noche y agua',lambda:noche.paisaje(s))
    s.use_nodes=True
    nd=s.node_tree.nodes;nd.clear();link=s.node_tree.links.new
    render=nd.new('CompositorNodeRLayers')
    fog=nd.new('CompositorNodeGlare')
    fog.glare_type='FOG_GLOW';fog.quality='MEDIUM'
    for name,value in [('Threshold',1.18),('Size',.70),('Strength',.71),('Smoothness',.15)]:
        if fog.inputs.get(name):fog.inputs[name].default_value=value
    fin=nd.new('CompositorNodeComposite')
    link(render.outputs[0],fog.inputs[0]);link(fog.outputs[0],fin.inputs[0])
    render.location=(-600,0);fog.location=(-270,0);fin.location=(60,0)
    s.render.compositor_device='GPU'
    return s

def trayectoria(s,plan,camara):
    cam=obj('Cámara • '+s.name,bpy.data.cameras.new('Óptica • puerta 36 mm'))
    s.camera=cam
    d=cam.data
    d.clip_end=245;d.sensor_width=36;d.dof.use_dof=True
    d.dof.aperture_blades=7
    poses={}
    for f in plan:
        cx,cy,cz,x,y,z,lente,dia,*foco=camara(f)
        cam.location=(cx,cy,cz)
        v=Vector((x,y,z))-cam.location
        cam.rotation_euler=v.to_track_quat('-Z','Y').to_euler()
        d.lens=lente;d.dof.aperture_fstop=dia*.46
        d.dof.focus_distance=v.length if not foco else foco[0]
        poses[f]=(cx,cy,cz)
        for a,k in [(cam,'location'),(cam,'rotation_euler'),(d,'lens'),(d.dof,'focus_distance'),(d.dof,'aperture_fstop')]:
            a.keyframe_insert(data_path=k,frame=f)
    return poses

def reparto(poses):
    pie=actores.sombra()
    for j,(x,y,alto) in enumerate(actores.LOCAL):
        nombre=NOMBRES[j]
        m=actores.material_celda(nombre+' • dibujo',DEST/f'{nombre}_0160.png')
        n=next(n for n in m.node_tree.nodes if n.type=='TEX_IMAGE')
        n.image_user.frame_start=160;n.image_user.frame_duration=897;n.image_user.frame_offset=159
        u=alto/1118.
        verts=[(ix*u,0,iz*u) for ix,iz in [(-384,-110),(384,-110),(384,1210),(-384,1210)]]
        a=malla(nombre+' • lámina',verts,[(0,1,2,3)],m)
        uv=a.uv_layers.new()
        for i,k in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=k
        actor=obj(nombre,a,(x,y,.002+3.125*u if j==0 else .004))
        dy=.205*alto;dx=.34*alto
        contacto=obj(nombre+' • sombra',malla('Contacto',[(-dx,-dy,0),(dx,-dy,0),(dx,dy,0),(-dx,dy,0)],[(0,1,2,3)],pie),(x,y,.005))
        for f,(cx,cy,cz) in poses.items():
            giro=atan2(cx-x,y-cy)
            for o in (actor,contacto):
                o.rotation_euler.z=giro
                o.keyframe_insert(data_path='rotation_euler',frame=f)

def filmar(s,nombre,plan,marcas):
    TOMAS.mkdir(exist_ok=True)
    CACHE.mkdir(exist_ok=True,parents=True)
    for f,t in marcas.items():s.timeline_markers.new(t,frame=f)
    s.frame_set(plan[0])
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                area.spaces.active.region_3d.view_perspective='CAMERA'
                area.spaces.active.overlay.show_overlays=False
                area.spaces.active.shading.color_type='TEXTURE'
    bpy.context.preferences.filepaths.save_version=0
    s.render.filepath=str(TOMAS)+'/'
    destino=BASE/(nombre+'.blend')
    args=sys.argv[1:]
    prueba='--previa' in args
    if not prueba:
        bpy.data.orphans_purge(do_recursive=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(destino),compress=True,relative_remap=True)
        s.render.filepath='//tomas/'
        bpy.ops.file.make_paths_relative()
        bpy.ops.wm.save_as_mainfile(filepath=str(destino),compress=True,relative_remap=False)
    else:
        s.render.resolution_percentage=40;s.eevee.taa_render_samples=6
    tomas=[int(n) for n in args if n!='--previa'] or plan
    print('Rodaje',time.time(),len(tomas))
    for f in tomas:
        assert f in plan
        s.frame_set(f)
        s.render.filepath=str(CACHE/f'v{f}.png' if prueba else TOMAS/f'{f:04d}.png')
        bpy.ops.render.render(write_still=True)
    print('Final',time.time())
