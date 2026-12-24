# Personajes 2D · 05 v01

## Efecto
La [hermana pide ayuda](Dialogo.mp4), el protagonista busca a sus vecinos con la mirada y los invita a aplaudir. El [reparto](Reparto.png) conserva el estilo del canal al cambiar el tono.

## Mantener
Carlos aprobó el aspecto, la interpretación, el habla y el movimiento de los personajes. Mantén el dibujo 2D al filmar en un entorno 3D con objetos y cámara 3D. Las voces siguen siendo provisionales. La aprobación parcial excluye los decorados, los objetos y las cámaras de la 05 v01.

## Libertad
Adapta los apoyos y las manos al nuevo contacto. La capucha, el broche y los cuatro vecinos pertenecen a este relato. El fondo neutro y los encuadres fijos de estas muestras solo aíslan la actuación.

## Uso
[figuras.py](figuras.py) da el cuerpo del protagonista con `heroe(f)[0]` y los vecinos con `local(j,f,signo)[0]` en fragmentos SVG, con el suelo en y = 818. Para F221–309, `corredor(f)` devuelve el dibujo sin sombra centrado sobre el suelo en (0, 0) y la escala aparente del avance. Conserva el salto y la frenada. [hermana.py](hermana.py) separa cuerpo y guantes con `capas(f, voz(f))` para intercalar geometría 3D. Las manos se muestran vacías en la muestra.

El [guion de réplicas](guion.py) y las pistas locales de [hermana](audio/hermana.wav) y [protagonista](audio/protagonista.wav) usan los tiempos de One Little Star, 24 fps desde F001 y 1000 muestras por fotograma. Los timbres de prueba proceden de Kokoro v1.0. [muestra.py](muestra.py) recorta estas tomas sin volver a sintetizarlas.

Desde la raíz, ejecuta `python -m biblioteca.personajes05.muestra` con Python 3.11.12, NumPy 1.26.4, Pillow 13.0.0, resvg-py 0.5.0 e imageio-ffmpeg 0.8.2. Produce Reparto.png y Dialogo.mp4 en `cache/personajes05/`.

## Comprobación
El vídeo enlaza F140–219, F511–619 y F879–957. Revisa el cierre de los labios en «clap» y «me», el contacto de las palmas en F590 y el saludo de la hermana tras «I see you!». Al frenar en F283–302, la muñeca prolonga el antebrazo y los dedos se abren.
