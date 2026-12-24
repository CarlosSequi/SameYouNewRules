"""Mezcla las cinco pistas conservadas y monta los fotogramas de las cámaras."""
from pathlib import Path
import argparse
import shutil
import subprocess as sp
import wave
import numpy as np
from PIL import Image
from biblioteca.sonido.mezcla import BIN, correr
from .dibujos import BASE, TOMAS
from .guion import PLANOS, TOTAL

FUENTE = Path(__file__).resolve().parent
PELICULA = BASE/'SYNR_05_v04_One_Little_Star.mp4'
MEZCLA = BASE/'One_Little_Star.wav'
GIRO = range(818, 878)


def audio():
    BASE.mkdir(parents=True, exist_ok=True)
    actores = FUENTE.parent/'personajes05/audio'
    pistas = FUENTE/'audio'
    archivos = [pistas/'narrador.wav', actores/'hermana.wav', actores/'protagonista.wav',
                pistas/'efectos.wav', pistas/'musica.wav']
    # En F160 pasamos de la radio al sonido directo.
    filtros = ('[0]aresample=48000,highpass=f=68,pan=stereo|c0=c0|c1=c0[n];'
               r'[1]aresample=48000,highpass=f=485:enable=lt(t\,6.65),lowpass=f=3040:enable=lt(t\,6.65),volume=1.09,pan=stereo|c0=c0|c1=c0[h];'
               '[2]aresample=48000,highpass=f=88,volume=1.09,pan=stereo|c0=c0|c1=c0[p];'
               '[n][h][p][3][4]amix=inputs=5:normalize=0,alimiter=limit=0.85:attack=4:release=60:level=0:latency=1')
    args = [arg for pista in archivos for arg in ('-i', pista)]
    correr(*args, '-filter_complex', filtros, '-c:a', 'pcm_s16le', MEZCLA)
    with wave.open(str(MEZCLA), 'rb') as w:
        assert w.getparams()[:4] == (2, 2, 48000, TOTAL*2000)
        pcm = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype('int32')
    # La v04 cambió solo los impactos tras limitar la mezcla, sin los fundidos
    # de la muestra corta de carrera. Cada fotograma ocupa 2.000 pares estéreo.
    with wave.open(str(pistas/'ajuste_pasos.wav'), 'rb') as w:
        assert w.getparams()[:4] == (2, 2, 48000, 89*2000)
        pcm[220*4000:309*4000] += np.frombuffer(w.readframes(w.getnframes()), '<i2')
    assert abs(pcm).max() < 32768
    with wave.open(str(MEZCLA), 'wb') as w:
        w.setparams((2, 2, 48000, 0, 'NONE', ''))
        w.writeframes(pcm.astype('<i2').tobytes())


def integrar():
    TOMAS.mkdir(exist_ok=True, parents=True)
    for directorio, a, b, resta in [('carrera', 221, 309, 220), ('muelle', 511, 764, 421)]:
        for f in range(a, b+1):
            origen = BASE.parent/directorio/'tomas'/f'{f-resta:04d}.png'
            shutil.copyfile(origen, TOMAS/f'{f:04d}.png')


def montar(fotogramas, destino):
    inicio = fotogramas.start
    for f in fotogramas:
        if not (TOMAS/f'{f:04d}.png').is_file():
            raise FileNotFoundError(f'Falta el fotograma de cámara F{f:03d}')
    claves = ','.join(str((f-inicio)/24) for f in PLANOS if f in fotogramas)
    correr('-framerate', '24', '-start_number', str(inicio), '-i', TOMAS/'%04d.png',
           '-ss', str((inicio-1)/24), '-i', MEZCLA, '-t', str(len(fotogramas)/24),
           '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
           '-c:v', 'libx264', '-x264-params', 'colorprim=bt709:transfer=bt709:colormatrix=bt709',
           '-force_key_frames', claves, '-crf', '15', '-threads', '5', '-preset', 'fast',
           '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '256k', destino)


def comparacion():
    anterior=Path('biblioteca/acabado/SYNR_04.mp4')
    hoja=Image.new('RGB',(1928,1088),'#221a3e')
    for columna,(video,fotogramas) in enumerate([(anterior,(321,163)),(PELICULA,(54,191))]):
        for fila,f in enumerate(fotogramas):
            datos=sp.check_output([BIN,'-v','error','-ss',str((f-1)/24),'-i',video,'-map','0:v','-frames:v','1',
                 '-vf','scale=960:540:flags=lanczos','-f','rawvideo','-pix_fmt','rgb24','-'])
            hoja.paste(Image.frombytes('RGB',(960,540),datos),(968*columna,548*fila))
    hoja.save(BASE/'Comparacion_04_05.png')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('modo', choices=['audio', 'giro', 'completo'])
    modo = parser.parse_args().modo
    audio()
    if modo == 'giro':
        montar(GIRO, BASE/'Giro.mp4')
    if modo == 'completo':
        integrar()
        montar(range(1, TOTAL+1), PELICULA)
        comparacion()
