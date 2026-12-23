# Historia y narrador · 04 v01

## Efecto
En [Lost and Found](../acabado/SYNR_04.mp4) tú intentas devolver un maletín. Entiendes por qué la encargada cree que lo robas y por qué quieres demostrarle lo contrario.

## Mantener
El narrador te habla de tú y da el problema por resuelto [mientras el maletín sigue brillando](../acabado/SYNR_04.mp4#t=7,11) (F183–220). El reparto se hace cargo de la discusión. La segunda demostración agrava el malentendido sin repetir la explicación.

## Libertad
La consigna, el regreso a los tres segundos y el error del narrador pertenecen a esta historia. En otra, decide qué sabe el espectador y en qué momento lo descubre cada personaje.

## Uso
En [guion.py](guion.py), `texto` indica la entrada, el límite de cada frase en fotogramas, el papel, la frase y la velocidad inicial. Si cambias una réplica, ajusta las [bocas](../voz/GUIA.md) y el montaje a la nueva lectura.

Desde la raíz, `python -m biblioteca.acabado.salida` reconstruye el ejemplo con las [versiones de la 03](../camara/GUIA.md#uso) y las tomas guardadas. Para ensayar otro texto con Kokoro-ONNX 0.4.9, coloca el modelo y el banco v1.0 indicados en el guion en `cache/`. Ejecuta `python -m biblioteca.historia.guion` y escucha las nuevas tomas en `cache/04/tomas/`.

## Comprobación
Silencia la escena tras «Problem solved». Comprueba cuándo levanta la vista la encargada, qué alcanza a ver y cómo el segundo objeto cambia el sentido de la demostración.
