"""Retratos y prueba de interpretación en fondo neutro. Sin decorado ni objetos."""
from pathlib import Path
import subprocess as sp
import wave

from PIL import Image
from biblioteca.identidad.dibujo import raster
from biblioteca.sonido.mezcla import BIN, correr
from .figuras import heroe, local, voz
from .guion import H, P, REPLICAS
from .hermana import hermana

ORIGEN = Path(__file__).parent
SALIDA = Path('cache/personajes05')
FONDO = '#eceaf9'
FPS = 24
TRAMOS = ((140, 219, H), (511, 619, P), (879, 957, H))


def retrato(papel, f, formato):
    ancho, alto = formato
    if papel == H:
        figura = hermana(f, voz(f))
        x, y, h = 47, -703, 564
    else:
        figura = heroe(f)[0] if papel == P else local(papel, f, 1 if papel in (0, 1) else -1)[0]
        x, y, h = 0, -361, 762
    w = h * ancho / alto
    capa = raster(figura, (x-w/2, y, w, h), zoom=alto*1.25/h)
    capa = capa.resize(formato, Image.Resampling.LANCZOS)
    plano = Image.new('RGB', formato, FONDO)
    plano.paste(capa, mask=capa)
    return plano


def lamina():
    ancho, alto, borde = 680, 600, 8
    fila = ((P, 559), (H, 191), (1, 635), (0, 653), (3, 560), (2, 702))
    hoja = Image.new('RGB', (3*ancho+2*borde, 2*alto+borde), 'white')
    for i, (papel, f) in enumerate(fila):
        hoja.paste(retrato(papel, f, (ancho, alto)), ((i%3)*(ancho+borde), (i//3)*(alto+borde)))
    return hoja


def dialogo():
    """Copiar los intervalos de las dos voces tal cual, con sus pausas."""
    for inicio, fin, rol, texto in REPLICAS:
        assert any(p == rol and a <= inicio and b >= fin for a, b, p in TRAMOS), texto
    with wave.open(str(SALIDA/'dialogo.wav'), 'wb') as pista:
        pista.setparams((1, 2, 24000, 0, 'NONE', ''))
        for a, b, rol in TRAMOS:
            with wave.open(str(ORIGEN/'audio'/(rol+'.wav')), 'rb') as fuente:
                assert fuente.getparams()[:4] == (1, 2, 24000, 1056000)
                fuente.setpos((a-1)*1000)
                pista.writeframes(fuente.readframes((b-a+1)*1000))


def muestra():
    SALIDA.mkdir(parents=True, exist_ok=True)
    lamina().save(SALIDA/'Reparto.png')
    dialogo()
    ancho, alto = 1280, 720
    orden = [BIN, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
             '-s', f'{ancho}x{alto}', '-r', str(FPS), '-i', '-', '-an',
             '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
             '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-threads', '4',
             '-x264-params', 'colorprim=bt709:transfer=bt709:colormatrix=bt709',
             SALIDA/'imagen.mp4']
    with sp.Popen(orden, stdin=sp.PIPE) as video:
        for a, b, rol in TRAMOS:
            for f in range(a, b+1):
                video.stdin.write(retrato(rol, f, (ancho, alto)).tobytes())
    if video.returncode:
        raise sp.CalledProcessError(video.returncode, orden)
    correr('-i', SALIDA/'imagen.mp4', '-i', SALIDA/'dialogo.wav', '-c:v', 'copy',
           '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', SALIDA/'Dialogo.mp4')


if __name__ == '__main__':
    muestra()
