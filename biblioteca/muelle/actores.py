"""Planos de dibujo verticales. La perspectiva y las oclusiones son de la cámara."""
from .arte import *
from .elenco import DEST,INICIO,N,NOMBRES,PLAN
from math import atan2

LOCAL=[(0,0,1.67),(-1.78,1.21,1.49),(-.94,.62,1.095),(1.82,1.39,1.54),(.99,.74,1.25)]
def paso(t,a,b):
    v=max(0,min((t-a)/(b-a),1.))
    return v*v*(3-2*v)
def claves(f,*pos):
    for a,b in zip(pos,pos[1:]):
        if f<=b[0]:
            u=paso(f,a[0],b[0])
            return tuple(x+(y-x)*u for x,y in zip(a[1:],b[1:]))
    return pos[-1][1:]
def camara(f):
    # Posición, punto de atención, focal física y apertura de diafragma.
    if 221<=f<=309:
        return claves(f,
            (221,-1.835,3.91,.955, 0,11.67,1.27,46,3.5),
            (247,-.64,.72,.95, 0,7.85,1.06,39,3.5),
            (278,.47,-4.02,1.06, 0,1.51,.88,34,3.0),
            (309,.89,-5.17,1.52, .03,.42,.90,35,3.4))
    if f not in PLAN:raise ValueError(f)
    if f<582:
        return claves(f,(511, .84,-2.14,1.39, .012,0,1.225,48,2.4),
                        (532,.49,-2.52,1.28,-.132,0,1.16,46,2.6),
                        (566,-.56,-3.22,1.15,.095,.01,1.051,42,2.8),
                        (582,-.8,-3.45,1.12,.08,.04,1.04,40,2.8))
    if f<620:return claves(f,(582,-.39,-2.71,1.145,-.05,0,1.10,44,2.7),(620,-.58,-2.52,1.09,-.066,0,1.12,44,2.4))
    if f<672:return claves(f,(620,-.735,-1.75,1.08,-1.34,.83,.88,41,5.6),(672,-1.42,-1.94,.87,-1.42,.94,.898,42,5))
    return claves(f,(672,-1.09,-4.42,1.03,-.034,.39,.956,34,3.4),
                   (717,-.24,-5.58,1.63,0,.49,1.15,33,3.6),
                   (765,1.94,-6.53,3.21,.011,.68,1.16,36,4.0))

def trayectoria(s):
    cam=obj('Cámara • One Little Star',bpy.data.cameras.new('Óptica • puerta 36 mm'))
    s.camera=cam
    d=cam.data
    d.clip_end=245;d.sensor_width=36;d.dof.use_dof=True
    d.dof.aperture_blades=7
    poses=[]
    for t,f in enumerate(PLAN,INICIO):
        cx,cy,cz,x,y,z,lente,dia=camara(f)
        cam.location=(cx,cy,cz)
        v=Vector((x,y,z))-cam.location
        cam.rotation_euler=v.to_track_quat('-Z','Y').to_euler()
        d.lens=lente;d.dof.aperture_fstop=dia*.46
        d.dof.focus_distance=v.length
        poses.append((cx,cy,cz))
        for a,k in [(cam,'location'),(cam,'rotation_euler'),(d,'lens'),(d.dof,'focus_distance'),(d.dof,'aperture_fstop')]:
            a.keyframe_insert(data_path=k,frame=t)
        if f in (511,582,620,672):
            s.timeline_markers.new({511:'Llamada',582:'Palmas',620:'Respuesta',672:'El grupo'}[f],frame=t)
    return poses

def material_celda(nombre,ruta):
    m=bpy.data.materials.new(nombre)
    m.use_nodes=True;m.surface_render_method='DITHERED';m.use_transparency_overlap=False
    n=m.node_tree.nodes;n.clear();link=m.node_tree.links.new
    output=n.new('ShaderNodeOutputMaterial')
    mix=n.new('ShaderNodeMixShader')
    transparente=n.new('ShaderNodeBsdfTransparent')
    tex=n.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(ruta))
    tex.image.source='SEQUENCE'
    u=tex.image_user;u.frame_duration=N;u.frame_start=INICIO;u.frame_offset=0;u.use_auto_refresh=True
    luz=n.new('ShaderNodeEmission')
    link(tex.outputs['Color'],luz.inputs[0]);link(tex.outputs['Alpha'],mix.inputs[0])
    link(transparente.outputs[0],mix.inputs[1]);link(luz.outputs[0],mix.inputs[2])
    link(mix.outputs[0],output.inputs[0])
    for nodo,x,y in [(output,280,0),(mix,60,30),(transparente,-220,40),(luz,-230,-140),(tex,-580,80)]:nodo.location=(x,y)
    return m
def sombra():
    m=bpy.data.materials.new('Contacto • violeta')
    m.use_nodes=True;m.surface_render_method='BLENDED'
    nt=m.node_tree;nd=nt.nodes;nd.clear();link=nt.links.new
    tc=nd.new('ShaderNodeTexCoord');d=nd.new('ShaderNodeVectorMath')
    d.operation='DISTANCE';d.inputs[1].default_value=(.5,.5,.5)
    link(tc.outputs['Generated'],d.inputs[0])
    r=nd.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].color=(.81,.81,.81,1)
    r.color_ramp.elements[1].position=.495;r.color_ramp.elements[1].color=(0.,0.,0.,1.)
    r.color_ramp.interpolation='EASE'
    link(d.outputs['Value'],r.inputs[0])
    mix=nd.new('ShaderNodeMixShader');negro=nd.new('ShaderNodeEmission')
    negro.inputs['Color'].default_value=(.015,.009,.040,1)
    link(r.outputs[0],mix.inputs[0]);link(nd.new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[1]);link(negro.outputs[0],mix.inputs[2])
    link(mix.outputs[0],nd.new('ShaderNodeOutputMaterial').inputs[0])
    return m
def reparto(poses):
    pie=sombra()
    tomas=[]
    for j,(x,y,alto) in enumerate(LOCAL):
        nombre=NOMBRES[j]
        m=material_celda(nombre+' • dibujo',DEST/f'{nombre}_0001.png')
        u=alto/1118.
        verts=[(ix*u,0,iz*u) for ix,iz in [(-384,-110),(384,-110),(384,1210),(-384,1210)]]
        a=malla(nombre+' • lámina',verts,[(0,1,2,3)],m)
        uv=a.uv_layers.new()
        for i,k in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=k
        actor=obj(nombre,a)
        dy=.205*alto;dx=.34*alto
        contacto=obj(nombre+' • sombra',malla('Contacto',[(-dx,-dy,0),(dx,-dy,0),(dx,dy,0),(-dx,dy,0)],[(0,1,2,3)],pie))
        datos=[]
        # El borde de la suela del protagonista queda 3,125 unidades
        # de dibujo por debajo del origen nominal de estas poses.
        actor.location=(x,y,.002+3.125*u if j==0 else .004)
        contacto.location=(x,y,.005)
        for t,(cx,cy,cz) in enumerate(poses,INICIO):
            giro=atan2(cx-x,y-cy)
            actor.rotation_euler.z=giro
            contacto.rotation_euler.z=giro
            datos.append((x,y,giro,alto))
            for o in (actor,contacto):
                o.keyframe_insert(data_path='rotation_euler',frame=t)
        tomas.append(datos)
    return tomas
