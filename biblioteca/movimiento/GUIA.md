# Desplazamiento y peso · 02 v02

## Efecto
En el [plano aprobado](plano/SYNR_02.mp4), la carrera desemboca en una frenada. Al volver a caminar, el protagonista acusa el peso del maletín.

## Mantener
En F012–034 cada mano sube hacia el pecho al avanzar el pie contrario. Los dedos van recogidos, el codo queda por fuera y el hombro se distingue bajo la cabeza. Las manos se abren al frenar. La suela apoyada se queda en el suelo mientras el torso recupera el equilibrio.

## Libertad
Adapta la ruta, los apoyos y la duración del giro a la distancia. La compensación del braceo frontal corresponde a esta cámara. En otra vista, vuelve a comprobar la silueta y qué manga queda detrás del cuerpo.

## Uso
Abre el [editable de Blender 4.5.3](plano/SYNR_02.blend) y reproduce F001–192 a 24 fps. Para editar «SYNR · Protagonista», oculta «02 · Dibujo en cámara» y activa las superposiciones. [rig.py](rig.py) separa trayectoria, pelvis, torso y extremidades. En cada codo o rodilla, la influencia de «Contacto» activa IK en 1 y FK en 0. En IK mueve el extremo y su polo. En FK gira desde el hombro o la cadera.

[acciones.py](acciones.py) contiene la ruta, la pisada, el braceo y los intervalos de las ocho poses y siete acciones guardadas. [movimiento.py](plano/movimiento.py) combina esos gestos con el [contacto](../contacto/GUIA.md). Los dibujos en cámara admiten ajustes pequeños del rig. Al cambiar la silueta, adapta [dibujo.py](plano/dibujo.py) y regenera el acabado.

Para reconstruir en `cache/02/`, usa Python 3.11.12, bpy 4.5.3, NumPy 1.26.4, Pillow 13.0.0, resvg-py 0.5.0 e imageio-ffmpeg 0.8.2 desde la raíz del proyecto. Se leen el [plató](../../laboratorio/Mostrador.blend), la [identidad](../identidad/dibujo.py) y las [pestañas](../expresion/pestanas.py).

```sh
python -m biblioteca.movimiento.plano.placa
python -m biblioteca.contacto.origen
python -m biblioteca.movimiento.plano.celdas
python -m biblioteca.movimiento.plano.escena
python -m biblioteca.movimiento.plano.salida
```

## Comprobación
En F018 y F025 se alternan los puños sin que el antebrazo desaparezca al pasar frente al torso. Revisa el giro F039 y la bajada de la pelvis F062–064 con el pie izquierdo fijo. En F121–150 el cuerpo se desplaza bajo la carga entre apoyos. La reconstrucción comprueba en metros la posición y el deslizamiento de cada pie plantado.
