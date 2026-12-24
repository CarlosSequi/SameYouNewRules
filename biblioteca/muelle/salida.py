"""Ensambla el ejemplo de cinco segundos con el sonido de referencia."""
from .elenco import CACHE, INICIO, FIN, MUESTRA
from biblioteca.sonido.mezcla import correr


def muestra(tomas, audio, salida):
    correr('-framerate', '24', '-start_number', str(MUESTRA),
           '-i', tomas/'%04d.png', '-i', audio,
           '-af', f'atrim=start_sample={(MUESTRA-INICIO)*2000}:end_sample={(FIN-INICIO+1)*2000},asetpts=PTS-STARTPTS',
           '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
           '-c:v', 'libx264', '-x264-params', 'colorprim=bt709:transfer=bt709:colormatrix=bt709',
           '-crf', '14', '-threads', '5', '-preset', 'fast', '-movflags', '+faststart',
           '-c:a', 'aac', '-b:a', '256k', salida)


if __name__ == "__main__":
    muestra(CACHE/'tomas', CACHE/'Muelle.wav', CACHE/'Muelle.mp4')
