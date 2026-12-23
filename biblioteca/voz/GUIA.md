# Voz y sincronización · 04 v01

## Efecto
En [el intercambio](../acabado/SYNR_04.mp4#t=11,18) el protagonista pasa de la sorpresa a defenderse. Contesta con un «I know!» breve y sigue hablando mientras vuelve al mostrador.

## Mantener
Conserva el ritmo de las réplicas y la reacción de quien escucha. En F294 la encargada cierra los labios para la «b» de «bag» y baja la mirada al maletín. La mandíbula acompaña la apertura de la boca.

## Libertad
La aprobación cubre la interpretación con voces provisionales. La elección de timbres sigue abierta. Ajusta las pausas, la mirada y los cierres a cada toma nueva.

## Uso
Las pistas de [narrador](audio/narrador.wav), [encargada](audio/encargada.wav) y [protagonista](audio/protagonista.wav) incluyen los silencios desde F001. Se sintetizaron en local con Kokoro-ONNX 0.4.9, modelo y banco v1.0, según el [guion](../historia/guion.py).

En [bocas.py](bocas.py), `POSES` define las formas y `FRASES` fija sus tiempos e intensidad. A 24 kHz y 24 fps, F001 empieza en la muestra 0 y cada fotograma ocupa 1000 muestras. Desde la raíz, `python -m biblioteca.acabado.salida` usa las pistas guardadas y las [versiones de la 03](../camara/GUIA.md#uso).

## Comprobación
Escucha [«my bell»](../acabado/SYNR_04.mp4#t=26,28) a 1×. Avanza fotograma a fotograma para distinguir dos cierres, en F654–655 y F659–660, con una vocal entre ambos.
