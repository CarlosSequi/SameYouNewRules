"""Acabado vectorial usando la proyección ortográfica de Blender."""
from celdas import *
import subprocess, imageio_ffmpeg
from concurrent.futures import ProcessPoolExecutor

camara=json.loads((CACHE/'camara.json').read_text())
fuentes=Path('dibujos')
fuentes.mkdir(exist_ok=True)
claves=[1,25,54,69,105]
def vector(f):
    dibujos=camara[f-1]
    return ''.join(f'<g id="{n.replace(" ","_")}">\n{group(d,*dibujos[n])}\n</g>\n' for n,d,_,_ in pantalla(f))
def fotograma(f):
    s=vector(f)
    if f in claves:
        (fuentes/f'pose-{f:03d}.svg').write_text(svg(s))
    im=raster(s,zoom=2).convert('RGB').resize((1920,1080),Image.Resampling.LANCZOS)
    if f in claves:im.save(CACHE/f'f{f}.png')
    return im.tobytes()
def producir():
    args=[imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-x264-params','colorprim=bt709:transfer=bt709:colormatrix=bt709','-preset','medium','-crf','14','-movflags','+faststart','SYNR_01.mp4']
    with subprocess.Popen(args,stdin=subprocess.PIPE) as video,ProcessPoolExecutor(max_workers=5) as pool:
        for i,b in enumerate(pool.map(fotograma,range(1,TOTAL+1)),1):
            video.stdin.write(b)
            if i%24==0:print(i,flush=True)
        video.stdin.close()
        if video.wait():raise RuntimeError('No se pudo codificar el plano')
    for j,n in enumerate(('frente','tres-cuartos','perfil-provisional')):
        (fuentes/(n+'.svg')).write_text(svg(modelo(j),(-365,-318,698,1150)))
if __name__=='__main__':producir()
