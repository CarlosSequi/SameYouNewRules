# Del intento al saludo

**Efecto**  
El espectador sorprende al protagonista en mitad de un gesto. En el [plano aprobado](plano/SYNR_01.mp4), la mano sigue en el aire cuando cambia la intención.

**Mantener**  
Los ojos se adelantan a la cabeza en F056–F059. La mano se detiene sobre el asa, gira y abre los dedos. La [muestra de la mano](mano.png) aísla F054, F085, F087, F105 y F113. El pulgar cruza la palma antes de separarse.

**Libertad**  
El objeto y los tiempos son propios del ejemplo. Reutiliza el gesto o sus poses sin imponer el maletín en otra historia. Respeta el [anclaje del hombro](../identidad/GUIA.md) y despliega el codo al extender el brazo. En la [lámina](plano/SYNR_01_lamina.png), compara la flexión en F025 con el alcance en F054 y el saludo en F105.

**Uso**  
Abre el [editable de Blender 4.5.3](plano/SYNR_01.blend). «01 · Modelo» contiene las vistas. «01 · Actuación» contiene los controles de torso, cabeza, muñeca y puño y 132 fotogramas a 24 fps. La manga está dibujada en cada fotograma. Ajusta la trayectoria en [alcance.py](plano/alcance.py) con `pose(f)` y regenera el plano para que el codo acompañe al puño.

En [brazo.py](brazo.py), `resolver(hombro, objetivo, longitud)` devuelve codo y muñeca para un alcance hacia la izquierda del plano. `manga(hombro, codo, muñeca)` dibuja la manga derecha a la escala del ejemplo. [gesto.py](gesto.py) aporta torso, cabeza, [expresión](../expresion/poses.py) y `mano(spread, flex)` para apertura y curvatura. Desde la raíz, `python -m biblioteca.actuacion.gesto` genera la muestra aislada del guante.

Para reconstruir en una copia de trabajo, usa las [dependencias del personaje](../identidad/GUIA.md), bpy 4.5.3, imageio-ffmpeg 0.8.2 y Avenir Next en macOS. Desde `biblioteca/actuacion/plano`, ejecuta con Python, por orden, `celdas.py`, `escena.py`, `salida.py` y `lamina.py`. Se regeneran el proyecto, los SVG, el MP4 y la lámina. El MP4 usa la proyección de Blender con acabado vectorial.

**Comprobación**  
Entre F062 y F076 la muñeca conserva la posición horizontal. El guante debe mantener tres dedos y un pulgar durante la apertura, sin saltar de la pinza al saludo. Desde `plano`, `python verificar.py` comprueba que la mano no roce el maletín y que los tramos hombro–codo y codo–muñeca sumen de 300 a 315 px en este encuadre.
