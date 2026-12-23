# Identidad del protagonista

## Efecto
Reconocer al protagonista de frente, a tres cuartos y de perfil en las [tres vistas](vistas.png). La última se dedujo de las dos primeras.

## Mantener
La cara redonda, los ojos ovalados de dos reflejos, las cejas anchas y la gorra hacia atrás con tres puntos en el cierre. El amarillo `#FFCC19` distingue el puño derecho del protagonista y el violeta `#7137ED`, el izquierdo.

En las [vistas de cuerpo entero](modelo.png), la manga nace en el lateral de la sudadera. El hombro queda redondeado y separado de la mandíbula.

## Libertad
Mover la mirada, las cejas y la boca según la intención. Conservar el anclaje del hombro y la proporción del brazo al cambiar la postura. Véanse la [lámina aprobada](../actuacion/plano/SYNR_01_lamina.png) y el [alcance en movimiento](../actuacion/GUIA.md).

## Uso
Ejecuta `python dibujo.py` desde esta carpeta con Python 3.11.12, resvg-py 0.5.0 y Pillow 13.0.0 para regenerar la muestra. En [dibujo.py](dibujo.py), `retrato(g)` admite 0 para frente, ±1 para tres cuartos y 2 para perfil derecho. `rasgos` separa mejillas, ojos, cejas y boca. Para el ojo entrecerrado, pasa el dibujo del párpado en `dibujar_ojo`.

Desde la raíz, ejecuta `python -m biblioteca.identidad.modelo` para regenerar las tres figuras. En [modelo.py](modelo.py), `modelo(g)` admite 0, 1 y 2. Para el plano de 1920 × 1080, `hombro` sitúa el arranque de la manga a partir del torso y el centro de la cabeza. Dibuja `canesu` detrás de la manga.

## Comprobación
Al girar hacia la derecha, el cierre avanza hacia el borde derecho y la visera asoma por la izquierda. En el perfil debe verse un solo ojo y la sonrisa debe quedar dentro del contorno. Comprueba en las tres vistas que se distingue el borde del hombro bajo la cabeza.
