# Agarre y cambio de apoyo · 02 v02

## Efecto
El [detalle aprobado](SYNR_02_agarre.mp4) muestra cuándo sostiene el maletín la mano y cuándo lo sostiene el mostrador. Empieza en F078 del [plano general](../movimiento/plano/SYNR_02.mp4).

## Mantener
En F070–087 el codo acompaña al costado mientras la muñeca sube en arco. El guante se vuelve sobre el asa y cierra en F095. El torso anticipa el esfuerzo antes del despegue en F107. La base llega al segundo apoyo en F159 y los dedos empiezan a separarse en F165.

## Libertad
La altura del asa, el lado del agarre y las pausas pertenecen al ejemplo. Para otro objeto, ajusta la trayectoria de la muñeca, la distancia del agarre a la base y las capas de los dedos según la vista.

## Uso
En el [editable](../movimiento/plano/SYNR_02.blend), «IK · Mano.I» controla la mano izquierda entre F084 y F175. [origen.py](origen.py) transfiere el maletín desde «Apoyo_A» al control en F102 y a «Apoyo_B» en F162. [maletin.py](maletin.py) define los apoyos y los arcos de aproximación y retirada. [guante.py](guante.py) dibuja palma y dedos a ambos lados de la barra. Sigue los [pasos de reconstrucción](../movimiento/GUIA.md#uso) para regenerar el plano y el detalle juntos.

## Comprobación
Avanza de F094 a F107 y de F158 a F166. El asa debe seguir dentro del guante al cambiar de soporte. En F114, desplaza la muñeca 12 mm a la izquierda y 18 mm hacia arriba. La manga debe acompañarla y los dedos y el maletín deben moverse juntos.
