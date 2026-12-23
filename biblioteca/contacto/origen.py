"""Escena física. La raíz original del maletín pasa de A al control IK y después a B."""
import bpy, json, math
from mathutils import Vector
from biblioteca.movimiento.rig import crear
from biblioteca.movimiento.acciones import N, POSES, TRAMOS
from biblioteca.movimiento.plano.movimiento import CACHE, PLATO, poses

def carga(sc,rig):
    def copiar(o,destino,sub=''):
        co=o.constraints.new('COPY_LOCATION')
        co.target=destino
        if sub:co.subtarget=sub
        co.name=destino.name if not sub else sub
        return co
    caja=sc.objects['Maletin']
    mano=bpy.data.objects.new('Asa · centro de la mano',None)
    sc.collection.objects.link(mano)
    mano.empty_display_size=.055
    mano.empty_display_type='SPHERE'
    mano.location=(.080,0,-.010)
    copiar(mano,rig,'IK · Mano.I').use_offset=True
    pivote=bpy.data.objects.new('Base bajo el asa',None)
    sc.collection.objects.link(pivote)
    pivote.parent=mano
    pivote.empty_display_size=.07
    pivote.location.z=-.320
    a=copiar(caja,sc.objects['Apoyo_A'])
    b=copiar(caja,pivote)
    c=copiar(caja,sc.objects['Apoyo_B'])
    for fr,indice in [(1,0),(102,1),(162,2)]:
        for i,control in enumerate((a,b,c)):
            control.influence=float(i==indice)
            control.keyframe_insert('influence',frame=fr)
    for fc in caja.animation_data.action.fcurves:
        for key in fc.keyframe_points:key.interpolation='CONSTANT'
    for f,n in [(95,'Cierra los dedos'),(107,'Sin apoyo'),(159,'Contacto B'),(165,'Suelta')]:
        sc.timeline_markers.new(n,frame=f)
    return caja,mano

def validar(sc,arm,nombres,frames):
    error=0; apoyo=0;deriva=0;contacto=0
    data=[]
    for f,p in enumerate(frames,1):
        sc.frame_set(f)
        out=dict(p)
        for k,b in nombres.items():
            pos=arm.matrix_world@arm.pose.bones[b].head
            error=max(error,(pos-Vector(p[k])).length)
            out[k]=list(pos)
            if k in ('pieD','pieI') and p['ik'+k]:
                apoyo=max(apoyo,(pos-Vector(p[k])).length)
                if f>1 and frames[f-2]['ik'+k]:
                    deriva=max(deriva,(pos-Vector(data[-1][k])).length)
        for k,name in [('asa','Agarre_asa'),('maletin','Maletin')]:
            pos=sc.objects[name].matrix_world.translation.copy()
            error=max(error,(pos-Vector(p[k])).length)
            out[k]=list(pos)
        if 95<=f<=164:
            contacto=max(contacto,(Vector(out['manoI'])+Vector((.080,0,-.010))-Vector(out['asa'])).length)
        if f<=106 or f>=159:
            goal='Apoyo_A' if f<=106 else 'Apoyo_B'
            assert (Vector(out['maletin'])-sc.objects[goal].matrix_world.translation).length<1e-5
        data.append(out)
    print('Error máximo en metros',error,'Apoyo',apoyo,'Deslizamiento',deriva,'Agarre',contacto,flush=True)
    assert max(error,apoyo,deriva,contacto)<.00001
    return data

if __name__=='__main__':
    CACHE.mkdir(parents=True,exist_ok=True)
    bpy.ops.wm.open_mainfile(filepath=str(PLATO),load_ui=False)
    sc=bpy.context.scene
    bpy.context.preferences.filepaths.save_version=0
    sc.render.filepath='//render/f_'
    sc.frame_start=1;sc.frame_end=N;sc.render.fps=24
    cam=sc.camera=sc.objects['CAM_general']
    cam.data.lens=53
    cam.location.x=.05
    cam.rotation_euler.x=math.pi/2-.055
    frames=poses()
    arm,nombres=crear(sc,frames,'02 · Mostrador',POSES,TRAMOS)
    caja,mano=carga(sc,arm)
    res=validar(sc,arm,nombres,frames)
    (CACHE/'resuelto.json').write_text(json.dumps(res))
    (CACHE/'huesos.json').write_text(json.dumps(nombres))
    for f in (95,114,159):
        sc.frame_set(f)
        ctrl=arm.pose.bones['IK · Mano.I']
        old=ctrl.location.copy()
        pt=arm.pose.bones[nombres['manoI']].head.copy()
        ctrl.location+=Vector((-.012,0,.018))
        bpy.context.view_layer.update()
        alcance=arm.pose.bones[nombres['manoI']].head.copy()
        desviacion=(alcance-pt-Vector((-.012,0,.018))).length
        print('Agarre alternativo, -12 mm X +18 mm Z',f,desviacion)
        assert desviacion<.00001
        if f==114:
            assert (caja.matrix_world.translation-Vector(frames[f-1]['maletin'])-Vector((-.012,0,.018))).length<.00001
        ctrl.location=old
        bpy.context.view_layer.update()
    sc.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=str(CACHE/'base.blend'),compress=True)
