# Expresión del protagonista

**Efecto**  
La mirada delata la intención antes de que la boca intente disimularla.

**Mantener**  
En la [muestra](gestos.png), la mirada se desvía en F012, la boca queda pequeña en F069 y el parpadeo de F078 anticipa la sonrisa de F105. Se conservan el desfase de las cejas, los reflejos y la asimetría de la sonrisa.

Con el ojo entrecerrado, la [pestaña](pestanas.png) toca la parte superior de la pupila y sobresale a ambos lados. Usa el violeta del ojo. Desaparece al abrirlo del todo y se reduce al arco del párpado al cerrarlo.

**Libertad**  
Ajustar el tiempo y la amplitud a la escena. Adaptar el ancho de la pestaña al de cada ojo durante el giro.

**Uso**  
Desde la raíz, ejecuta `python -m biblioteca.expresion.poses` con las [dependencias del personaje](../identidad/GUIA.md). [poses.py](poses.py) contiene las claves a 24 fps. `cara(expresion(f))` devuelve los parámetros de `retrato`.

Para reproducir los tres estados del ojo, ejecuta `python -m biblioteca.expresion.pestanas`. La muestra usa la [inclinación de la cabeza](../actuacion/gesto.py). Pasa `ojo` de [pestanas.py](pestanas.py) como `dibujar_ojo` en `retrato` o `rasgos`.

**Comprobación**  
En F054 la pestaña debe seguir pegada a cada pupila inclinada. En F069 deben leerse los ojos abiertos sin pestaña y la boca casi recta. En F078 queda un único arco por ojo. La sonrisa con dientes llega después del parpadeo.
