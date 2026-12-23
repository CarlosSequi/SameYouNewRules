"""La consigna · montaje dirigido a 24 fps, sin sonido."""
from .escena import cuadro
from .camara import N, FPS
import subprocess as sp
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import imageio_ffmpeg as ff
import time

DESTINO = Path("cache/03/SYNR_03_dirigida.mp4")
BIN=ff.get_ffmpeg_exe()

def imagen(f):
    return cuadro(f).tobytes()

def codificar(nombre):
    return sp.Popen([BIN,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080',
             '-r',str(FPS),'-i','-','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
             '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264',
             '-crf','14','-threads','4','-preset','fast','-movflags','+faststart',nombre],stdin=sp.PIPE)
def toma():
    DESTINO.parent.mkdir(parents=True,exist_ok=True)
    t0=time.monotonic()
    with codificar(DESTINO) as video, ProcessPoolExecutor(max_workers=5) as pool:
        for i,b in enumerate(pool.map(imagen,range(1,N+1)),1):
            video.stdin.write(b)
            if i%24==0:print(i,round(time.monotonic()-t0,1),flush=True)
        video.stdin.close()
        if video.wait():raise RuntimeError('No se pudo codificar el plano')

if __name__=='__main__':toma()
