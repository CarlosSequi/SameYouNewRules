# Montaje · 04 v01

## Efecto
En [el plano de salida](../acabado/SYNR_04.mp4#t=7.5,11) ves a la vez cuánto se ha alejado el protagonista del mostrador y en qué instante lo descubre la encargada.

## Mantener
El encuadre se abre en F182–258 para mostrar la distancia que salva el maletín. Tras el intercambio, [el detalle de F486–530](../acabado/SYNR_04.mp4#t=20,26.25) dirige la mirada al timbre. En F531 se ven las dos manos. Ambos vuelos se completan antes de cortar a la reacción.

## Libertad
Adapta la duración de cada plano a la información que aporta. Aquí el último corte coincide con el parpadeo de F716. En otra escena, elige el gesto que justifique cambiar de escala.

## Uso
En [plano.py](plano.py), `ventana(f)` devuelve origen, ancho y alto sobre el eje de la [03 B](../camara/GUIA.md). `cuadro(f)` compone la [acción](accion.py) y la [actuación de la encargada](empleada.py) con el decorado.

Desde la raíz, con las [versiones de la 03](../camara/GUIA.md#uso), ejecuta `python -m biblioteca.acabado.salida` para reconstruir los 744 fotogramas a 24 fps.

## Comprobación
Reproduce sin sonido a 1×. Sigue el timbre al pasar de F530 a F531 y comprueba que puedes anticipar qué mano recibirá cada objeto. Revisa las llegadas en F553 y F601.
