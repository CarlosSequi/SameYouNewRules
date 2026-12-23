# Expresión del protagonista

**Efecto**  
La mirada delata la intención antes de que la boca intente disimularla.

**Mantener**  
En la [muestra](gestos.png), la mirada se desvía en F012, la boca queda pequeña en F069 y el parpadeo de F078 anticipa la sonrisa de F105. Se conservan el desfase de las cejas, los reflejos y la asimetría de la sonrisa.

**Libertad**  
Ajustar el tiempo y la amplitud a la escena. El trazo del párpado a medio cerrar se revisa aparte.

**Uso**  
Desde la raíz, ejecuta `python -m biblioteca.expresion.poses` con las [dependencias del personaje](../identidad/GUIA.md). [poses.py](poses.py) contiene las claves a 24 fps. `cara(expresion(f))` devuelve los parámetros de `retrato`.

**Comprobación**  
En F069 deben leerse los dos ojos abiertos y la boca casi recta. La sonrisa con dientes llega después del parpadeo.
