"""Láminas del reparto de One Little Star en el escenario del muelle."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from biblioteca.personajes05.figuras import local, heroe, g
from biblioteca.identidad.dibujo import render

CACHE = Path("cache/muelle").resolve()
DEST = CACHE/"celdas"
NOMBRES = ("SYNR", "Farero", "Rana", "Capitán", "Malva")
ZOOM = (1.60, 1.05, 1.05, .82, .82)
BOX = (-384, -1210, 768, 1320)
# Tiempos de la muestra v02 y del episodio, respectivamente.
INICIO = 90
PLAN = range(511, 765)
N = len(PLAN)
FIN = INICIO + N - 1
MUESTRA = 224


def celda(datos):
    t, f = datos
    dibujos = [heroe(f)[0]]
    dibujos.extend(local(j, f, 1 if j < 2 else -1)[0] for j in range(4))
    for nombre, figura, zoom in zip(NOMBRES, dibujos, ZOOM):
        png = render(g(figura, 0, -818), BOX, zoom)
        (DEST / f"{nombre}_{t:04d}.png").write_bytes(png)


if __name__ == "__main__":
    DEST.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(max_workers=5) as pool:
        list(pool.map(celda, enumerate(PLAN, 1)))
