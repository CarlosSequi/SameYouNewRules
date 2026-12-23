"""Desde la raíz, python -m biblioteca.acabado.salida."""
import subprocess as sp
from concurrent.futures import ProcessPoolExecutor
import time
from biblioteca.montaje.plano import cuadro
from biblioteca.sonido.mezcla import BIN, DESTINO, correr, mezcla

def foto(f):
    return cuadro(f).tobytes()
def master():
    DESTINO.mkdir(exist_ok=True,parents=True)
    t0=time.monotonic()
    v=sp.Popen([BIN,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080',
        '-r','24','-i','-','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
        '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264',
        '-x264-params','colorprim=bt709:transfer=bt709:colormatrix=bt709','-crf','13','-threads','4','-preset','fast','-movflags','+faststart',DESTINO/'SYNR_04_imagen.mp4'],stdin=sp.PIPE)
    with ProcessPoolExecutor(max_workers=5) as pool:
        for i,b in enumerate(pool.map(foto,range(1,745)),1):
            v.stdin.write(b)
            if i%24==0:print(i,round(time.monotonic()-t0,1),flush=True)
    v.stdin.close()
    if v.wait():raise ValueError('Codificación incompleta')
def copia():
    correr('-i',DESTINO/'SYNR_04_imagen.mp4','-i',DESTINO/'mezcla.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',DESTINO/'SYNR_04.mp4')
if __name__=='__main__':
    mezcla()
    master()
    copia()
