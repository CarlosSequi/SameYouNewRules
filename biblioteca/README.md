# Same You, New Rules · Biblioteca de producción

[One Little Star · 44 s](episodio05/SYNR_05_v04_One_Little_Star.mp4) · [Lost and Found · 31 s](acabado/SYNR_04.mp4) · [Dos fotogramas de cada episodio](episodio05/Comparacion_04_05.png) · [Decisiones aprobadas](../ESTADO.md)

**Criterio vigente** · Personajes animados en 2D dentro de escenarios 3D, con todos los objetos y cámaras en 3D. La referencia de rodaje es [One Little Star](episodio05/GUIA.md). Los ejemplos anteriores conservan su valor para el dibujo, la interpretación, la luz y el montaje. Las voces de ambos episodios son provisionales.

## Guías y recursos

| Para decidir | Guías y fuentes editables | Muestra |
| --- | --- | --- |
| Cómo se reconoce al protagonista | [Identidad](identidad/GUIA.md) · [Expresión](expresion/GUIA.md) · [Actuación](actuacion/GUIA.md) | [Hombros](identidad/modelo.png) · [Pestañas](expresion/pestanas.png) |
| Cómo carga peso y toca objetos | [Movimiento](movimiento/GUIA.md) · [Contacto](contacto/GUIA.md) · [Carrera en profundidad](carrera/GUIA.md) | [Agarre](contacto/SYNR_02_agarre.mp4) · [Apoyos](carrera/SYNR_05_v03_carrera.mp4) |
| Cómo se distingue al reparto | [Secundarios](reparto/GUIA.md) · [Personajes de la 05](personajes05/GUIA.md) | [Siluetas](personajes05/Reparto.png) · [Diálogo](personajes05/Dialogo.mp4) |
| Qué descubre la cámara | [Entornos y luz](entornos/GUIA.md) · [Cámara B](camara/GUIA.md) · [Muelle 3D](muelle/GUIA.md) | [Movimiento de cámara](camara/SYNR_03_dirigida.mp4) · [Integración](muelle/Muelle.mp4) |
| Cuándo habla cada personaje | [Historia](historia/GUIA.md) · [Voz y sincronía](voz/GUIA.md) · [Sonido](sonido/GUIA.md) | [Guion y tiempos de la 05](episodio05/guion.py) |
| Cómo se encadenan los planos | [Montaje](montaje/GUIA.md) · [Acabado](acabado/GUIA.md) · [Rodaje de la 05](episodio05/GUIA.md) | [Giro del timón](episodio05/Giro.mp4) · [Montaje en Blender](episodio05/Montaje.blend) |

## Siguiente episodio

1. Anota la revisión de la biblioteca con `git rev-parse HEAD`. Trabaja en una copia local. Define qué quiere el protagonista, qué regla lo complica y qué acción permite al espectador entender el desenlace.
2. Prueba las réplicas y los silencios sobre un montaje a 24 fps. Elige las voces antes de fijar bocas y gestos. Si cambia la duración de una frase, revisa también las reacciones.
3. Coloca cámaras, suelo y objetos en 3D. Dibuja las poses 2D que exige cada vista. Comprueba los hombros y los codos al extender los brazos, la pestaña al entrecerrar los ojos y los pies respecto a una marca fija durante cada apoyo.
4. Rueda primero 2–3 segundos de la interacción más difícil. Incluye los extremos del giro, la luz máxima y un plano general a resolución final. Reabre la escena con sus dibujos y revisa el corte en movimiento antes de ampliar el rodaje.
5. Monta y mezcla. Comprueba a 1× la claridad del relato y a cámara lenta los contactos. Conserva los planos válidos, repite solo los afectados y registra la aprobación con el editable y su muestra.

## Tiempos medidos

Prueba 05, 24 de diciembre de 2026. Minutos y segundos de reloj por actividad principal. Cada intervalo simultáneo se cuenta una vez.

| Versión y alcance | Preparación | Animación y montaje | Correcciones | Render | Salida y control | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| v01 · historia y reparto, 44 s | 6:25 | 2:57 | 5:38 | 4:38 | 2:36 | 22:14 |
| v02 · integración en el muelle, 14,29 s | 4:59 | 2:46 | 3:10 | 11:54 | 0:22 | 23:11 |
| v03 · carrera, 3,71 s | 6:40 con animación | incluida | 1:46 | 3:33 | 1:22 | 13:21 |
| v04 · episodio completo, 44 s | 3:31 | 3:49 | 3:11 | 7:46 | 1:34 | 19:51 |

**Total de la prueba 05 · 79 min 36 s.** La creación de las cuatro versiones sumó 78 min 37 s. Otros 59 s fueron para copiar y comprobar la 04 al empezar la v01. De esos 59 s, el render de 60 fotogramas de contacto ocupó 18,5 s. Como referencia independiente, reproducir los 31 s de la 04 desde fuentes ya terminadas llevó 97,9 s. El reensamblado de los 44 s de la 05 desde sus PNG y pistas llevó 22,6 s, con el render de cámara ya hecho.

Entre las cuatro versiones transcurrieron 12 min 05 s fuera de las sesiones de trabajo. Se excluyen esos intervalos de respuesta y transición, y el empaquetado posterior a la aprobación final. Sin servicios de pago. La v03 incluye sonido en la preparación y codificación en el render. La v04 incluye 21 s de codificación y 73 s de control en la última columna.

**Reutilización.** Se conservaron el modelo, la pestaña, la mirada y las bocas del protagonista. Se adaptaron la actuación, las manos, el apoyo de los pies, la cámara y la mezcla. Se crearon la historia, la hermana, cuatro vecinos, el puerto, la cabina, la lancha y las señales de luz. En v04 se conservaron los 89 fotogramas de carrera y los 254 del muelle. Quedaron 713 por rodar.

**Dónde ahorrar.** El bloque de render más largo fue el del muelle, 11 min 54 s incluida una repetición por las sombras. El tiempo exclusivo de esa repetición no se midió. Conviene comprobar el plano abierto a resolución final antes de lanzar la secuencia. El siguiente paso recomendado es un piloto de 2–3 minutos para medir cuánto cuesta mantener la continuidad en más escenas. Los tiempos de estas versiones mezclan creación, cambios de dirección y reutilización, por lo que multiplicarlos por minuto daría una estimación engañosa.
