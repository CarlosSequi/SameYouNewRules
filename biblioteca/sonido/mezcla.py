"""Recombina los tres papeles sin sintetizar voz ni modificar los WAV fuente."""
from pathlib import Path
import subprocess as sp
import wave
import numpy as np
import imageio_ffmpeg as ff

BIN=ff.get_ffmpeg_exe()
CARPETA=Path(__file__).resolve().parent
DESTINO=Path("cache/04")

def correr(*args):
    sp.run([BIN,'-hide_banner','-loglevel','error','-y',*args],check=True)

def mezclar_voces():
    voz=np.zeros(31*24000,dtype=np.int32)
    for papel in ('narrador','encargada','protagonista'):
        with wave.open(str(CARPETA.parent/'voz'/'audio'/(papel+'.wav')),'rb') as w:
            assert w.getparams()[:4]==(1,2,24000,voz.size)
            voz+=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2')
    with wave.open(str(DESTINO/'voces.wav'),'wb') as w:
        w.setparams((1,2,24000,0,'NONE','NONE'))
        w.writeframes(voz.clip(-32768,32767).astype('<i2').tobytes())

def mezcla():
    DESTINO.mkdir(exist_ok=True,parents=True)
    mezclar_voces()
    for musica,destino in ((True,'mezcla.wav'),(False,'sin_musica.wav')):
        args=['-i',DESTINO/'voces.wav','-i',CARPETA/'audio/efectos.wav']
        if musica:args.extend(['-i',CARPETA/'audio/musica.wav'])
        cadena='[0]aresample=48000,pan=stereo|c0=c0|c1=c0,highpass=f=67,volume=0.93[v];[1]volume=1.28[e];'
        cadena+=('[2]volume=0.93[m];[v][e][m]amix=inputs=3' if musica else '[v][e]amix=inputs=2')
        cadena+=':normalize=0,alimiter=limit=0.865:attack=4:release=60:level=0:latency=1,afade=t=in:st=0:d=0.08,afade=t=out:st=30.68:d=0.32'
        correr(*args,'-filter_complex',cadena,'-c:a','pcm_s16le',DESTINO/destino)
