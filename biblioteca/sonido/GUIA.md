# Sonido · 04 v01

## Efecto
En [el primer regreso](../acabado/SYNR_04.mp4#t=6,11), la cuenta anticipa el vuelo y el peso del maletín se oye al llegar a la mano.

## Mantener
Los pasos y el roce sitúan al personaje en la estación. Dos entradas de pizzicato acompañan la carrera y la salida. Los pulsos suenan en F169, F193 y F217. Un barrido lleva al golpe de F241.

## Libertad
Adapta el ambiente y la música al espacio y a la acción. En [el segundo intento](../acabado/SYNR_04.mp4#t=20,26), el primer pulso del timbre coincide con el tercero del maletín en F529. Las notas tienen distinta altura.

## Uso
Los [efectos](audio/efectos.wav) y la [música](audio/musica.wav) son originales. [foley.py](foley.py) sintetiza ambas pistas a 48 kHz con semilla 403. En `RETORNOS` se indican la suelta, el tipo de objeto y la posición estéreo de llegada. [mezcla.py](mezcla.py) centra las [voces](../voz/GUIA.md).

Desde la raíz, con las [versiones de la 03](../camara/GUIA.md#uso), `python -m biblioteca.sonido.foley` regenera las dos pistas en `cache/04/`. Para reproducir el ejemplo con las pistas guardadas, ejecuta `python -m biblioteca.acabado.salida`.

## Comprobación
Compara `mezcla.wav` y `sin_musica.wav` en `cache/04/` al mismo volumen. Escucha sin imagen si se distingue el apoyo bajo la narración en F157 y si se reconocen los dos objetos al volver en F553 y F601.
