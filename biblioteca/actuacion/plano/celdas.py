"""Empaqueta dibujos con transparencia para los planos de la escena 3D."""
from alcance import *
from math import ceil
import json
from concurrent.futures import ThreadPoolExecutor

CACHE=Path('cache')
CACHE.mkdir(exist_ok=True)
def pantalla(f):
    yield 'Luz',fondo,(0,0,0,1),(0,0,1920,1080)
    yield from capas(f)
    yield 'Maletín',maletin,(0,0,0,1),(320,840,560,340)

def pintar_celdas(item):
    n,datos=item
    vistas,claves,box=datos
    x,y,w,h=box
    cuenta=len(vistas)
    z=1.5 if n not in ('Manga','Luz','Maletín') else 1
    if n=='Manga':z=.75
    ancho=round(w*z)
    alto=round(h*z)
    cols=max(1,min(cuenta,ceil(sqrt(cuenta*alto/ancho))))
    filas=ceil(cuenta/cols)
    atlas=Image.new('RGBA',(ancho*cols,alto*filas))
    for j,d in enumerate(vistas):
        i=raster(d,box,z)
        if i.size!=(ancho,alto):i=i.resize((ancho,alto))
        atlas.paste(i,(ancho*(j%cols),alto*(j//cols)))
    file=CACHE/(n+'.png')
    atlas.save(file,compress_level=3)
    print(n,atlas.size,cuenta,flush=True)
    return dict(nombre=n,box=box,columnas=cols,filas=filas,claves=claves)

def empacar():
    objetos={}
    for f in range(1,TOTAL+1):
        for n,s,t,box in pantalla(f):
            vistas,claves,_=objetos.setdefault(n,({},[],box))
            j=vistas.setdefault(s,len(vistas))
            claves.append([*t,j])
    with ThreadPoolExecutor(max_workers=4) as pool:
        tabla=list(pool.map(pintar_celdas,objetos.items()))
    for i,n in enumerate(('Frente','Tres cuartos','Perfil provisional','Silueta')):
        cuerpo=modelo(min(i,2) if i<3 else 0)
        box=(-365,-318,698,1150)
        im=raster(cuerpo,box,1.5)
        if i==3:
            mask=im.getchannel('A')
            im=Image.new('RGBA',im.size,INK)
            im.putalpha(mask)
        im.save(CACHE/(n+'.png'))
        tabla.append(dict(nombre=n,box=box,columnas=1,filas=1,claves=[[360+i*625,350,0,1,0]]))
    (CACHE/'planos.json').write_text(json.dumps(tabla))

if __name__=='__main__': empacar()
