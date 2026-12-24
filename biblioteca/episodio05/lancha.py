"""One Little Star • Estrella de mar. La quilla está en Y=0, la proa mira a −X.
Celdas de la piloto a 24 fps. Las posiciones se expresan en metros respecto al barco.
"""
from .dibujos import BASE
from math import sin, cos, radians, pi, tau
from biblioteca.identidad.dibujo import render, mix
from biblioteca.personajes05.hermana import capas, pose, giro, TIMON, RADIO, serie
from biblioteca.personajes05.figuras import voz

DEST=BASE/'lancha'
ESC=.00325
EJE=(-.234,-.163, .67275)
PAPELES=(('Capucha',(-249,-702,602,847),2.40,-.098),
         ('Guantes',(-246,-465,605,401),2.85,-.201))
INICIO=160
FIN=995
TOMAS=((160,220),(310,373),(448,510),(765,995))

def celda(f):
    for (nombre,caja,zoom,_),dibujo in zip(PAPELES,capas(f,voz(f))):
        if nombre=='Capucha':
            # Continuidad de la prenda bajo la borda, visible en el plano en picado.
            dibujo=dibujo.replace('94 204 H-93','94 324 H-93').replace('10 204 H90','10 324 H90').replace('-29 190','-29 308')
        ruta=DEST/f'{nombre}_{f-INICIO+1:04d}.png'
        ruta.write_bytes(render(dibujo,caja,zoom))

def celdas():
    from concurrent.futures import ProcessPoolExecutor
    DEST.mkdir(exist_ok=True,parents=True)
    visibles=[f for a,b in TOMAS for f in range(a,b+1)]
    with ProcessPoolExecutor(max_workers=3) as pool:
        list(pool.map(celda,visibles))
    # Mantener la cuenta de fotogramas de la secuencia incluso en los contraplanos.
    for (_,a),(b,_) in zip(TOMAS,TOMAS[1:]):
        for nombre,*_ in PAPELES:
            png=(DEST/f'{nombre}_{a-INICIO+1:04d}.png').read_bytes()
            for f in range(a+1,b):
                (DEST/f'{nombre}_{f-INICIO+1:04d}.png').write_bytes(png)



def camara(f):
    from biblioteca.muelle.actores import claves
    if 160<=f<=220:
        # Pasar la proa, bordear la pantalla y acercarse a la voz.
        return claves(f,
            (160,-1.15,-4.58,1.34, -.18,-.09,1.04,39,4.7),
            (181,-.63,-4.05,1.46, -.063,-.09,1.226,40.5,4.35),
            (209, .31,-3.81,1.59, -.035,-.09,1.315,42,3.98),
            (220, .45,-3.72,1.58, -.05,-.09,1.307,42,3.95))
    if 765<=f<=817:
        return claves(f,
            (765,-.85,-4.50,1.52, -.44,-.1,1.24,41,4.9),
            (783,-.52,-4.17,1.53, -.392,-.1,1.32,42,4.1),
            (807, .11,-3.49,1.46, -.184,-.1,1.374,42,4.15),
            (817, .32,-3.40,1.41, -.16,-.1,1.31,42,4.33))
    if 818<=f<=849:
        # El pequeño testigo rojo del aro hace legible el contravolante.
        return claves(f,
            (818,.14,-2.14,1.12,-.227,-.163,.718,45,7.3),
            (837,-.25,-2.065,1.075,-.232,-.163,.703,48,7.3),
            (849,-.37,-2.08,1.027,-.234,-.163,.687,48,7.3))
    if 889<=f<=925:
        return claves(f,
            (889,-.43,-3.15,1.35,-.087,-.098,1.482,43.5,4.55),
            (907,-.165,-3.469,1.461,-.067,-.098,1.381,42,4.46),
            (925,.245,-3.895,1.456,.001,-.098,1.253,41,4.38))
    raise ValueError(f)

def construir():
    from .lancha_modelo import modelo
    if not all((DEST/f'{nombre}_{FIN-INICIO+1:04d}.png').is_file() for nombre,*_ in PAPELES):
        raise FileNotFoundError('Regenerar las celdas con python -m biblioteca.episodio05.lancha')
    return modelo()

if __name__=='__main__':
    from .rostro import dibujar
    celdas()
    dibujar()
