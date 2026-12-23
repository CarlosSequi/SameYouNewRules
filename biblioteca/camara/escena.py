"""El protagonista conserva la actuación de la 02 hasta el último fotograma común."""
import math
from functools import lru_cache
from biblioteca.identidad.dibujo import (group as g, rect, path, oval, line, retrato, rasgos,
    cabeza, INK, EYE, cut, raster, svg)
from biblioteca.expresion.pestanas import ojo
from biblioteca.movimiento.plano.dibujo import uv, escala, pose, piezas
from biblioteca.movimiento.acciones import llave, paso, curva, V, normal, norm, articulacion
from biblioteca.entornos.consigna import ABIERTO, alfa, fondo, mostrador, timbre, caja, luz, t, pintura
from .camara import FPS, N, dirigida
from biblioteca.reparto.reparto import encargada, pulso
from PIL import Image,ImageDraw,ImageFilter

def remate(f):
    # La mirada se escapa hacia el botón. El cuerpo sigue después, pies plantados.
    pp=pose(192)
    k=lambda *keys:llave(f,keys)
    tira=k((204,0),(208,.38),(213,1),(219,.54),(226,.67),(241,.48),(249,.67),(264,.58))
    encoge=k((202,0),(205,-.023),(211,.056),(217,-.020),(225,.009),(240,-.022),(252,-.01),(264,-.027))
    gira=k((205,0),(212,.75),(216,1),(223,.87),(240,.82),(251,.98),(264,.77))
    ang=math.radians(-1-12*tira)
    pp['incl']=math.degrees(ang)
    pp['giro']+=36*gira
    pp['ang']+=k((201,0),(205,4),(211,-12),(216,4),(224,-3),(231,-2),(240,13),(248,0),(255,6),(264,4))
    pp['pelvis']=V(*pp['pelvis'])+V(-.047*tira,0,encoge)
    pp['torso']=pp['pelvis']+V(.376*math.sin(ang),0,.376*math.cos(ang))
    pp['cabeza']=pp['pelvis']+V(.85*math.sin(ang),-.022,.85*math.cos(ang))
    # La altura se limita por las dos cadenas de apoyo y se recalcula cada rodilla.
    disps={}
    for l in 'DI':
        disps[l]=V(*pp['cadera'+l])+V(-.047*tira,0,encoge)
    exceso=max(max(0,norm(pos-pp['pie'+l])-.64) for l,pos in disps.items())
    for k0 in ('pelvis','torso','cabeza'):pp[k0][2]-=exceso*1.04
    for l,s in [('D',-1),('I',1)]:
        hip=disps[l]-V(0,0,exceso*1.04)
        pp['cadera'+l]=hip
        pp['rodilla'+l]=articulacion(hip,V(*pp['pie'+l]),V(.14+.22*s,-.99,0),.32,.322)
        delta=pp['torso']-pose(192)['torso']
        sh=V(*pp['hombro'+l])+delta+V(-s*.044*gira,s*.08*gira,s*.053*tira+.026*tira)
        e0=V(*pp['codo'+l])-pp['hombro'+l]
        w0=V(*pp['mano'+l])-pp['codo'+l]
        tension=k((205,0),(213,1),(221,.57),(234,.53),(246,.63),(257,.22),(264,.27))
        izq=l=='I'
        if izq:
            # Al ser descubierto recoge la mano libre contra el pecho.
            tension=k((205,0),(214,1),(221,.82),(231,.91),(241,.80),(251,.87),(264,.79))
        up=normal(V(.39 if izq else -.92,-.13,-1))
        fore=normal(V(-.82 if izq else -.58,-.35,.32 if izq else -.83))
        e=sh+normal(e0*(1-tension)+.198*up*tension)*.198
        w=e+normal(w0*(1-tension)+.223*fore*tension)*.223
        pp['hombro'+l],pp['codo'+l],pp['mano'+l]=sh,e,w
    return pp

def susto(f):
    k=lambda *keys:llave(f,keys)
    giro=k((192,.12),(204,.12),(212,1),(239,.96),(245,.76),(251,1),(264,.95))
    dx=k((192,0),(202,0),(206,53),(213,32),(231,30),(235,16),(242,17),(246,40),(258,30))
    dy=k((202,0),(206,22),(211,16),(215,-22),(230,-16),(235,29),(242,30),(246,-20),(260,-16))
    op=k((192,1),(196,.84),(199,.04),(202,.05),(205,1.08),(211,1.20),(222,1.04),(237,.81),(241,.04),(243,.04),(246,1),(260,.85))
    altura=k((192,4),(201,3),(206,21),(210,24),(216,18),(229,4),(240,-7),(245,18),(251,15),(264,8))
    sonrisa=k((192,1.25),(204,1.25),(209,0),(224,-.22),(236,-.65),(243,-.74),(249,.7),(260,.91))
    boca=k((192,.67),(198,.86),(204,.67),(211,1.22),(216,1.04),(225,.49),(231,0),(245,0),(251,.79),(264,.51))
    ancho=k((192,1.04),(203,1.1),(209,.48),(217,.61),(226,.41),(241,.77),(252,1.31),(264,1.26))
    rojo=k((215,0),(238,.23),(252,1))
    cara,gorra=cabeza(giro)
    rubor,ojos,cejas,b=rasgos(giro,dx=dx,dy=dy,abierto=op,alza=altura,
        desnivel=k((192,12),(207,1),(216,-14),(228,6),(240,-9),(252,18),(264,14)),
        inclina=k((192,-7),(206,-11),(219,-3),(242,7),(250,-16)),
        sonrisa=sonrisa,labios=boca,ancho=ancho,dientes=k((203,1),(207,0),(245,0),(251,1)),
        rojo=rojo,dibujar_ojo=ojo)
    # Acento corto para leer la sorpresa también a tamaño reducido.
    n=k((206,0),(209,1),(214,.86),(218,0))
    acento=''
    if n:
        for i in (-1,0,1):
            d=f'M{253+(f-206)*2} 0 h{n*(34 if i else 61)}'
            acento+=g(line(d,18*n,'#8e422d')+line(d,10*n,'#ffec7c'),0,0,i*17-19)
    gota=''
    n=k((243,0),(250,1.13),(253,1),(264,1))
    if n:
        d=path('M0 -24 C-3 -14 -18 2 -17 12 C-16 32 17 32 17 11 Q16 0 0 -24Z','#72ddeb',4.6)
        d+=line('M-8 9 Q-11 13 -6 16',5,'#fff')
        gota=g(d,-141,8+paso(f,249,264)*65,8,n)
    return cara+gorra+rubor+ojos+cejas+b+gota+acento

def protagonista(f):
    pp=pose(f) if f<=192 else remate(f)
    actor=[]
    for n,ancla,d in piezas(f,pp,caja):
        if f>192 and n=='Cara':d=g(susto(f),0,0,pp['ang'],escala(pp['pelvis'])*.00188)
        if 'id="sombra"' in d:
            d=d.replace('id="sombra"',f'id="sombra{n}"').replace('url(#sombra)',f'url(#sombra{n})')
        actor.append(g(d,*uv(pp[ancla])))
    return ''.join(actor)

def acentos(f):
    a=''
    for j in range(19):
        x=73+(57.2*j)%722+14*math.sin(f*.025+5*j)
        y=124+((j*193)%599)+f*.16+10*math.cos(j+.017*f)
        a+=alfa(oval(x,y,1.3+j%3,1.3+j%3,'#fffada'),.31+.3*math.sin(f*.052+j))
    k=paso(f,62,70)*(1-paso(f,70,78))
    if k:
        xx,yy=1428,544
        a+=luz(xx,yy,58,58,k*.9)
        a+=g(path('M0 -23 Q2 -1 19 0 Q1 3 0 24 Q-2 2 -19 0 Q-1 -3 0 -23Z','#fffccc'),xx,yy,3*f,k)
    return a

def capa(nombre,dibujo):
    return f'<g id="{nombre}">{dibujo}</g>'

def accion(f,con_paleta=True):
    # Superficie a Z=0,88. El asa se dibuja entre las capas del guante.
    a=pintura() if con_paleta else ''
    if f>=148:
        a+=capa('Encargada',cut('bordeMesa',rect(1173,-115,1155,703,0,'black'),encargada(f)))
    a+=capa('Timbre',timbre(pulso(f),f-203))
    a+=capa('Protagonista_y_maletin',protagonista(f))+capa('Particulas',acentos(f))
    if f<58:
        # La luz de la puerta también cae sobre el personaje al atravesarla.
        a+=luz(322,249,371,375,.125*(1-paso(f,29,52)))
    return a

def plano(f):
    return capa('Interior',fondo())+capa('Mostrador',mostrador())+accion(f,False)

@lru_cache(maxsize=3)
def decorado(foco):
    # El desenfoque depende del encuadre.
    img=raster(fondo(),ABIERTO,1.5).convert('RGB')
    img=img.filter(ImageFilter.GaussianBlur(radius=foco*1.5))
    tabla=raster(pintura()+mostrador(),ABIERTO,1.5)
    img.paste(tabla,(0,0),tabla)
    return img

def cuadro(f,vista='dirigida',ancho=1920,calidad=1.35):
    box=ABIERTO if vista=='abierto' else dirigida(f)
    x,y,w,h=box
    escena=decorado(.88 if w>=1600 else (3.4 if w<600 else 2.45))
    desde=((x+64)*1.5,(y+120)*1.5,(x+w+64)*1.5,(y+h+120)*1.5)
    actor=raster(accion(f),box,ancho*calidad/w)
    li=escena.resize(actor.size,Image.Resampling.BICUBIC,box=desde)
    li.paste(actor,(0,0),actor)
    return li.resize((ancho,ancho*9//16),Image.Resampling.LANCZOS)
