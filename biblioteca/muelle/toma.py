"""Genera el plató 3D y sus actores 2D desde las fuentes de biblioteca."""
import bpy
import sys
import shutil
from pathlib import Path
from . import muelle, pueblo, noche, actores, luz
from .elenco import CACHE, DEST, INICIO, FIN, MUESTRA, NOMBRES

def grupo(s,nombre,func):
    anterior=bpy.context.view_layer.active_layer_collection
    col=bpy.data.collections.new(nombre);s.collection.children.link(col)
    bpy.context.view_layer.active_layer_collection=bpy.context.view_layer.layer_collection.children[col.name]
    data=func()
    bpy.context.view_layer.active_layer_collection=anterior
    return data
def montar(ancho=1920,muestras=10):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    s.name='One Little Star • El muelle'
    s.render.engine='BLENDER_EEVEE_NEXT'
    s.eevee.shadow_pool_size="1024"
    s.eevee.taa_render_samples=muestras
    s.render.resolution_x=ancho;s.render.resolution_y=ancho*9//16;s.render.resolution_percentage=100
    s.render.fps=24;s.frame_start=INICIO;s.frame_end=FIN
    s.render.use_persistent_data=True
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.compression=11
    s.view_settings.view_transform='Standard'
    grupo(s,'01 • Muelle',muelle.construir)
    grupo(s,'02 • Caseta y puerto',pueblo.construir)
    grupo(s,'03 • Noche y agua',lambda:noche.paisaje(s))
    poses=grupo(s,'04 • Cámara',lambda:actores.trayectoria(s))
    reparto=grupo(s,'05 • Reparto dibujado',lambda:actores.reparto(poses))
    grupo(s,'06 • Constelación',lambda:luz.construir(reparto))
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
    s.frame_set(INICIO)
    return s

def guardar(s):
    # La mezcla y los dibujos se transportan junto al proyecto.
    destino=CACHE/'Muelle.blend'
    mezcla=CACHE/'Muelle.wav'
    shutil.copyfile(Path(__file__).with_name('Muelle.wav'),mezcla)
    seq=s.sequence_editor_create()
    seq.strips.new_sound('Sonido de referencia',str(mezcla),1,INICIO)
    s.render.use_sequencer=False
    s.sync_mode='AUDIO_SYNC'
    s.render.filepath=str(CACHE/'tomas')+'/'
    s.frame_set(MUESTRA)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                area.spaces.active.region_3d.view_perspective='CAMERA'
                area.spaces.active.overlay.show_overlays=False
                area.spaces.active.shading.color_type='TEXTURE'
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(destino),compress=True,relative_remap=True)
    s.render.filepath='//tomas/'
    bpy.ops.file.make_paths_relative()
    bpy.ops.wm.save_as_mainfile(filepath=str(destino),compress=True,relative_remap=False)


if __name__=='__main__':
    cuadros=[int(n) for n in sys.argv[1:]] or range(MUESTRA,FIN+1)
    if not all(INICIO<=t<=FIN for t in cuadros):
        raise SystemExit(f'Fotogramas válidos de {INICIO} a {FIN}.')
    if not all((DEST/f'{nombre}_0001.png').exists() for nombre in NOMBRES):
        raise SystemExit('Ejecuta antes python -m biblioteca.muelle.elenco')
    (CACHE/'tomas').mkdir(exist_ok=True)
    escena=montar()
    guardar(escena)
    for t in cuadros:
        escena.frame_set(t)
        escena.render.filepath=str(CACHE/'tomas'/f'{t:04d}.png')
        bpy.ops.render.render(write_still=True)
