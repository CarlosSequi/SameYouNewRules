# Plató de pruebas · Mostrador

[Ver los tres encuadres](Encuadres.jpg) · [Abrir la escena](Mostrador.blend)

Escena auxiliar original montada en Blender 4.3.2, 16:9, 1280 × 720, 24 fps y EEVEE. El archivo está preparado para añadir tu personaje. No incluye animación ni fija el aspecto del canal. El suelo, la luz, la escala y las cámaras se pueden ajustar. Trabaja sobre una copia en local/. Ajusta también el directorio de salida de la copia.

| Elemento | Cómo utilizarlo |
| --- | --- |
| Entrada, Paso, Freno | Tres referencias espaciales para salir del fondo y acercarse al mostrador. No son fotogramas obligatorios. |
| Baldosas_50cm | El suelo está en Z = 0. La cuadrícula facilita ver si patinan los pies. |
| Maletin | Anima este objeto raíz. Su origen coincide con la base. El asa y la carcasa lo siguen. |
| Agarre_asa | Centro del tramo recto del asa, a 1,20 m de altura al inicio. Es hijo del maletín. |
| Apoyo_A, Apoyo_B | Puntos de depósito sobre el tablero, a 0,88 m. A es la posición inicial. |
| Pulsador, Toque_boton | El pulsador admite 12 mm de recorrido local en Z. El punto de contacto sigue a la tapa. |
| CAM_general | Cuerpo entero y puerta. Permite detectar deslizamiento y saltos de posición. |
| CAM_tres_cuartos | Revela distancia entre cuerpo, mano y objeto. |
| CAM_detalle | Comprueba los dedos, el hueco del asa y el instante de suelta. |

## Probar el agarre

En reposo, el asa da a la mano un objetivo. Durante el transporte, un control independiente puede gobernar tanto la mano como la maleta. También puedes hacer que la maleta siga a la mano una vez liberada la mano de su objetivo inicial. Conserva la transformación mundial al cambiar el control y evita la dependencia circular entre mano y asa. En la suelta, el tablero vuelve a fijar la posición de la maleta.

Los marcadores son objetos vacíos. Activa las superposiciones de la vista 3D para verlos. El archivo no requiere scripts, imágenes externas ni complementos.
