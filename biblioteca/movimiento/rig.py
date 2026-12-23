"""Rig de la prueba 02. La animación queda guardada en datos nativos de Blender.

La influencia de «Contacto» en cada codo o rodilla alterna IK (1) y FK (0).
En IK, desplaza la mano o el pie y usa su polo para orientar la flexión.
En FK, gira la cadena desde el hombro o la cadera.
"""
from collections import defaultdict
from math import pi
import bpy
from mathutils import Matrix, Vector, Quaternion

CADENAS = (('hombro', 'codo', 'mano'), ('cadera', 'rodilla', 'pie'))
X, Y, Z = Vector((1,0,0)), Vector((0,1,0)), Vector((0,0,1))
ABAJO = Quaternion(X, -pi/2)


def _orientacion(delta, normal):
    """Eje Y a lo largo del hueso, eje X hacia el polo, sin girar la bisagra."""
    y = delta.normalized()
    x = y.cross(normal).normalized()
    return Matrix((x, y, x.cross(y))).transposed().to_quaternion()


def _accion(nombre, canales, inicio, fin, datos=False):
    a = bpy.data.actions.new(nombre)
    a.use_fake_user = True
    for (ruta, grupo, discreto), valores in canales.items():
        valores = valores[inicio-1:fin]
        for j, v in enumerate(zip(*valores)):
            # Basta con una clave si toda la sección mantiene el mismo valor.
            indices = [0] if min(v)==max(v) else range(len(v))
            fc = a.fcurves.new(ruta, index=j, action_group=grupo)
            fc.keyframe_points.add(len(indices))
            fc.keyframe_points.foreach_set('co', [t for i in indices for t in (i+1, v[i])])
            for k in fc.keyframe_points:
                k.interpolation = 'CONSTANT' if discreto else 'LINEAR'
            fc.update()
    if datos:
        a.asset_mark()
        a.asset_data.author = 'Same You, New Rules'
        a.asset_data.description = f'{nombre} · {inicio:03}–{fin:03}'
        a.asset_data.tags.new('Poses' if inicio==fin else 'Acciones')
    return a


def crear(sc, frames, titulo='Movimiento', poses=(), tramos=()):
    """Recibe una postura por fotograma y devuelve la armadura y sus puntos de dibujo."""
    sc.frame_set(1)
    if bpy.context.object and bpy.context.object.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    bpy.ops.object.select_all(action='DESELECT')
    datos = bpy.data.armatures.new('SYNR · Controles de movimiento')
    obj = bpy.data.objects.new('SYNR · Protagonista', datos)
    sc.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    obj.show_in_front = True
    datos.display_type = 'BBONE'
    grupos = {k: datos.collections.new(k) for k in ('Cuerpo','IK · Apoyos','Polos','FK · Articulaciones','Extremos')}
    nombres = {}
    largos = {}
    tonos = {}
    bpy.ops.object.mode_set(mode='EDIT')

    def hueso(nombre, origen, largo, grupo, tono, padre=None, unido=False):
        b=datos.edit_bones.new(nombre)
        b.head=origen
        b.tail=Vector(origen) + (Vector((0,0,-largo)) if grupo=='FK · Articulaciones' else Y*largo)
        b.roll=0
        b.use_deform=False
        b.bbone_x=b.bbone_z=.013 if grupo=='FK · Articulaciones' else .023
        if padre:
            b.parent=datos.edit_bones[padre]
            b.inherit_scale='NONE'
            b.use_connect=unido
        grupos[grupo].assign(b)
        tonos[nombre]=tono
        return nombre

    # Los pies y las manos en IK quedan independientes de la trayectoria.
    nombres['raiz']=hueso('Trayectoria', (0,0,0), .28, 'Cuerpo','THEME04')
    nombres['pelvis']=hueso('Pelvis', (0,0,.68), .18, 'Cuerpo','THEME04', nombres['raiz'])
    nombres['torso']=hueso('Torso', (0,0,1.05), .20, 'Cuerpo','THEME04', nombres['pelvis'])
    nombres['cabeza']=hueso('Cabeza', (0,0,1.55), .18, 'Cuerpo','THEME04', nombres['torso'])
    miembros=[]
    for lado, signo in [('D',-1),('I',1)]:
        for a,b,c in CADENAS:
            A,B,C=[k+lado for k in (a,b,c)]
            es_pie=c=='pie'
            padre='pelvis' if es_pie else 'torso'
            pos=Vector((signo*(.13 if es_pie else .24),0,.68 if es_pie else 1.05))
            meta='IK · '+c.capitalize()+'.'+lado
            polo='Polo · '+b.capitalize()+'.'+lado
            for k,siguiente,inicio,unido in ((A,B,a,False),(B,C,b,True)):
                superior=nombres[A if unido else padre]
                longitudes=[(Vector(p[siguiente])-Vector(p[k])).length for p in frames]
                largo=sum(longitudes)/len(longitudes)
                largos[k]=largo
                nombres[k]=hueso('FK · '+inicio.capitalize()+'.'+lado, pos,largo,'FK · Articulaciones',
                                 'THEME06' if lado=='D' else 'THEME03',superior,unido)
                pos=pos-Z*largo
            nombres[C]=hueso(c.capitalize()+'.'+lado,pos,.052,'Extremos','THEME13',nombres[B],True)
            hueso(meta,pos,.14,'IK · Apoyos','THEME09')
            hueso(polo,pos+Vector((0,-.35 if es_pie else .35,.19)),.123,'Polos','THEME02',nombres[padre])
            miembros.append((A,B,C,meta,polo,padre))

    bpy.ops.object.mode_set(mode='OBJECT')
    pb=obj.pose.bones
    for nombre,tono in tonos.items():
        datos.bones[nombre].color.palette=tono
        pb[nombre].rotation_mode='QUATERNION'
    grupos['Extremos'].is_visible=False
    for A,B,C,meta,polo,padre in miembros:
        ik=pb[nombres[B]].constraints.new('IK')
        ik.name='Contacto · '+C
        ik.target=ik.pole_target=obj
        ik.subtarget=meta
        ik.pole_subtarget=polo
        ik.chain_count=2
        ik.iterations=150
        ik.use_stretch=False
        ik.pole_angle=0
        pb[meta].lock_rotation=(True,True,True)
        pb[polo].lock_rotation=(True,True,True)

    canales=defaultdict(list)
    origen={k:b.head_local.copy() for k,b in datos.bones.items()}
    def clave(k,prop,dato):
        ruta=pb[k].path_from_id(prop)
        valores=canales[(ruta,k,False)]
        if prop=='rotation_quaternion' and valores and dato.dot(Quaternion(valores[-1]))<0:
            dato=-dato
        valores.append(tuple(dato))

    normales={}
    for p in frames:
        pt={k:Vector(p[k]) for k in nombres}
        # La pelvis se traslada con la raíz. El torso admite inclinación y arrastra
        # los hombros y la cabeza, sin sacar los pies de sus apoyos.
        qtorso=_orientacion(pt['cabeza']-pt['torso'],Y)
        def local(nombre,pos,padre=None):
            if padre is None: return pos-origen[nombre]
            delta=pos-pt[padre]
            if padre=='torso': delta=qtorso.inverted()@delta
            return delta-(origen[nombre]-origen[nombres[padre]])
        for k,r in zip(('raiz','pelvis','torso','cabeza'),(None,'raiz','pelvis','torso')):
            clave(nombres[k],'location',local(nombres[k],pt[k],r))
        clave(nombres['torso'],'rotation_quaternion',qtorso)
        clave(nombres['cabeza'],'rotation_quaternion',qtorso.inverted())
        for A,B,C,meta,polo,padre in miembros:
            u,v=pt[B]-pt[A],pt[C]-pt[B]
            n=u.cross(v)
            if n.length<1e-7:
                n=normales.get(C, u.cross(X if abs(u.normalized().x)<.95 else Z))
            n.normalize()
            normales[C]=n
            direccion=(u+v).normalized()
            control=pt[B]+direccion.cross(n)*.32
            q1,q2=_orientacion(u,n),_orientacion(v,n)
            rot=qtorso if padre=='torso' else Quaternion()
            clave(nombres[A],'location',ABAJO.inverted()@local(nombres[A],pt[A],padre))
            clave(nombres[A],'rotation_quaternion',ABAJO.inverted()@rot.inverted()@q1)
            clave(nombres[B],'rotation_quaternion',q1.inverted()@q2)
            clave(nombres[C],'rotation_quaternion',ABAJO@q2.inverted())
            clave(nombres[A],'scale',(1,u.length/largos[A],1))
            clave(nombres[B],'scale',(1,v.length/largos[B],1))
            clave(meta,'location',local(meta,pt[C]))
            clave(polo,'location',local(polo,control,padre))
            ik=pb[nombres[B]].constraints[0]
            canales[(ik.path_from_id('influence'),meta,True)].append((float(p['ik'+C]),))

    principal=_accion(titulo,canales,1,len(frames))
    obj.animation_data_create().action=principal
    for f,pose in poses:
        if f<=len(frames):
            _accion('Pose · '+pose,canales,f,f,True)
            principal.pose_markers.new(pose).frame=f
    for i,(a,b,accion) in enumerate(tramos,1):
        if b<=len(frames):
            _accion(f'{i:02} · '+accion,canales,a,b,True)
            sc.timeline_markers.new(accion,frame=a)
    sc.frame_set(1)
    return obj,nombres
