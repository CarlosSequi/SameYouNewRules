"""Línea de tiempo editable desde los PNG del rodaje o el MP4 de referencia."""
import argparse
import shutil
import bpy
from .guion import PLANOS, TOTAL
from .salida import TOMAS, MEZCLA, BASE, FUENTE, PELICULA


def montaje(referencia):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.name = 'One Little Star • Montaje'
    s.frame_start = 1
    s.frame_end = TOTAL
    s.render.resolution_x = 1920
    s.render.resolution_y = 1080
    s.render.resolution_percentage = 100
    s.render.fps = 24
    s.render.use_sequencer = True
    s.view_settings.view_transform = 'Standard'
    s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGB'
    seq = s.sequence_editor_create()
    carpeta = BASE/'referencia' if referencia else BASE
    carpeta.mkdir(parents=True, exist_ok=True)
    original = carpeta/PELICULA.name
    if referencia:
        shutil.copyfile(FUENTE/PELICULA.name, original)
    for f, hasta in zip(PLANOS, [*list(PLANOS)[1:], TOTAL+1]):
        if referencia:
            corte = seq.strips.new_movie(PLANOS[f], str(original), 2, 1)
            assert corte.frame_duration == TOTAL
            corte.frame_offset_start = f-1
            corte.frame_offset_end = TOTAL+1-hasta
            corte.channel = 2
        else:
            corte = seq.strips.new_image(PLANOS[f], str(TOMAS/f'{f:04d}.png'), 2, f)
            for k in range(f+1, hasta):
                corte.elements.append(f'{k:04d}.png')
            corte.frame_final_duration = hasta-f
        s.timeline_markers.new(PLANOS[f], frame=f)
    audio = seq.strips.new_sound('Mezcla v04 • voces provisionales', str(original if referencia else MEZCLA), 1, 1)
    audio.show_waveform = True
    assert audio.frame_duration >= TOTAL
    audio.frame_final_duration = TOTAL
    s.sync_mode = 'AUDIO_SYNC'
    for area in bpy.context.screen.areas:
        if area.type == 'VIEW_3D':
            area.type = 'SEQUENCE_EDITOR'
            area.spaces.active.view_type = 'SEQUENCER_PREVIEW'
            area.spaces.active.display_mode = 'IMAGE'
    bpy.context.preferences.filepaths.save_version = 0
    s.frame_set(54)
    ruta = carpeta/'Montaje.blend'
    bpy.ops.wm.save_as_mainfile(filepath=str(ruta), compress=True, relative_remap=True)
    bpy.ops.file.make_paths_relative()
    bpy.ops.wm.save_as_mainfile(filepath=str(ruta), compress=True, relative_remap=False)
    bpy.ops.wm.open_mainfile(filepath=str(ruta))
    s = bpy.context.scene
    puntos = sorted((t.frame_final_start, t.frame_final_end) for t in s.sequence_editor.strips if t.channel == 2)
    assert puntos == list(zip(PLANOS, [*list(PLANOS)[1:], TOTAL+1]))
    assert all(r.startswith('//') for r in bpy.utils.blend_paths())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--referencia', action='store_true', help='Cortar sobre el MP4 aprobado')
    montaje(parser.parse_args().referencia)
