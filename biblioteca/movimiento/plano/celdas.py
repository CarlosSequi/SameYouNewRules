"""Empaquetado de los dibujos por pieza para el visor de Blender."""
from .dibujo import CACHE, piezas, raster
from math import sqrt
from PIL import Image
import math, json
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
C=CACHE
def atlas(item):
    n,(bone,planes,idx)=item
    factor=1.25 if n=='Cara' else (2 if n in ('PuñoI','Barra','Palma','DedosI','Maleta') else 1.15)
    if n=='Maleta':factor=4
    if n in ('Peso','ApoyoI','ApoyoD','Contacto'):factor=1
    caja=(-282,-388,564,720) if n=='Tronco' else (-268,-256,536,536)
    imagenes=[];origen=[]
    for d in planes:
        if not d:
            im=Image.new('RGBA',(2,2))
            origen.append([0,0])
        else:
            im=raster(d,caja,factor)
            bb=im.getbbox() or (50,50,51,51)
            assert bb[0]>1 and bb[1]>1 and bb[2]<im.width-1 and bb[3]<im.height-1,(n,bb,len(imagenes))
            origen.append([caja[0]+(bb[0]-4)/factor,caja[1]+(bb[1]-4)/factor])
            im=im.crop((bb[0]-4,bb[1]-4,bb[2]+4,bb[3]+4))
        imagenes.append(im)
    w=max(i.width for i in imagenes);h=max(i.height for i in imagenes)
    cols=min(len(planes),math.ceil(sqrt(len(planes)*h/w)))
    rows=math.ceil(len(planes)/cols)
    total=Image.new("RGBA",(w*cols,h*rows))
    for j,im in enumerate(imagenes):
        total.paste(im,((j%cols)*w,(j//cols)*h))
    print(n,total.size,flush=True)
    total.save(C/('c_'+n+'.png'),compress_level=2)
    return dict(nombre=n,ancla=bone,filas=rows,columnas=cols,w=w/factor,h=h/factor,
        claves=[[*origen[j],z,j] for z,j in idx])
if __name__=='__main__':
    data=json.loads((C/'resuelto.json').read_text())
    tablas={}
    for f,p in enumerate(data,1):
        planos=list(piezas(f,p))
        if not any(n=='Palma' for n,a,d in planos):planos.append(('Palma','manoI',''))
        for z,(n,a,d) in enumerate(planos):
            b,planes,idx=tablas.setdefault(n,(a,{},[]))
            j=planes.setdefault(d,len(planes))
            idx.append((z,j))
    with ThreadPoolExecutor(max_workers=3) as pool:
        out=list(pool.map(atlas,tablas.items()))
    (C/'celdas.json').write_text(json.dumps(out))
