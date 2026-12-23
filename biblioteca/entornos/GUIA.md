# Entornos y luz · 03 v01

## Efecto
La [consigna al mediodía](SYNR_03_consigna.png) deja ver quién observa al protagonista. En el [andén al anochecer](SYNR_03_anden.png) la luz baja une a los dos viajeros y permite leer el billete.

## Mantener
En el interior, la luz cálida entra por la puerta y las taquillas azules recortan las caras. El mostrador tapa la parte baja de la encargada. En el exterior, el sol entre los personajes ilumina sus bordes interiores. Las sombras arrancan en las suelas y se alargan hacia cámara.

## Libertad
Adapta arquitectura, hora y paleta. Al mover la luz, ajusta también el borde de las figuras, el rebote y las sombras. El andén se aprobó como imagen fija. Para mover la cámara hay que revisar perspectiva y solapes.

## Uso
[Consigna.svg](Consigna.svg) contiene el decorado y el timbre. En [consigna.py](consigna.py), `fondo()` y `mostrador()` se separan para enfocar los objetos próximos. [Anden.svg](Anden.svg) incluye los actores. [anden.py](anden.py) dibuja el exterior y `ocaso()` en [lamina.py](../camara/lamina.py) aplica la luz a las figuras.

Desde la raíz, `python -m biblioteca.camara.lamina` reconstruye los SVG y los PNG en `cache/03/` con las [versiones de la 03](../camara/GUIA.md#uso). El PNG del interior incluye la acción de F192.

## Comprobación
En la [lámina](../camara/SYNR_03_lamina.png) comprueba a tamaño reducido que se distinguen maletín y pulsador sobre la mesa y que en el andén ambos personajes pisan el suelo. En la entrada del [vídeo](../camara/SYNR_03_dirigida.mp4), sigue la gorra al cruzar el marco de la puerta.
