"""Carrera en el eje -Y del muelle. El reloj comienza en el primer apoyo, T0."""
from math import sin,cos,pi,sqrt,atan2
from biblioteca.personajes05.figuras import forma,sudadera,cordones,brazos,V,g,tramo,zapatilla,r,l,paso,ac
from biblioteca.identidad.dibujo import render
from pathlib import Path
import numpy as np
U=1.67/1118
FONDO=(-400,-880,800,1060)
PIERNA=(-232,-512,464,568)
BASE=Path('cache/carrera').resolve()
CEL=BASE/'celdas'
N=89
# Tiempo, distancia a la marca de llegada, velocidad de salida de la clave (m/f).
RECORRIDO=[(0,11.67,-.132),(14,9.55,-.176),(40,4.78,-.187),(56,1.91,-.164),(66,.38,-.118),(72,.021,-.021),(76,-.019,0),(84,0,0)]
def avance(t):
    if t<0:return RECORRIDO[0][1]+RECORRIDO[0][2]*t
    for (a,y,u),(b,z,v) in zip(RECORRIDO,RECORRIDO[1:]):
        if t<=b:
            k=(t-a)/(b-a)
            return y+(z-y)*k*k*(3-2*k)+(b-a)*k*(1-k)*(u*(1-k)-v*k)
    return 0.

def marca(h,i):
    if h>=66:return (.145*i, .039 if i>0 else 0.)
    return (i*(.099+.018*paso(h,48,60)),avance(h+1.50))
def suela(t,i):
    # La fase de apoyo es una constante espacial, incluida la última frenada.
    d=(t-(6 if i==1 else 0))%12
    h=t-d
    a,b=marca(h,i)
    if h>=66:return a,b,0.,0.,66 if i==1 else 72
    if d<=3:return a,b,0.,0.,h
    c,e=marca(h+12,i)
    # Talón que se recoge, rodilla al frente y extensión antes de plantar.
    u=(d-3)/9
    curva=.79*u*u*(3-2*u)+.21*u
    y=b+(e-b)*curva
    x=a+(c-a)*curva+i*.018*sin(u*pi)
    # Se escala la recogida con la longitud del último paso.
    k=.65 if h==60 else 1.
    z=(.0,.0,.0,.0,.092,.196,.231,.222,.176,.128,.113,.077)[d]*k
    rot=(0,0,0,0,-6,-10,-12,-12,-7,0,4,3)[d]*i*k
    return x,y,z,rot,None

def postura(t):
    # La pelvis cede a la carga y alcanza el ápice durante el vuelo.
    k=1-paso(t,62,74)
    z=.565+k*(-.033-.049*cos((t-1.42)*pi/3))-.064*ac(t,68,4)-.046*ac(t,73,4)+.011*ac(t,79,4)
    x=-.022*cos((t-1.45)*pi/6)*k+.018*ac(t,69,4)
    return x,avance(t),z

def gesto(t):
    f=t+220
    cara,giro=forma(f)
    ciclo=(t-.55)*pi/6
    torso=sudadera(giro)+cordones(giro,3,17*sin(ciclo))
    brazos2d=brazos(f,0,correr=ciclo+pi/2)
    return g(torso+brazos2d+cara,0,-440)

def dibujar(t,cam):
    pos=postura(t)
    x,y,z=pos
    cx,cy,cz=cam
    giro=atan2(cx-x,y-cy)
    # El torso queda delante de las perneras, con idéntica proyección desde el objetivo.
    k=1-.57/(y-cy)
    torso=[a+k*(b-a) for a,b in zip(cam,pos)]
    partes=[]
    for i in [-1,1]:
        ux,uy,uz,rot,h=suela(t,i)
        cadera=np.array([x+i*.105*cos(giro),y+i*.105*sin(giro),z])
        tobillo=np.array([ux,uy,uz+.047])
        v=tobillo-cadera
        largo=np.linalg.norm(v)
        frente=np.array([i*.115,-1.,0])
        frente-=np.dot(frente,v)*v/largo**2
        flexion=sqrt(max(0,(.566**2-largo**2)*.25))
        rodilla=(cadera+tobillo)/2+frente/np.linalg.norm(frente)*flexion
        # Cada pierna se dibuja en el plano vertical de su propia suela.
        # Una recta trazada desde la cámara mantiene rodilla y cadera en su proyección exacta.
        def punto(w):
            m=(uy-cy)/(w[1]-cy)
            return V((cx+(w[0]-cx)*m-ux)/U,-(cz+(w[2]-cz)*m-uz)/U)
        a,b=punto(cadera),punto(rodilla)
        # Termina el vaquero en el interior del zapato sin sobresalir bajo la suela.
        # Acortar en proyección la tibia oculta al plegarse el talón.
        # El bajo del pantalón siempre queda dentro del cuello de la zapatilla.
        b[1]=min(b[1],-83.)
        pantalón=tramo(a,b,V(0,-71),46,False)
        bota=r(-47,-79,94,83,10,'#282147',6)+zapatilla()
        zapato=g(bota,0,-19,rot,-i,1)
        if uz>0 and t%12 in (4,5,6,7,10,11,0,1):
            # Costura de la rodilla en el escorzo.
            pantalón+=g(l('M-29 1 Q-2 -10 23 0',4,'#282147'),*b,i*11)
        partes.append(dict(i=i,xyz=(ux,uy,uz+.002),apoyo=h,largo=float(largo),rodilla=rodilla.tolist(),
                           dibujo=pantalón+zapato))
    return dict(pos=pos,torso=torso,k=k,giro=giro,dibujo=gesto(t),partes=partes)

def celdas(t,cam):
    datos=dibujar(t,cam)
    for nombre,caja,d,zoom in [('Pecho',FONDO,datos.pop('dibujo'),1.24)] + [
           ('Pie'+str(j),PIERNA,par.pop('dibujo'),1.52) for j,par in enumerate(datos['partes'])]:
        (CEL/f'{nombre}_{t:04d}.png').write_bytes(render(d,caja,zoom))
    return datos
