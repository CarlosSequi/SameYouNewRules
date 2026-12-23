"""Párpado con pestaña superior para los ojos entrecerrados."""
from itertools import count

from ..identidad.dibujo import EYE, cut, limit, line, ojo_base, path

# Incluso de frente, cuando ambos ojos tienen el mismo ancho, cada máscara
# necesita su propia referencia dentro del SVG.
_mascaras = count()


def ojo(w, abierto):
    if abierto >= 1 or abierto < .105:
        return ojo_base(w, abierto)
    y = -38 + 64*(1-abierto) + 5.5*limit((abierto-.8)/.2)**2
    fondo = 40 - 14*(1-abierto)**3
    r = w + 4
    # El mismo arco recorta la pupila y dibuja los extremos que sobresalen.
    arco = f'M{-r} {y+3} Q-2 {y-5} {r} {y+3}'
    mascara = path(arco + f'L{r} {fondo} Q0 {fondo-1} {-r} {fondo}Z')
    pupila = cut(f'parpado{next(_mascaras)}', mascara, ojo_base(w, 1))
    return pupila + line(arco, 3.8, EYE)


if __name__ == '__main__':
    from pathlib import Path
    from PIL import Image
    from ..actuacion.gesto import direccion
    from ..identidad.dibujo import group, raster, retrato
    from .poses import cara

    muestra = Image.new('RGB', (1860, 620), '#f8f6ff')
    for j, f in enumerate((54, 69, 78)):
        pose = direccion(f)
        rostro = group(retrato(**cara(pose), dibujar_ojo=ojo), a=pose['ang'])
        img = raster(rostro, (-295, -340, 620, 620), zoom=2)
        img = img.resize((620, 620), Image.Resampling.LANCZOS)
        muestra.paste(img, (620*j, 0), img)
    muestra.save(Path(__file__).with_name('pestanas.png'))
