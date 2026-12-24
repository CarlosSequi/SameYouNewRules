"""Mantener la capucha redonda al doblar el cabo sin mover los puntos de agarre."""
from .lancha import ESC,DEST,pose,serie,capas,voz,PAPELES
from biblioteca.personajes05.hermana import DEFS,group,cabeza
from biblioteca.identidad.dibujo import render
from math import atan2,pi
CUADROS=(*range(850,889),*range(926,996))
BOX=(-219,-219,438,438)
def dibujar():
    for f in range(850,996):
        d=''
        if f in CUADROS:
            luz=serie(f,(765,0),(780,1),(800,.84),(843,.72),(876,1),(949,.75),(1056,.92))
            x,y,a=pose(f)
            c=cabeza(f,voz(f),luz)
            silueta=capas(f,voz(f),luz)[0]
            final=group(c,x,y,a)
            prefijo=final[:final.index(c)]
            cuerpo=silueta[:silueta.rindex(prefijo)]
            (DEST/f'Capucha_{f-159:04d}.png').write_bytes(render(cuerpo,*PAPELES[0][1:3]))
            d=DEFS+group(c,0,0,a)
        (DEST/f'Rostro_{f-849:04d}.png').write_bytes(render(d,BOX,1.66))

def montar(poses,mov):
    from biblioteca.muelle.arte import obj,malla,Vector
    from biblioteca.muelle.actores import material_celda
    from mathutils import Euler
    m=material_celda('Capucha • viraje',DEST/'Rostro_0001.png')
    n=next(n for n in m.node_tree.nodes if n.type=='TEX_IMAGE')
    n.image_user.frame_duration=146;n.image_user.frame_start=850
    r=219*ESC
    papel=malla('Rostro',[(-r,0,-r),(r,0,-r),(r,0,r),(-r,0,r)],[(0,1,2,3)],m)
    uv=papel.uv_layers.new()
    for i,k in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=k
    actor=obj('Hermana • rostro en los giros',papel)
    for f in [160,849,*range(850,996)]:
        actor.hide_render=f not in CUADROS
        actor.keyframe_insert(data_path='hide_render',frame=f)
        if f not in CUADROS:continue
        pos,rot=mov(f)
        x,y,a=pose(f)
        pivote=Vector(pos)+Euler(rot).to_matrix()@Vector((x*ESC,-.098,-y*ESC))
        cam=Vector(poses[f])
        v=pivote-cam
        # Mantener el centro proyectado al sacar la cabeza por delante de las mangas.
        k=1-.58/v.length
        actor.location=cam+v*k
        actor.scale=(k,)*3
        actor.rotation_euler=(.8*atan2(v.z,(v.x*v.x+v.y*v.y)**.5),rot[1],atan2(-v.x,v.y))
        for campo in ['location','scale','rotation_euler']:actor.keyframe_insert(data_path=campo,frame=f)
if __name__=='__main__':dibujar()
