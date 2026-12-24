# Carrera en profundidad · 05 v03

## Efecto
En [la llegada](SYNR_05_v03_carrera.mp4), el protagonista gana velocidad, acorta la zancada y se planta delante de los vecinos. La cámara retrocede por el [muelle](../muelle/GUIA.md) mientras las suelas se agarran a las tablas.

## Mantener
Durante cada apoyo, fija la zapatilla y su sombra en el mismo punto del suelo 3D. La cadera avanza sobre el pie y la rodilla se flexiona. El brazo opuesto acompaña el paso. Al frenar, el cuerpo termina de recuperar el equilibrio sobre los dos pies ya quietos.

## Libertad
Ajusta la velocidad, la distancia y la cadencia a la acción. En esta toma hay cuatro pasos por segundo. Si cambia la cámara, vuelve a proyectar las piernas para conservar la unión con el torso de los [personajes 2D](../personajes05/GUIA.md).

## Uso
[pisada.py](pisada.py) define el recorrido, las marcas de apoyo y el dibujo por partes. [toma.py](toma.py) usa la [trayectoria de cámara](../muelle/actores.py) de F221–309 de One Little Star. Crea 623 dibujos, guarda los apoyos en `marcas.json` y monta la [mezcla aprobada](Carrera.wav) desde F001. A 24 fps son 2.000 muestras por canal y fotograma.

Desde la raíz, con Python 3.11.12, bpy 4.5.3, NumPy 1.26.4, Pillow 13.0.0, resvg-py 0.5.0 e imageio-ffmpeg 0.8.2, ejecuta `python -m biblioteca.carrera.toma`. EEVEE usa GPU, 10 muestras y 1024 MB de sombras. En `cache/carrera/`, mantén juntos `Carrera.blend`, `Carrera.wav` y `celdas/`. La salida incluye los 89 PNG en `tomas/` y el MP4 de 3,71 s.

## Comprobación
Usa `python -m biblioteca.carrera.toma 17 60 72` para renderizar solo esos fotogramas o añade `--solo-escena` para preparar el editable sin render. Se comprueban 13 apoyos, incluido el inicial. A 1×, sigue las suelas respecto a las juntas de la madera. Los impactos se oyen cada seis fotogramas desde F006 hasta F072. Desde F072 ambas suelas permanecen en sus marcas hasta el corte.
