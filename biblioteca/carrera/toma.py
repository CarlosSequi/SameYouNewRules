"""Llegada al muelle. Las siete láminas se dibujan para la cámara del plano."""
import argparse
import json
from math import atan2, dist, hypot
from pathlib import Path
import shutil
import bpy
from mathutils import Vector

from biblioteca.muelle import muelle, pueblo, noche
from biblioteca.muelle.actores import LOCAL, camara, material_celda, sombra
from biblioteca.muelle.arte import malla, obj
from biblioteca.muelle.elenco import BOX, NOMBRES, ZOOM
from biblioteca.muelle.toma import grupo
from biblioteca.personajes05.figuras import local, g
from biblioteca.identidad.dibujo import render
from biblioteca.sonido.mezcla import correr
from .pisada import BASE, CEL, U, N, PIERNA, FONDO, celdas, paso

TOMAS = BASE / 'tomas'
RANGO = range(1, N+1)


def trayectoria(s):
    cam = obj('Cámara • One Little Star', bpy.data.cameras.new('Óptica • puerta 36 mm'))
    s.camera = cam
    d = cam.data
    d.clip_end = 245
    d.sensor_width = 36
    d.dof.use_dof = True
    d.dof.aperture_blades = 7
    poses = []
    for t in RANGO:
        cx, cy, cz, x, y, z, lente, dia = camara(220 + t)
        cam.location = (cx, cy, cz)
        cam.rotation_euler = (Vector((x, y, z))-cam.location).to_track_quat('-Z', 'Y').to_euler()
        d.lens = lente
        d.dof.aperture_fstop = dia*.46
        poses.append((cx, cy, cz))
        for a, k in [(cam, 'location'), (cam, 'rotation_euler'), (d, 'lens'), (d.dof, 'aperture_fstop')]:
            a.keyframe_insert(data_path=k, frame=t)
    s.timeline_markers.new('Llegada', frame=1)
    return poses


def lamina(nombre, caja, escala, sufijo=''):
    x, y, w, h = caja
    puntos = [(ix*escala, 0, -iy*escala) for ix, iy in [(x, y+h), (x+w, y+h), (x+w, y), (x, y)]]
    mat = material_celda(nombre+sufijo, CEL/f'{nombre}_0001.png')
    for n in mat.node_tree.nodes:
        if n.type == 'TEX_IMAGE':
            n.image_user.frame_duration = N
            n.image_user.frame_start = 1
    papel = malla(nombre+(' • lámina' if sufijo else ''), puntos, [(0, 1, 2, 3)], mat)
    uv = papel.uv_layers.new()
    for i, k in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
        uv.data[i].uv = k
    return obj(nombre, papel)


def vecinos(poses):
    material = sombra()
    for j, (x, y, alto) in enumerate(LOCAL):
        nombre = NOMBRES[j]
        dx, dy = .34*alto, .205*alto
        contacto = obj(nombre+' • sombra', malla('Contacto', [(-dx, -dy, 0), (dx, -dy, 0),
                       (dx, dy, 0), (-dx, dy, 0)], [(0, 1, 2, 3)], material))
        if j == 0:
            continue  # La sombra central se anima con la pelvis.
        for t in RANGO:
            figura = local(j-1, 220+t, 1 if j <= 2 else -1)[0]
            png = render(g(figura, 0, -818), BOX, ZOOM[j])
            (CEL/f'{nombre}_{t:04d}.png').write_bytes(png)
        actor = lamina(nombre, BOX, alto/1118., ' • dibujo')
        actor.location = (x, y, .004)
        contacto.location = (x, y, .005)
        for t, (cx, cy, _) in enumerate(poses, 1):
            for o in (actor, contacto):
                o.rotation_euler.z = atan2(cx-x, y-cy)
                o.keyframe_insert(data_path='rotation_euler', frame=t)


def preparar():
    TOMAS.mkdir(parents=True, exist_ok=True)
    CEL.mkdir(exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.name = 'One Little Star • El muelle'
    s.render.engine = 'BLENDER_EEVEE_NEXT'
    s.eevee.shadow_pool_size = '1024'
    s.eevee.taa_render_samples = 10
    s.render.resolution_x = 1920
    s.render.resolution_y = 1080
    s.render.resolution_percentage = 100
    s.render.fps = 24
    s.frame_start = 1
    s.frame_end = N
    s.render.use_persistent_data = True
    s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGB'
    s.render.image_settings.compression = 11
    s.view_settings.view_transform = 'Standard'
    grupo(s, '01 • Muelle', muelle.construir)
    grupo(s, '02 • Caseta y puerto', pueblo.construir)
    grupo(s, '03 • Noche y agua', lambda: noche.paisaje(s))
    poses = grupo(s, '04 • Cámara', lambda: trayectoria(s))
    s.use_nodes = True
    nd = s.node_tree.nodes
    nd.clear()
    link = s.node_tree.links.new
    renderizado = nd.new('CompositorNodeRLayers')
    fog = nd.new('CompositorNodeGlare')
    fog.glare_type = 'FOG_GLOW'
    fog.quality = 'MEDIUM'
    for name, value in [('Threshold', 1.18), ('Size', .70), ('Strength', .71), ('Smoothness', .15)]:
        fog.inputs[name].default_value = value
    fin = nd.new('CompositorNodeComposite')
    link(renderizado.outputs[0], fog.inputs[0])
    link(fog.outputs[0], fin.inputs[0])
    renderizado.location = (-600, 0)
    fog.location = (-270, 0)
    fin.location = (60, 0)
    s.render.compositor_device = 'GPU'
    shutil.copyfile(Path(__file__).with_name('Carrera.wav'), BASE/'Carrera.wav')
    seq = s.sequence_editor_create()
    seq.strips.new_sound('Llegada', str(BASE/'Carrera.wav'), 1, 1)
    s.render.use_sequencer = False
    s.sync_mode = 'AUDIO_SYNC'
    grupo(s, '05 • Reparto dibujado', lambda: carrera(s, poses))
    return s


def carrera(s, poses):
    vecinos(poses)
    # La precisión de la cámara ya animada determina la proyección de rodilla y cadera.
    datos = []
    for t in RANGO:
        s.frame_set(t)
        datos.append(celdas(t, tuple(s.camera.location)))
    (BASE/'marcas.json').write_text(json.dumps(datos))
    pecho = lamina('Pecho', FONDO, U)
    piernas = [lamina(f'Pie{j}', PIERNA, U) for j in range(2)]
    sombra=bpy.data.objects['SYNR • sombra']
    sombra.animation_data_clear()
    sombra.scale=(.78,.72,1)
    sombra.rotation_euler.z=0
    sombras=[]
    for j in range(2):
        o=sombra.copy();o.name=f'Apoyo {j}'
        bpy.context.collection.objects.link(o);sombras.append(o)
    for t,d in enumerate(datos,1):
        s.frame_set(t)
        cx,cy,_=s.camera.location
        x,y,_=d['torso']
        s.camera.data.dof.focus_distance=max(3.1,hypot(cx-x,cy-y))
        s.camera.data.dof.keyframe_insert(data_path='focus_distance',frame=t)
        pecho.location=d['torso']
        pecho.scale=(d['k'],)*3
        pecho.rotation_euler.z=d['giro']
        sombra.location=(*d['pos'][:2],.004)
        for j,p in enumerate(d['partes']):
            x,y,z=p['xyz']
            piernas[j].location=(x,y,z)
            sombras[j].location=(x,y,.006)
            k=max(.001,1-paso(z,.01,.14))
            sombras[j].scale=(.24*k,.26*k,1)
        for obj in [pecho,sombra,*piernas,*sombras]:
            obj.keyframe_insert(data_path='location',frame=t)
        for obj in [pecho,*sombras]:
            obj.keyframe_insert(data_path='scale',frame=t)
        pecho.keyframe_insert(data_path='rotation_euler',frame=t)
    for obj in [pecho,sombra,*piernas,*sombras]:
        for curva in obj.animation_data.action.fcurves:
            for clave in curva.keyframe_points:clave.interpolation='LINEAR'
    marcas={};error=0
    for t,d in enumerate(datos,1):
        s.frame_set(t)
        for j,p in enumerate(d['partes']):
            if p['apoyo'] is None:continue
            suelo=tuple(piernas[j].matrix_world.translation)
            base=marcas.setdefault((j,p['apoyo']),suelo)
            error=max(error,dist(base,suelo))
    print(len(marcas),'apoyos, desplazamiento máximo (m)',error)
    assert error<1e-5


def guardar(s):
    s.frame_set(1)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                area.spaces.active.region_3d.view_perspective = 'CAMERA'
                area.spaces.active.overlay.show_overlays = False
                area.spaces.active.shading.color_type = 'TEXTURE'
    s.render.filepath=str(TOMAS)+'/'
    bpy.data.orphans_purge(do_recursive=True)
    destino=BASE/'Carrera.blend'
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(destino),compress=True,relative_remap=True)
    s.render.filepath='//tomas/'
    bpy.ops.file.make_paths_relative()
    bpy.ops.wm.save_as_mainfile(filepath=str(destino),compress=True,relative_remap=False)

def entregar():
    correr('-framerate','24','-start_number','1','-i',TOMAS/'%04d.png','-i',BASE/'Carrera.wav',
        '-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
        '-c:v','libx264','-x264-params','colorprim=bt709:transfer=bt709:colormatrix=bt709',
        '-crf','14','-threads','5','-preset','fast','-movflags','+faststart',
        '-c:a','aac','-b:a','256k',BASE/'SYNR_05_v03_carrera.mp4')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cuadros', type=int, nargs='*', choices=None)
    parser.add_argument('--solo-escena', action='store_true')
    args = parser.parse_args()
    if any(t not in RANGO for t in args.cuadros):
        parser.error(f'Fotogramas válidos de 1 a {N}.')
    s = preparar()
    guardar(s)
    if not args.solo_escena:
        for t in args.cuadros or RANGO:
            s.frame_set(t)
            s.render.filepath = str(TOMAS/f'{t:04d}.png')
            bpy.ops.render.render(write_still=True)
        if not args.cuadros:
            entregar()
