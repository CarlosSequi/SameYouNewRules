"""Formas de la maqueta de puerto. Unidades en metros. Color de entrada sRGB."""
import bpy
from math import sin,cos,tau,pi
from mathutils import Vector
from functools import lru_cache

def rgb(c):
    if not isinstance(c,str):return tuple(c)
    v=bytes.fromhex(c.lstrip('#'))
    return tuple(((n/255+.055)/1.055)**2.4 if n>10 else n/3294.6 for n in v[:3])
def mat(nombre,color_hex_sRGB,brillo=0,metal=0,aspereza=.55):
    m=bpy.data.materials.get(nombre)
    if m:return m
    m=bpy.data.materials.new(nombre)
    col=rgb(color_hex_sRGB)+(1.,)
    m.diffuse_color=col
    m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=col
    p.inputs['Roughness'].default_value=aspereza
    p.inputs['Metallic'].default_value=metal
    p.inputs['Specular IOR Level'].default_value=.32
    if brillo:
        p.inputs['Emission Color'].default_value=col
        p.inputs['Emission Strength'].default_value=brillo
    return m

def malla(nombre,puntos,caras,material,suave=False):
    a=bpy.data.meshes.new(nombre)
    a.from_pydata(puntos,[],caras)
    if material:a.materials.append(material)
    if suave:
        for i in a.polygons:i.use_smooth=True
    a.update()
    return a
def obj(nombre,datos,centro=(0,0,0),rot=(0,0,0)):
    res=bpy.data.objects.new(nombre,datos)
    bpy.context.collection.objects.link(res)
    res.location=centro
    res.rotation_euler=rot
    return res
@lru_cache(None)
def cubo(dim,ma):
    x,y,z=[i/2 for i in dim]
    return malla('Tablero',[(i*x,j*y,k*z) for k in (-1,1) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[(3,2,1,0),(4,5,6,7)]+[(j,(j+1)%4,(j+1)%4+4,j+4) for j in range(4)],ma)
def caja(nombre,centro,dimensiones,material,bisel=0,rot=(0,0,0)):
    b=obj(nombre,cubo(tuple(dimensiones),material),centro,rot)
    if bisel:
        m=b.modifiers.new('Canto redondo','BEVEL')
        m.width=min(bisel,min(dimensiones)*.49);m.segments=3;m.harden_normals=True
    return b
@lru_cache(None)
def redondo(n,r1,r2,ma):
    v=[(r*cos(tau*i/n),r*sin(tau*i/n),k) for k,r in [(-.5,r1),(.5,r2)] for i in range(n)]
    f=[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]
    m=malla('Torneado',v,f+[tuple(reversed(range(n))),tuple(range(n,n*2))],ma,True)
    for i in [-2,-1]:m.polygons[i].use_smooth=False
    for e in m.edges:
        if e.vertices[0]//n==e.vertices[1]//n:e.use_edge_sharp=True
    return m
def cilindro(nombre,a,b,radio,material,n=16,r2=None):
    a,b=Vector(a),Vector(b)
    v=b-a
    ob=obj(nombre,redondo(n,radio,radio if r2 is None else r2,material),(a+b)/2,v.to_track_quat('Z','Y').to_euler())
    ob.scale.z=v.length
    return ob
@lru_cache(None)
def esfera(n,ma):
    import bmesh
    bm=bmesh.new()
    bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=max(5,n//2),radius=1.)
    m=bpy.data.meshes.new('Esfera')
    bm.to_mesh(m);bm.free()
    m.materials.append(ma)
    for f in m.polygons:f.use_smooth=True
    return m
def bola(nombre,centro,radios_xyz,material,n=16):
    ob=obj(nombre,esfera(n,material),centro)
    ob.scale=(radios_xyz,)*3 if isinstance(radios_xyz,(int,float)) else radios_xyz
    return ob
def tubo(nombre,puntos_xyz,radio,material,n=8):
    cu=bpy.data.curves.new(nombre,'CURVE')
    cu.dimensions='3D';cu.resolution_u=1;cu.bevel_depth=radio;cu.bevel_resolution=max(0,(n-4)//2);cu.use_fill_caps=True
    cu.materials.append(material)
    pts=list(puntos_xyz)
    sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
    for punto,coord in zip(sp.points,pts):punto.co=(*coord,1.)
    return obj(nombre,cu)
def aro(nombre,centro,radio_mayor,radio_menor,material,rot=(0,0,0),n=32):
    ob=tubo(nombre,[(radio_mayor*cos(i*tau/n),radio_mayor*sin(i*tau/n),0) for i in range(n)],radio_menor,material)
    ob.data.splines[0].use_cyclic_u=True;ob.location=centro;ob.rotation_euler=rot
    return ob
