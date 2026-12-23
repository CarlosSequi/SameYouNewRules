# Cámara · 03 v01 · B

## Efecto
En [La consigna](SYNR_03_dirigida.mp4), el público descubre a la encargada mientras el protagonista aún sonríe. El timbre provoca la reacción.

## Mantener
- F001–077. El seguimiento deja espacio para correr y anticipa la frenada.
- F078–193. La mirada lleva al agarre. La cámara sigue la carga y abre el cuadro al soltarla para descubrir a la encargada.
- F194–207. Su mirada lleva al [pulsador](El_timbre.svg). El detalle muestra la presión del dedo y la salida de la mano.
- F208–264. Vuelven las dos caras para leer el sobresalto y la petición de devolución.

## Libertad
Elige los planos según quién sabe qué en cada historia. Estos encuadres comparten eje y proyección. Un cambio de ángulo exige revisar las caras, la puerta, el orden de los dedos sobre el asa y el recorte del mostrador.

## Uso
En [camara.py](camara.py), `dirigida(f)` da origen, ancho y alto dentro del dibujo de 2304 × 1296. [escena.py](escena.py) conserva el [movimiento](../movimiento/plano/dibujo.py) y el [contacto](../contacto/GUIA.md) hasta F192. `remate()` y `susto()` resuelven la reacción. `cuadro(192, 'abierto', 2304, 1.3)` devuelve la vista de la [lámina](SYNR_03_lamina.png).

Desde la raíz, con Python 3.11.12, NumPy 1.26.4, Pillow 13.0.0, resvg-py 0.5.0 e imageio-ffmpeg 0.8.2, ejecuta [salida.py](salida.py) y [lamina.py](lamina.py). La lámina usa Avenir Next de macOS. El vídeo es mudo y dura 11 s a 24 fps. Las copias se escriben en `cache/03/`.

```sh
python -m biblioteca.camara.salida
python -m biblioteca.camara.lamina
```

## Comprobación
Reproduce a 1×. En F192 ya deben verse las dos caras. Revisa F193–194 y F207–208 fotograma a fotograma. La mano sigue el mismo gesto a través de los cortes y el protagonista se sobresalta después del contacto.
