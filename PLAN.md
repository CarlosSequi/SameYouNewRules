# Same You, New Rules
## Plan de dirección · Primera versión

La meta es reconocer el canal en dos historias muy diferentes. Una buena lámina valida el dibujo. Un gesto que se entiende sin sonido valida la actuación. Una segunda escena hecha con los mismos recursos demuestra qué merece conservarse.

### Cómo trabajamos

Carlos entrega las imágenes del protagonista y decide si la muestra transmite lo que quiere. Un hilo de Codex local con Astra dirige la prueba activa, resuelve los problemas técnicos y versiona cada aprobación. Carlos responde a la muestra en el mismo hilo. El repositorio conserva las decisiones. Para recuperar una sesión basta con abrir la misma carpeta y pedir «Continúa desde ESTADO.md y la última muestra local».

Cada revisión agrupa varios aspectos para ahorrar tiempo. Se pueden aceptar por separado. Las duraciones ayudan a acotar el trabajo, sin imponer la cadencia del canal.

| Revisión | Qué verás | Qué quedará al aprobar |
| --- | --- | --- |
| [01 · Intención](pruebas/01.md) | El protagonista intenta coger algo y convierte el gesto en un saludo al verse descubierto. Lámina y 4–6 s en silencio. | Personaje editable, vistas y poses que ya funcionan en movimiento. |
| [02 · Peso](pruebas/02.md) | Entra, frena, levanta el maletín y lo deja en otro lugar. 6–9 s con cámara fija. | Controles de apoyo, ciclos adaptables, agarre y suelta. |
| [03 · Dirección](pruebas/03.md) | Un segundo personaje cambia el sentido de la acción. La misma interpretación en plano abierto y montada, 8–12 s. | Reparto, lenguaje de escenarios, iluminación, cámaras y continuidad. |
| [04 · Historia](pruebas/04.md) | Una regla imposible, una decisión y un remate en 25–40 s, con sonido. | Guion, interpretación vocal, montaje, música, efectos y acabado. |
| [05 · Transferencia](pruebas/05.md) | Otra premisa, tono, localización y reparto. 35–60 s desde una carpeta limpia. | Prueba del estilo en otro contexto, costes observados y receta mínima de producción. |

### Qué se mantiene y qué se inventa

| Se conserva | Se adapta a cada actuación | Se inventa en el episodio |
| --- | --- | --- |
| Silueta, rasgos, paleta base, proporciones, relación entre dibujo y volumen. | Vestuario, expresión, postura, exageración, intensidad de luz. | Secundarios, arquitectura, objetos, clima y atmósfera. |
| Controles, convención de escala, puntos de apoyo y agarres fiables. | Trayectoria, aceleración, duración de una pausa y poses puntuales. | Coreografía, accidentes físicos y reacciones. |
| Relación del narrador con el espectador y claridad espacial. | Cantidad de diálogo, distancia de cámara, velocidad y densidad sonora. | Regla imposible, objetivo, conflicto, giros y chistes. |

Una decisión entra en la guía del canal cuando Carlos la aprueba como rasgo general. Un recurso útil para una escena puede quedarse solo en esa escena. El saludo, el maletín y el plató son ejemplos de prueba.

### Cómo refinamos sin dar vueltas

1. Mira el clip a velocidad normal antes de leer la explicación. Identifica el primer momento en que deja de funcionar.
2. Corrige el nivel que lo causa. Si la cara cambia al girar, revisa las vistas. Si los pies patinan, revisa el desplazamiento del cuerpo durante el apoyo. Si la acción funciona en plano fijo y se pierde al cortar, revisa el montaje.
3. Repite el mismo fragmento sin alterar las partes buenas. Ofrece dos versiones solo si la elección depende del gusto. Recomienda una y explica qué cambia.
4. Si el mismo fallo persiste tras dos ajustes dirigidos, prueba una solución distinta en el fragmento más corto que lo reproduzca. Evita aumentar la lista de instrucciones para compensar una limitación del recurso.
5. Con el visto bueno, conserva lo mínimo que permita repetir el resultado. Una respuesta como «Aprobado el diseño. La sonrisa parece de miedo» basta para separar lo cerrado de lo pendiente.

### TOI como referencia de dirección

Estas referencias públicas sirven para observar una sola cuestión por prueba. Basta un fragmento breve. En 01 y 02, mira cómo se lee una intención o un cambio de peso. En 03, identifica qué sabe el espectador antes y después de un corte. En 04, escucha cuándo calla el narrador y quién se queda con el remate.

- [Referencia principal](https://www.youtube.com/watch?v=uwikhFykXXQ)
- [Contraste de actuación y reparto](https://www.youtube.com/watch?v=Pzto4sN0fkM&t=538s)
- [Otra referencia de ritmo y espacio](https://www.youtube.com/watch?v=6ftPwJZHuuk)

Si puedes observar el fragmento, anota en local/ el instante, el efecto y una forma original de conseguirlo. Si solo tienes una transcripción, limita las conclusiones al texto. Si el vídeo no está disponible, trabaja con la pregunta de la ficha. Conserva exclusivamente material propio en el repositorio. Las referencias aportadas por Carlos mandan sobre el diseño del protagonista.

### Qué contiene una guía aprobada

Cada aspecto se guarda por separado en biblioteca/<aspecto>/. Una guía breve enlaza su fuente y su mejor ejemplo. Ninguna regla estética se deduce solo de una preferencia del agente.

| Apartado de GUIA.md | Contenido útil |
| --- | --- |
| Efecto | Qué debe entender o sentir quien mira. |
| Mantener | Los pocos rasgos acordados. Muestra el fotograma o instante que lo ilustra. |
| Libertad | Qué puede variar y cuándo conviene dibujar o animar algo nuevo. |
| Uso | Fuente, controles, dependencias, versión de herramienta y pasos para reproducir el ejemplo. |
| Comprobación | Una prueba visible del fallo que evita. |

Un mismo archivo puede servir a varias guías mediante enlaces. Para el reparto, empieza por una base de controles compatible y adapta las proporciones. Si una anatomía exige otra solución, prioriza la silueta y conserva solo los controles compartidos que funcionen. Si la identidad y la actuación comparten un archivo editable, conserva una única fuente maestra. Para una aprobación parcial, guarda una copia limpia con la parte validada y deja las variantes pendientes en local/.

### Qué significa repetir el resultado

Las escenas guardadas deben conservar poses, contactos, cámaras, tiempos y aspecto al volver a abrirlas en el entorno registrado. Se fijan versiones de archivos, dependencias y semillas si hay azar. Los elementos generados y aprobados se conservan como archivos. No se depende de volver a obtenerlos escribiendo el mismo prompt. Puede haber diferencias de píxel entre motores o equipos.

En cada producción, fija la revisión de la biblioteca utilizada y trabaja sobre animaciones y variantes locales. Los cambios futuros de la fuente maestra requieren una prueba de compatibilidad. Si una escena aprobada deja de funcionar, conserva su versión anterior mientras reparas la nueva.

### Cuándo escalar

Tras la prueba 05, el equipo debe poder reconstruir un plano sin archivos ocultos, contar otra historia y estimar dónde se va el tiempo. Si se cumple, la siguiente inversión es un piloto de 2–3 minutos. Si falla solo un elemento, vuelve a su prueba. La automatización de episodios y la publicación quedan para una fase posterior.


### Consultas técnicas opcionales

- [OpenAI · Instrucciones de proyecto con AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [OpenAI · Prompts ligeros y contexto bajo demanda](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)
- [Blender · Dibujo y animación con Grease Pencil](https://docs.blender.org/manual/en/latest/grease_pencil/introduction.html)
- [Blender · Cinemática inversa](https://docs.blender.org/manual/en/5.0/animation/constraints/tracking/ik_solver.html) y [biblioteca de poses](https://docs.blender.org/manual/en/5.1/animation/armatures/posing/editing/pose_library.html)
- [Blender · Cambio de control con Child Of](https://docs.blender.org/manual/es/latest/animation/constraints/relationship/child_of.html) y [cuerpos rígidos](https://docs.blender.org/manual/en/latest/physics/rigid_body/introduction.html)
- [GitHub · Almacenamiento de binarios con Git LFS](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage)
