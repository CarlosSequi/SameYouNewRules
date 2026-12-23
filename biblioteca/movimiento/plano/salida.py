"""Dos encuadres fijos de las mismas poses de Blender, 24 fps sin sonido."""
from .dibujo import CACHE, N, composicion, fondo, raster
from functools import lru_cache
from PIL import Image
import json
from concurrent.futures import ProcessPoolExecutor
import imageio_ffmpeg as ff, subprocess
RES=json.loads((CACHE/'resuelto.json').read_text())
GENERAL=(0,0,1920,1080)
DETALLE=(1220,348,512,288)
def poner(actor,fondo):
    lienzo=fondo.copy()
    lienzo.paste(actor,mask=actor.getchannel('A'))
    return lienzo
@lru_cache(maxsize=2)
def fondo_final(det):
    if not det:return fondo().resize((1920,1080),Image.Resampling.LANCZOS)
    x,y,w,h=DETALLE
    rec=Image.open(CACHE/'mostrador.png').convert('RGB')
    x=(x-1110)*6;y=(y-324)*6
    return rec.crop((x,y,x+w*6,y+h*6)).resize((1280,720),Image.Resampling.LANCZOS)
def renderizar(t):
    f,det=t
    vis=composicion(f,RES[f-1])
    im=fondo_final(det)
    actor=raster(vis,DETALLE if det else GENERAL,4 if det else 1.5)
    actor=actor.resize(im.size,Image.Resampling.LANCZOS)
    plano=poner(actor,im)
    return plano.tobytes()
def salida(det,ex):
    archivo=str(CACHE/('SYNR_02_agarre.mp4' if det else 'SYNR_02.mp4'))
    dim='1280x720' if det else '1920x1080'
    args=[ff.get_ffmpeg_exe(),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',dim,'-r','24','-i','-','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-x264-params','colorprim=bt709:transfer=bt709:colormatrix=bt709','-preset','fast','-threads','4','-crf','14','-movflags','+faststart',archivo]
    fs=range(78,182) if det else range(1,N+1)
    with subprocess.Popen(args,stdin=subprocess.PIPE) as video:
        for i,b in enumerate(ex.map(renderizar,[(f,det) for f in fs]),1):
            video.stdin.write(b)
            if not i%24:print(archivo,i,flush=True)
        video.stdin.close()
        if video.wait():raise RuntimeError('No se pudo codificar el plano')
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=4) as ex:
        for det in [True,False]:salida(det,ex)
