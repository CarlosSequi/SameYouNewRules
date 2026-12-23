"""Verifica el movimiento de los dos segmentos, los recortes y el espacio al asa."""
from alcance import *
from PIL import ImageChops,ImageFilter
from collections import defaultdict
s=defaultdict(list)
ventana=(270,660,730,420)
obj=raster(maletin,ventana).getchannel('A')
top=obj.getbbox()[1]
cerca=obj.filter(ImageFilter.MaxFilter(35))
longitudes=[]
huecos=[]
for f in range(1,TOTAL+1):
    p,_,a,e,w=pose(f)
    longitud=hypot(a[0]-e[0],a[1]-e[1])+hypot(w[0]-e[0],w[1]-e[1])
    longitudes.append(longitud)
    assert 300-1e-6 <= longitud <= 315+1e-6,(f,longitud)
    if 62<=f<=76: assert abs(w[0]-776)<.01,(f,w)
    for n,d,t,b in capas(f):
        l,u,ancho,h=b
        im=raster(d,(l-30,u-30,ancho+60,h+60),.5)
        x,y,X,Y=im.getbbox()
        if x<16 or y<16 or X>(ancho+60)/2-16 or Y>(h+60)/2-16:s[n].append(f)
        if n in ('Guante','Manga','Puño'):
            brazo=raster(group(d,*t),ventana).getchannel('A')
            if ImageChops.multiply(brazo,obj).getbbox():s['Contacto '+n].append(f)
            if ImageChops.multiply(brazo,cerca).getbbox():s['Cerca '+n].append(f)
            if n=='Guante' and 49<=f<=82:
                huecos.append((top-brazo.getbbox()[3],f))
print('Hombro a muñeca pasando por el codo',min(longitudes),max(longitudes))
print('Distancia vertical F049 a F082',min(huecos),'F069',huecos[69-49])
print('Incidencias en los',TOTAL,'fotogramas',dict(s))
assert not s
