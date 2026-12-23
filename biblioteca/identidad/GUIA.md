# Identidad del protagonista

## Efecto
Reconocer al protagonista de frente, a tres cuartos y de perfil en las [tres vistas](vistas.png). La última se dedujo de las dos primeras.

## Mantener
La cara redonda, los ojos ovalados de dos reflejos, las cejas anchas y la gorra hacia atrás con tres puntos en el cierre. El amarillo `#FFCC19` distingue el puño derecho del protagonista y el violeta `#7137ED`, el izquierdo.

## Libertad
Mover la mirada, las cejas y la boca según la intención. La unión de las mangas y el dibujo del ojo entrecerrado se revisan por separado.

## Uso
Ejecuta `python dibujo.py` desde esta carpeta con Python 3.11.12, resvg-py 0.5.0 y Pillow 13.0.0 para regenerar la muestra. En [dibujo.py](dibujo.py), `retrato(g)` admite 0 para frente, ±1 para tres cuartos y 2 para perfil derecho. `rasgos` separa mejillas, ojos, cejas y boca. Para el ojo entrecerrado, pasa el dibujo del párpado en `dibujar_ojo`.

## Comprobación
Al girar hacia la derecha, el cierre avanza hacia el borde derecho y la visera asoma por la izquierda. En el perfil debe verse un solo ojo y la sonrisa debe quedar dentro del contorno.
