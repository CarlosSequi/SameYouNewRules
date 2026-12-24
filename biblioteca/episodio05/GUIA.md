# One Little Star · 05 v04

[Película aprobada · 44 s](SYNR_05_v04_One_Little_Star.mp4) · [Giro · 2,5 s](Giro.mp4) · [Montaje de 17 planos](Montaje.blend) · [Comparativa con Lost and Found](Comparacion_04_05.png)

## Efecto

Un aplauso enciende una estrella que dura un segundo. En el plano abierto se entiende por qué una sola no basta para guiar a la hermana. Al sumarse los vecinos, la señal llega hasta la lancha. La maniobra confirma que la ha visto.

## Mantener

Carlos reconoce dos historias distintas del mismo canal. Los personajes se dibujan y animan en 2D. La cámara, el entorno y todos los objetos son 3D. En [el giro](Giro.mp4), sigue la marca roja del timón y los guantes durante el contravolante. Al abrir el plano, la cara conserva su silueta y la lancha pasa entre las rocas. Las voces de la hermana, el protagonista y el narrador siguen siendo provisionales.

## Libertad

La regla, el peligro, el mar, la luz nocturna y la escala de la reacción colectiva pertenecen a este episodio. Elige la distancia de cámara que mejor revele la causa y la consecuencia. Dibuja poses nuevas cuando la perspectiva lo exija.

## Uso

Abre [Montaje.blend](Montaje.blend) junto al MP4 aprobado con Blender 4.5.3 LTS. Permite revisar y mover los 17 planos, con una pista continua de referencia. Para modificar poses, objetos, cámaras o sonido, trabaja en una copia de la revisión aprobada con las fuentes siguientes.

| Fotogramas de película | Editable que se genera en `cache/` | Fuentes |
| --- | --- | --- |
| 001–159 | `episodio05/cabina/Cabina.blend` | [Interior, aplauso, apagón y radio](cabina.py) |
| 160–220, 310–373, 448–510, 765–995 | `episodio05/Bahia.blend` | [Cámara y oleaje](bahia.py), [casco y timón](lancha_modelo.py), [manos](lancha.py), [rostro al girar](rostro.py) |
| 221–309 | `carrera/Carrera.blend` · F001–089 | [Apoyos y proyección](../carrera/GUIA.md) |
| 374–447, 996–1056 | `episodio05/Orilla.blend` | [Señal desde tierra](orilla.py), [cámaras](estudio.py) y [dibujos](dibujos.py) |
| 511–764 | `muelle/Muelle.blend` · F090–343 | [Reparto, luz y tarima](../muelle/GUIA.md) |

[Guion y cortes](guion.py) · [Narración](audio/narrador.wav) · [Hermana](../personajes05/audio/hermana.wav) · [Protagonista](../personajes05/audio/protagonista.wav) · [Efectos](audio/efectos.wav) · [Música](audio/musica.wav). La [mezcla](salida.py) aplica la [diferencia de impactos](audio/ajuste_pasos.wav) tras el limitador en F221–309. Si sustituyes esos pasos en la pista de efectos, retira también ese ajuste. Para rehacer solo el WAV, ejecuta `python -m biblioteca.episodio05.salida audio`.

Desde la raíz, con Python 3.11.12, bpy 4.5.3, NumPy 1.26.4, Pillow 13.0.0, resvg-py 0.5.0 e imageio-ffmpeg 0.8.2 con FFmpeg 9.0. EEVEE usa GPU, compositor GPU y 1024 MB de sombras. Verificado en macOS con Metal. Estas órdenes de zsh o bash reproducen los 60 fotogramas del giro desde cero y generan `cache/episodio05/Giro.mp4`.

```sh
python -m biblioteca.episodio05.dibujos
python -m biblioteca.episodio05.lancha
python -m biblioteca.episodio05.bahia $(seq 818 877)
python -m biblioteca.episodio05.salida giro
```

Para el episodio completo, ejecuta las dos primeras órdenes de dibujo y continúa con este bloque. Conserva juntas las escenas y sus secuencias de imágenes. El [montaje desde PNG y WAV](montaje.py), la mezcla, la película y la comparativa quedan en `cache/episodio05/`. Guarda las ediciones manuales aparte antes de repetir una orden que regenere la escena.

```sh
python -m biblioteca.episodio05.cabina celdas
python -m biblioteca.episodio05.cabina
python -m biblioteca.episodio05.orilla
python -m biblioteca.episodio05.bahia
python -m biblioteca.carrera.toma
python -m biblioteca.muelle.elenco
python -m biblioteca.muelle.toma $(seq 90 343)
python -m biblioteca.episodio05.salida completo
python -m biblioteca.episodio05.montaje
```

## Comprobación

Revisa el aplauso de F042, el apagón de F109, los pies en F221–309, la estrella a ambos lados del corte F447–448 y el cambio de escala F849–850. En la copia limpia se reabrieron las cinco escenas y el montaje. Se renderizaron 105 fotogramas de los 17 planos, incluidos los 60 del giro. Los 6.462 dibujos de cabina, orilla y bahía y la mezcla WAV coincidieron byte por byte. Hubo diferencias puntuales de hasta 6 niveles sobre 255 en el render de GPU.

Al montar los 1.056 PNG originales con el WAV reconstruido, la película y la lámina coincidieron byte por byte con las aprobadas. El pase a 1× duró 44 s a 24 fps, 1920 × 1080, H.264 BT.709, AAC estéreo de 48 kHz, −18,3 LUFS y −1,8 dBTP. Revisión visual por fotogramas y escucha por separado.
