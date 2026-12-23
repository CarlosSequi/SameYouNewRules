# Reparto · 03 v01

## Efecto
En el [reparto a escala](Reparto.svg) se reconoce a cada personaje por su porte. En la consigna, la encargada reclama el maletín con una mirada, un toque y la palma abierta.

## Mantener
La [encargada](Encargada.svg) es alta, con moño, uniforme verde y una mano en la cintura. El [viajero](Viajero.svg) es bajo y ancho, con boina, gafas y bigote. Comparten el contorno violeta, la cara clara, los guantes y los [hombros visibles](../identidad/GUIA.md). La [pestaña](../expresion/pestanas.py) acompaña al ojo entrecerrado.

## Libertad
Cambia la postura y los accesorios según la intención. El viajero tiene una pose con billete. Para otra acción, redibuja su brazo y el contacto de los dedos. La encargada tiene pies en la lámina y queda oculta de cintura para abajo en el plano.

## Uso
Abre los SVG de cuerpo entero. En [reparto.py](reparto.py), `figura()` da la pose de la lámina y `encargada(f)` combina postura, cabeza y brazos. `pulso(f)` sincroniza botón y yema. [viajero.py](viajero.py) separa ropa, cabeza, mangas y billete. Ambos usan el [dibujo común](../identidad/dibujo.py).

Desde la raíz, `python -m biblioteca.camara.lamina` regenera los SVG en `cache/03/` con las [versiones de la 03](../camara/GUIA.md#uso).

## Comprobación
Reduce la lámina hasta distinguir las tres siluetas sin leer los nombres. En el [montaje](../camara/SYNR_03_dirigida.mp4), comprueba que la yema sigue al botón en F202–206 y que en F228 la palma abierta se separa del uniforme.
