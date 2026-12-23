"""Cuerpo en reposo y anclaje de la manga a la sudadera."""
from pathlib import Path

from PIL import Image, ImageDraw

from .dibujo import (
    NIGHT, VIO, cordones, group, limit, line, mano_reposo, path, piernas,
    puno_reposo, raster, retrato, sudadera,
)


def hombro(tronco,hx,hy,reach,lift):
    """Centro del hombro en el plano 1920 × 1080 de la prueba."""
    ax,ay=tronco(-127-25*reach,254-.32*lift)
    ay=max(ay,hy+396-(ax-hx)**2/760)
    return ax,ay


def canesu(tronco,ax,ay):
    """Pieza de la sudadera que queda por detrás del hombro."""
    c1,c2=tronco(-70,180)
    s1,s2=tronco(-91,291)
    curva=f'M{ax-29} {ay+8} Q{ax-20} {ay-94} {c1} {c2}'
    return path(curva+f' L{s1} {s2} L{ax} {ay+41}Z',VIO)+line(curva,9)


def manga_reposo(lado,g):
    # Puño amarillo en la mano derecha del protagonista.
    t=min(1,g)
    perfil=limit(g-1)
    delta=18*lado*t
    base='M-8 259 C-16 209 58 194 72 241'
    brillo='M5 238 Q12 219 35 218 Q16 224 5 238Z'
    sombra='M-4 242 Q15 316 66 410 L53 432 Q0 313 -4 242Z'
    if perfil:
        base='M-6 275 C-16 224 58 220 72 259'
        brillo='M5 258 Q12 239 35 238 Q16 244 5 258Z'
        sombra='M-2 272 Q15 316 66 410 L53 432 Q0 313 -2 272Z'
    manga=path(base+' C91 303 105 345 127 402 Q132 449 97 453 L52 443 C16 356 2 299 '+base.split(' C')[0][1:]+'Z','url(#tela)',7)
    manga+=path(sombra,NIGHT)+path(brillo,'#925bfc')
    manga+=group(puno_reposo(lado),91,410,-18)
    manga+=group(mano_reposo(),107,457,1,-.925,.95)
    if perfil:
        return group(group(manga,0,0,0,-1,1),-44,10,-16)
    return group(manga,lado*(89-12*t)+10*t,0,0,lado*(1-.05*delta/18),1)

def modelo(g):
    cerca=manga_reposo(-1,g)
    lejos=manga_reposo(1,g) if g<2 else ''
    return piernas(g)+(lejos if g else "")+sudadera(g)+cordones(g)+(lejos if not g else "")+cerca+retrato(g)


def muestra():
    lienzo=Image.new("RGB",(2192,1230),"#f8f6ff")
    guias=ImageDraw.Draw(lienzo)
    for y in (91,371,591,831,1187):
        guias.line((91,y,2101,y),fill="#ddd6f0",width=3)
    for g,centro in enumerate((399,1120,1842)):
        figura=raster(modelo(g),(-365,-318,698,1150),1.5)
        figura=figura.resize((698,1150), Image.Resampling.LANCZOS)
        lienzo.paste(figura,(centro-365,52),figura)
    return lienzo


if __name__=="__main__":
    muestra().save(Path(__file__).with_name("modelo.png"))
