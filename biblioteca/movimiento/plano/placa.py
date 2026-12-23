import bpy, math
from .movimiento import CACHE, PLATO
from bpy_extras.object_utils import world_to_camera_view
bpy.ops.wm.open_mainfile(filepath=str(PLATO),load_ui=False)
CACHE.mkdir(parents=True,exist_ok=True)
s=bpy.context.scene
c=s.camera=s.objects['CAM_general']
c.data.lens=53
c.location.x=.05
c.rotation_euler.x=math.pi/2-.055
s.render.engine='CYCLES'
s.cycles.samples=16
s.cycles.max_bounces=4
s.cycles.use_denoising=True
s.render.resolution_x,s.render.resolution_y=2304,1296
s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGBA'
bpy.context.view_layer.update()
for name in ['Entrada','Paso','Freno','Agarre_asa','Apoyo_A','Apoyo_B']:
 o=s.objects[name];print(name,world_to_camera_view(s,c,o.matrix_world.translation))
print(c.location[:],c.rotation_euler[:],c.data.lens,c.data.shift_x,c.data.shift_y, s.view_settings.view_transform, s.view_settings.look,s.view_settings.exposure,flush=True)
def hijo(o):
    return o.parent and o.parent.name=='Maletin'
for o in s.objects:
    if hijo(o):o.hide_render=True
s.render.filepath=str(CACHE/'fondo.png')
bpy.ops.render.render(write_still=True)
s.render.resolution_x,s.render.resolution_y=11520,6480
s.render.use_border=True
s.render.use_crop_to_border=True
s.render.border_min_x=.578125
s.render.border_max_x=.90625
s.render.border_min_y=1-7/10
s.render.border_max_y=1-.3
s.render.filepath=str(CACHE/'mostrador.png')
bpy.ops.render.render(write_still=True)
for o in s.objects:
    if hijo(o):
        o.hide_render=o.name=='Asa'
    elif o.type in ('MESH','CURVE'):
        o.visible_camera=False
s.render.film_transparent=True
s.render.resolution_x,s.render.resolution_y=11520,6480
s.render.use_border=True
s.render.use_crop_to_border=True
s.render.border_min_x=.65
s.render.border_max_x=.80
s.render.border_min_y=.325
s.render.border_max_y=.55
s.cycles.samples=12
s.render.filepath=str(CACHE/'caja.png')
bpy.ops.render.render(write_still=True)
