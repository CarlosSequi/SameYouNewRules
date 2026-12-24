# Integración 2D y muelle 3D · 05 v02

## Efecto
En [el muelle](Muelle.mp4), las dos primeras respuestas al aplauso dan paso al grupo entero. Al elevarse la cámara se ve la distancia de cada vecino a los faroles y al agua.

## Mantener
Los [personajes](../personajes05/GUIA.md) se dibujan en 2D. La cámara, el entorno y los objetos se construyen en 3D. Las láminas verticales giran hacia la cámara, se ocultan entre sí según la profundidad y proyectan el apoyo sobre el suelo. La luz de las estrellas alcanza las tablas.

## Libertad
Cambia la posición de los actores, la óptica y la iluminación según la escena. El recorrido de cámara de la llegada se conserva en `camara(f)` para F221–309 del episodio. La muestra y el editable excluyen la carrera pendiente de revisión.

## Uso
[Actores y cámara](actores.py) sitúa las [celdas](elenco.py) en el [muelle](muelle.py). La [caseta y el pueblo](pueblo.py), el [mar y las luces](noche.py) y las [estrellas](luz.py) comparten las [formas 3D](arte.py). El [proyecto de Blender](toma.py) abarca F090–343 de la prueba, equivalentes a F511–764 del episodio. La [mezcla de referencia](Muelle.wav) comienza en F090. Las voces siguen siendo provisionales.

Desde la raíz, con Python 3.11.12, bpy 4.5.3, NumPy 1.26.4, Pillow 13.0.0, resvg-py 0.5.0 e imageio-ffmpeg 0.8.2, usa EEVEE con GPU y 1024 MB de sombras. La [salida](salida.py) de cinco segundos contiene F224–343.

```sh
python -m biblioteca.muelle.elenco
python -m biblioteca.muelle.toma
python -m biblioteca.muelle.salida
```

Para comprobar solo dos fotogramas, sustituye la segunda orden por `python -m biblioteca.muelle.toma 224 340` y omite la tercera. En `cache/muelle/`, mantén juntos `Muelle.blend`, `Muelle.wav` y `celdas/`. Los fotogramas se guardan en `tomas/`.

## Comprobación
A 1×, revisa el cambio de plano de F250 a F251. En F224 deben distinguirse el salvavidas, el farol y las dos caras. En F340 el grupo sigue sobre la tarima, se ven ambos bordes del muelle y la estrella queda por encima de la gorra.
