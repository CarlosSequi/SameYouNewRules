"""Rutas en metros, orientación, apoyos y arcos del braceo de la prueba 02."""
from math import sin, cos, pi, sqrt, radians
import numpy as np

V=lambda *a: np.array(a,float)
norm=np.linalg.norm
N=192
POSES = ((19,'Impulso'), (39,'Giro'), (63,'Frenada'), (95,'Agarre'),
         (114,'Izado'), (132,'Transporte'), (159,'Depósito'), (183,'Recuperación'))
TRAMOS = ((1,35,'Salida'), (36,48,'Giro'), (49,59,'Aproximación'),
          (60,78,'Frenada'), (79,120,'Recogida'), (121,150,'Pasos con carga'),
          (151,192,'Apoyo y suelta'))

def su(t):
    t=min(1,max(0,t))
    return t*t*(3-2*t)
def paso(f,a,b):return su((f-a)/(b-a))
def llave(f,keys):
    if f<=keys[0][0]:return keys[0][1]
    for (a,x),(b,y) in zip(keys,keys[1:]):
        if f<=b:return x+(y-x)*paso(f,a,b)
    return keys[-1][1]
def curva(f,keys):
    # Tangentes compartidas entre pasos consecutivos.
    if f<=keys[0][0]:return keys[0][1]
    for j,((a,u),(b,v)) in enumerate(zip(keys,keys[1:])):
        if f<=b:
            t=(f-a)/(b-a)
            c,w=keys[max(0,j-1)];d,z=keys[min(j+2,len(keys)-1)]
            m=(v-w)*(b-a)/(b-c)
            n=(z-u)*(b-a)/(d-a)
            return u+(v-u)*su(t)+t*(1-t)*(m*(1-t)-n*t)
    return keys[-1][1]
def normal(u):return u/max(1e-8,norm(u))
def articulacion(a,b,polo,l1,l2):
    d=norm(b-a)
    v=normal(b-a)
    q=normal(polo-v*np.dot(polo,v))
    # La pequeña flexión residual evita una inversión al extender del todo.
    t=max(1,d/(l1+l2-.003))
    r=(d*d+(l1*l1-l2*l2)*t*t)/(2*d)
    return a+r*v+q*sqrt(max(0,(l1*t)**2-r*r))

# Trayectoria entre la jamba, la baldosa de giro y la frenada.
RUTA=[(-10,-4.32,3.54),(0,-3.28,3.25),(7,-2.53,3.06),(14,-1.925,2.54),
      (21,-1.83,1.77),(28,-1.83,1.00),(35,-1.78,.23),(39,-1.648,-.155),(43,-1.375,-.37),
      (49,-.823,-.455),(56,-.1,-.427),(60,.305,-.386),(64,.629,-.357),
      (68,.710,-.351),(74,.666,-.355),(80,.698,-.338),(89,.746,-.312),
      (97,.735,-.31),(103,.755,-.311),(112,.708,-.32),(118,.689,-.34),
      (126,.862,-.368),(135,1.125,-.33),(140,1.133,-.34),
      (148,1.262,-.326),(153,1.274,-.32),(160,1.307,-.315),
      (166,1.287,-.326),(178,1.202,-.366),(186,1.235,-.348),(192,1.235,-.35)]
def raiz(f):
    return curva(f,[(t,V(x,y,0)) for t,x,y in RUTA])
def rumbo(f):
    return llave(f,[(-5,77),(4,66),(16,2),(27,0),(33,8),(42,71),(48,87),(57,88),(63,61),
                     (72,42),(89,39),(109,36),(128,50),(140,37),(154,44),(167,36),(183,8)])
def planta(f,l):
    # Apoyo completo de la suela. Los intervalos son cerrados.
    s=-1 if l=='D' else 1
    apoyos=[]
    for centro in range(-14,57,7):
        if (centro//7)%2!=(s+1)//2:continue
        pos=raiz(centro)
        a=radians(rumbo(centro))
        pos+=s*V(cos(a),sin(a),0)*.132
        apoyos.append((centro-2,centro+2,pos,.235,rumbo(centro)))
    if l=='I':
        apoyos.extend([(62,117,V(.858,-.259,0),.277,64),(127,140,V(1.21,-.254,0),.123,51),
                       (150,198,V(1.456,-.263,0),.095,44)])
    else:
        apoyos.extend([(68,126,V(.490,-.479,0),.165,40),(138,198,V(1.035,-.476,0),.117,25)])
    for i,(a,b,p,h,yaw) in enumerate(apoyos):
        if a<=f<=b:return p.copy(),0.,1.,yaw
        if a>f:
            _,c,q,_,y0=apoyos[i-1]
            u=(f-c)/(a-c)
            z=sin(pi*u)
            loc=q+(p-q)*su(u)
            loc[2]=h*z**1.25*(1+.26*cos(pi*u))
            ang=(43 if f<66 else 19)*sin(2*pi*u)*z
            return loc,ang,0.,y0+(yaw-y0)*su(u)
    raise ValueError(f)

def mezcla_fk(sh,e,w,brazo,antebrazo,t):
    # Interpolar las direcciones conserva las dos longitudes incluso en el giro.
    if t<=0:return e,w
    c=sh+.198*normal(normal(e-sh)*(1-t)+normal(brazo)*t)
    return c,c+.223*normal(normal(w-e)*(1-t)+normal(antebrazo)*t)

def carrera_frontal(f,sh,e,w,s,ritmo):
    # Compensar la fuga lateral del pasillo al bombear hacia la cámara.
    derecha=normal(V(1,(.05-sh[0])/(sh[1]+8.17),0))
    adelante=V(derecha[1],-derecha[0],0)
    paso_brazo=.5+.5*s*cos(ritmo+.16)
    paso_mano=.5+.5*s*cos(ritmo-.12)
    x=.078-.012*paso_brazo
    y=-.142+.214*paso_brazo
    brazo=s*x*derecha+y*adelante-V(0,0,sqrt(.198**2-x*x-y*y))
    # La mano cruza hacia el pecho antes de subir. El codo queda por fuera.
    u=.009+.152*paso_mano*(1.53-.53*paso_mano)
    z=-.164+.246*paso_mano
    ante=-s*u*derecha+adelante*sqrt(.223**2-u*u-z*z)+V(0,0,z)
    peso=paso(f,3,11)*(1-paso(f,33,41))
    if s==1 and 3<f<11:
        brazo=curva(f,[(3,V(-178,62,-60)),(5,V(-66,112,-149)),(7,V(67,85,-170)),
            (9,V(79,20,-180)),(11,V(81,-50,-175))])
        ante=curva(f,[(3,V(-14,-22,-221)),(5,V(79,-132,-159)),(7,V(40,-178,-129)),
            (9,V(-81,-200,3)),(11,V(-126,-160,80))])
        peso=1
    if s==1 and 33<f<40:
        # La mano exterior rodea el costado en el giro. Si apuntase
        # directamente al objetivo se perdería el antebrazo en proyección.
        brazo=curva(f,[(33,V(55,141,-130)),(35,V(36,105,-166)),
            (37,V(-8,25,-196)),(39,V(43,-15,-193)),(40,V(46,-10,-192))])
        ante=curva(f,[(33,V(12,-154,-159)),(34,V(24,-169,-144)),(36,V(123,-163,-90)),
            (38,V(185,-121,23)),(39,V(203,-76,47)),(40,V(214,-53,34))])
        peso=1
    return mezcla_fk(sh,e,w,brazo,ante,peso)
