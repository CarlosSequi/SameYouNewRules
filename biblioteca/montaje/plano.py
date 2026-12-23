"""Montaje B aplicado a una acción nueva. Enfoque y encuadre en 16:9."""
from .accion import *


def ventana(f):
    if f<73:
        x,y,w=interpola(f,(1,-63,43,1670),(29,-57,34,1680),(59,433,67,1670),(72,531,71,1660))
    elif f<109:
        x,y,w=interpola(f,(73,469,142,1256),(107,543,133,1170))
    elif f<182:
        x,y,w=interpola(f,(109,816,-22,1410),(142,973,2,1260),(167,1040,52,1115),(182,1042,53,1110))
    elif f<259:
        x,y,w=interpola(f,(182,939,8,1254),(199,705,9,1470),(222,352,-21,1840),(258,377,-17,1817))
    elif f<309:
        x,y,w=interpola(f,(259,1439,32,797),(309,1461,48,773))
    elif f<375:
        x=baile(f)[0][0]-378
        y,w=interpola(f,(309,130,916),(330,115,940),(369,38,1164))
        x-=paso(f,341,373)*56
    elif f<419:
        x,y,w=(1626,119,612)
    elif f<486:
        x,y,w=interpola(f,(419,930,9,1270),(440,939,11,1270),(473,1063,37,1100))
    elif f<531:
        x,y,w=interpola(f,(480,1059,363,579),(500,1058,342,599),(514,1048,292,605),(530,1034,366,584))
    elif f<631:
        x,y,w=interpola(f,(531,737,14,1489),(560,739,14,1491),(610,742,16,1485),(631,850,17,1374))
    elif f<678:
        x,y,w=interpola(f,(631,1620,117,617),(663,1670,136,568))
    elif f>=716:
        x,y,w=interpola(f,(716,1053,186,669),(744,1067,195,655))
    else:
        x,y,w=interpola(f,(678,899,218,825),(701,871,161,852),(714,843,154,879),(744,837,145,885))
    x=min(x,2239-w)
    return x,y,w,w*9/16

def cuadro(f,ancho=1920,calidad=1.22,box=None):
    if box is None:box=ventana(f)
    x,y,w,h=box
    escena=decorado(.88 if w>=1550 else (3.4 if w<845 else 2.45))
    desde=((x+64)*1.5,(y+120)*1.5,(x+w+64)*1.5,(y+h+120)*1.5)
    actor=raster(accion(f),box,ancho*calidad/w)
    li=escena.resize(actor.size,Image.Resampling.BICUBIC,box=desde)
    li.paste(actor,(0,0),actor)
    return li.resize((ancho,ancho*9//16),Image.Resampling.LANCZOS)
