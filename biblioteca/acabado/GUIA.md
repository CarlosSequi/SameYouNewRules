# Acabado · 04 v01

## Efecto
En [Lost and Found](SYNR_04.mp4) puedes seguir el recorrido de cada objeto desde el mostrador hasta el guante, incluso al reducir la imagen.

## Mantener
El fondo conserva la luz de la [consigna](../entornos/GUIA.md) y pierde detalle al cerrar el encuadre. En [el vuelo del maletín](SYNR_04.mp4#t=9.5,10.7) la estela deja visible el asa. Los destellos se apagan tras el contacto de F241.

## Libertad
Ajusta el desenfoque al ancho del plano. El arco, la estela y los pulsos corresponden al regreso de estos objetos. Adapta el efecto a la acción de la nueva historia.

## Uso
[plano.py](../montaje/plano.py) compone el fondo y las figuras. `regreso()` en [accion.py](../montaje/accion.py) desplaza una sola figura por trayecto. [salida.py](salida.py) copia la imagen del máster y añade la [mezcla](../sonido/GUIA.md) en AAC estéreo a 48 kHz.

Desde la raíz, con las [versiones de la 03](../camara/GUIA.md#uso), ejecuta `python -m biblioteca.acabado.salida`. En `cache/04/` quedan `SYNR_04_imagen.mp4` sin rótulos ni audio y `SYNR_04.mp4` con sonido. Ambos duran 31 s a 1920 × 1080 y 24 fps, en H.264 BT.709.

## Comprobación
A 320 × 180, sigue las miradas y los apoyos. A 1080p, revisa los bordes de manos, objetos y bocas. En F241, F553 y F601 comprueba que el objeto ya está en la mano y que el mostrador queda libre de ese objeto.
