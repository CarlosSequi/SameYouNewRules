# Del intento al saludo

**Efecto**  
El espectador sorprende al protagonista en mitad de un gesto. La mano sigue en el aire cuando cambia la intención.

**Mantener**  
Los ojos se adelantan a la cabeza en F056–F059. La mano se detiene sobre el asa, gira y abre los dedos. La [muestra de la mano](mano.png) aísla F054, F085, F087, F105 y F113. El pulgar cruza la palma antes de separarse.

**Libertad**  
El objeto y los tiempos son propios del ejemplo. Reutiliza el gesto o sus poses sin imponer el maletín en otra historia. Respeta el [anclaje del hombro](../identidad/GUIA.md). La extensión del brazo queda pendiente.

**Uso**  
Desde la raíz, ejecuta `python -m biblioteca.actuacion.gesto` con las [dependencias del personaje](../identidad/GUIA.md). En [gesto.py](gesto.py), `direccion(f)` reúne el movimiento del torso, la cabeza, la muñeca y la [expresión](../expresion/poses.py) a 24 fps. `mano(spread, flex)` controla apertura y curvatura. La muestra centra cada dibujo sobre la muñeca.

**Comprobación**  
Entre F062 y F076 la muñeca conserva la posición horizontal. El guante debe mantener tres dedos y un pulgar durante la apertura, sin saltar de la pinza al saludo.
