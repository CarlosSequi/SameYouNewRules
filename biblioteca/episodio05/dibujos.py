"""Fotogramas del reparto que mira desde el extremo del muelle."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from biblioteca.personajes05.figuras import local,heroe,g
from biblioteca.identidad.dibujo import render
from biblioteca.muelle.elenco import NOMBRES,BOX,ZOOM
import time
BASE=Path('cache/episodio05').resolve()
CACHE=BASE/'previas'
TOMAS=BASE/'tomas'
DEST=BASE/'actores'
PUNTOS=range(160,1057)
def dibujar(f):
    for j,nombre in enumerate(NOMBRES):
        if j==0:d=heroe(f)[0]
        else:d=local(j-1,f,1 if j<=2 else -1)[0]
        archivo=DEST/f'{nombre}_{f:04d}.png'
        archivo.write_bytes(render(g(d,0,-818),BOX,ZOOM[j]))
if __name__=='__main__':
    inicio=time.time()
    for c in [TOMAS,CACHE,DEST]:c.mkdir(exist_ok=True,parents=True)
    with ProcessPoolExecutor(max_workers=5) as pool:list(pool.map(dibujar,PUNTOS))
    print('Reparto',time.time(),time.time()-inicio)
