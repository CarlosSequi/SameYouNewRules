"""Rescate. La ruta de la lancha, el encuadre y el timón comparten el mismo reloj."""
from .estudio import *
from . import lancha,orilla,rostro
from biblioteca.muelle.luz import estrella,key
from math import hypot,sqrt
from mathutils import Euler
import numpy as np
from random import Random
PLAN=[f for a,b in lancha.TOMAS for f in range(a,b+1)]
MARCAS={160:'Hermana',310:'Bajío',448:'Demasiado lejos',765:'Los ve',818:'Virar',850:'Por babor',889:'¡Os veo!',926:'A salvo'}
AGUA=-.82
# El tercer componente de cada par es la velocidad de la tangente en metros por fotograma.
RUTA=[(160,27.7,-8.70,-.044,-.001),(310,21.5,-8.83,-.035,-.001),
      (448,17.1,-8.93,-.024,-.0002),(765,13.54,-8.98,-.019,0),
      (817,12.35,-9.02,-.029,-.001),(834,11.67,-9.25,-.052,-.038),
      (850,10.67,-10.65,-.08,-.103),(868,8.48,-12.0,-.146,-.015),
      (888,6.07,-11.05,-.094,.109),(926,4.05,-7.15,-.034,.081),
      (963,3.32,-4.18,-.022,.052),(995,2.38,-3.39,-.017,0)]
def ruta(f):
    for (a,x,y,u,v),(b,X,Y,U,V) in zip(RUTA,RUTA[1:]):
        if f<=b:
            t=(f-a)/(b-a)
            def h(p,q,i,j):return p+(q-p)*t*t*(3-2*t)+(b-a)*t*(1-t)*(i*(1-t)-j*t)
            return h(x,X,u,U),h(y,Y,v,V)
    return 2.38-(f-995)*.017,-3.39

def rumbo(f):
    x,y=ruta(f-1)
    X,Y=ruta(f+1)
    return atan2(y-Y,x-X)
def ola(x,y,f):
    return AGUA+.061*sin(y*2.15+.81*x-.112*f)+.032*sin(.5*y-2.9*x+.156*f)+.018*cos(5.1*y+1.6*x-.187*f)
def mov(f):
    x,y=ruta(f)
    z=ola(x,y,f)
    ang=rumbo(f)
    banco=-(rumbo(f+3)-rumbo(f-3))*.37
    cabeceo=.024*sin(f*.204)+.012*sin(f*.114)+.032*sin(pi*paso(f,824,883))
    return (x,y,AGUA+.75*(z-AGUA)+.018*sin(f*.245)),(.036*cos(.229*f)+banco,cabeceo,ang)
def camara(f):
    # La óptica sigue el rumbo sin copiar el cabeceo de las olas.
    if f<221 or 765<=f<850 or 889<=f<926:
        loc,(rx,ry,rz)=mov(f)
        c=lancha.camara(f)
        ojo=Vector(c[:3])
        meta=Vector(c[3:6])
        M=Euler((0,0,rz)).to_matrix()
        K=Euler((rx,ry,rz)).to_matrix()
        corta=818<=f<850
        ojo=M@ojo+Vector((loc[0],loc[1],loc[2] if corta else AGUA+.40*(loc[2]-AGUA)))
        centro=K@meta+Vector(loc) if corta else M@meta+Vector((loc[0],loc[1],AGUA+.48*(loc[2]-AGUA)))
        return (*ojo,*centro,*c[6:])
    if f<374:
        return claves(f,(310,9.1,-22.9,1.93,15.48,-8.65,.48,28,8.5),
                        (374,13.55,-21.45,3.48,14.04,-8.73,.14,30,9.3))
    if f<511:
        return claves(f,(448,18.55,-30.68,6.2,9.06,-4.84,.36,31,9),
                        (510,15.02,-32.35,6.99,8.13,-4.72,.60,31.7,9))
    if f<889:
        return claves(f,(850,11.36,-22.13,5.02,8.35,-9.12,.34,34,8.5),
                        (868,8.8,-21.34,4.35,7.66,-9.98,.45,32.4,8.8),
                        (889,4.19,-21.46,3.39,6.71,-9.37,.30,33.8,8.1))
    return claves(f,(926,-3.5,-15.5,2.87,2.0,-3.78,.53,31,6.3),
                    (965,-2.16,-12.72,2.47,1.42,-2.04,.55,36.5,6.3),
                    (995,.38,-11.92,1.98,1.07,-1.69,.55,37,5.9))

def horizonte():
    """Oleaje continuo de tres frecuencias. Cada cresta tiene dos claves de forma en cuadratura."""
    for ob in list(bpy.data.objects):
        if ob.name.startswith(('Agua ondulada','Reflejo de agua')):bpy.data.objects.remove(ob,do_unlink=True)
    oceano=mat('Estrecho • índigo','#146f9a',.15,.28,.217)
    # Franja de teselado fino por la que se desplaza el casco.
    xs=np.concatenate([np.linspace(-95,-12,56,endpoint=False),np.linspace(-12,39,280,endpoint=False),np.linspace(39,112,46)])
    ys=np.concatenate([np.linspace(-97,-18,53,endpoint=False),np.linspace(-18,5,205,endpoint=False),np.linspace(5,66,79)])
    x,y=np.meshgrid(xs,ys)
    x=x.reshape(-1);y=y.reshape(-1)
    puntos=np.stack((x,y,x*0+AGUA),1)
    u=xs.size
    caras=[(j,j+1,j+1+u,j+u) for j in range((len(ys)-1)*u) if j%u!=u-1]
    agua=obj('Bahía',malla('Marea',puntos.tolist(),caras,oceano,True))
    agua.shape_key_add(name='Nivel')
    for j,(delta,a,fase) in enumerate([(2.15*y+.81*x,.061,-.112),(.5*y-2.9*x,.032,.156),(5.1*y+1.6*x+pi/2,.018,-.187)]):
        for i in [0,1]:
            k=agua.shape_key_add(name=f'Onda {j+1} {i+1}',from_mix=False)
            k.slider_min=-1.
            p=puntos.copy()
            p[:,2]+=a*np.sin(delta+pi/2*i)
            k.data.foreach_set('co',p.astype(np.float32).reshape(-1))
            for f in range(157,1002,3):
                k.value=cos(f*fase-i*pi/2);k.keyframe_insert(data_path='value',frame=f)
    rng=Random(81)
    colores=[mat('Centella • '+str(j),c,e) for j,(c,e) in enumerate((('#469fb9',.43),('#68c9e7',.76),('#b5eeff',.85),('#ffa756',1.31)))]
    for j in range(1350):
        x=rng.uniform(-21,45);y=rng.uniform(-20,17)
        if abs(x)<2.78 and y>-2:continue
        oro=(y>3 and abs(sin(1.3*x))<.32 or y>-4 and abs(abs(x)-2.38)<.35)
        r=rng.uniform(.064,.48)
        bola('Reflejo', (x,y,AGUA+rng.uniform(-.041,.079)),(r,.017+r*.027,.012),colores[-1] if oro else rng.choice(colores[:3]),6)
    # Continuar la costa por detrás de los ángulos de seguimiento.
    montes=[mat('Loma azul '+str(i),c,.38) for i,c in enumerate(('#264879','#2b5486','#315387'))]
    for j in range(45):
        a=tau*j/45
        bola('Acantilado lejano',(9+66*cos(a),61*sin(a),-2.8),(9,9,rng.uniform(3.9,10.4)),rng.choice(montes),12)
    for j in range(170):
        a=rng.uniform(0,tau)
        bola('Cielo abierto',(12+71*cos(a),71*sin(a),rng.uniform(6,21)),rng.uniform(.016,.052),bpy.data.materials['Firmamento '+str(j%3)],6)
    # Reflejos fríos y contraluz sobre las puntas del arrecife.
    noche.foco('Luz de las olas',(9,-12,4.5),'#6eaaff',170,6,(9,-8.7,0),'AREA').data.use_shadow=False
    noche.foco('Borde del bajío',(7,-6,3),'#89e9ff',155,3,(8,-8,0),'AREA').data.use_shadow=False

ROCAS=[(8.43,-8.81,1.08,2.52),(9.41,-8.23,.86,1.20),(7.13,-9.41,.84,1.36),
       (6.39,-9.06,.53,.66),(9.57,-9.1,.48,.64),(7.65,-9.79,.44,.49),(8.44,-9.89,.35,.42)]
def bajio():
    rng=Random(161)
    colores=[mat('Basalto • '+str(i),c,.18,.12,.43) for i,c in enumerate(('#182047','#293556','#485d8d','#527496','#2f3e70','#7cb6d2'))]
    sal=mat('Azúcar del mar','#89deff',.92)
    for j,(x,y,r,h) in enumerate(ROCAS):
        n=8
        perfil=[(cos(i*tau/n)*rng.uniform(.88,1.19),sin(i*tau/n)*rng.uniform(.82,1.07)) for i in range(n)]
        verts=[]
        for z,ancho in [(-.23,1.1),(.26,.89),(.82,.52),(1,.19)]:
            for px,py in perfil:
                verts.append((r*(ancho*px+.28*z),r*ancho*py, h*(z+rng.uniform(-.094,.079))))
        caras=[]
        for k in (0,n,n*2):
            for i in range(n):
                b=k+(i+1)%n
                caras.extend([(k+i,b,k+i+n),(b,b+n,k+i+n)])
        caras.append(tuple(range(3*n,4*n)))
        m=malla('Piedra de lava',verts,caras,colores[0])
        for c in colores[1:]:m.materials.append(c)
        for pol in m.polygons:
            pol.material_index=(rng.choice([0,1,1,2,4]) if pol.normal.x>.02 else rng.choice([1,2,3,4])) if pol.normal.z<.68 else rng.choice([3,5])
        obj('Diente de roca',m,(x,y,AGUA))
        for k in range(3):
            arco=[]
            for i in range(16):
                a=tau*(k+i/18)/3
                arco.append((x+1.13*r*cos(a),y+1.04*r*sin(a),AGUA+.026+.052*sin(6*a+j)))
            tubo('Mar roto',arco,.028*r,sal,5)
        for i in range(12):
            a=rng.uniform(-pi,.1)
            gota=bola('Rocío',(0,0,0),.035,sal,6)
            for f in range(160,998,2):
                k=((f+i*8+j*4)%18)/18
                d=r*(.94+.5*k)
                z=.075+r*(.26+.18*sin(i+j))*4*k*(1-k)
                gota.location=(x+d*cos(a),y+d*sin(a),AGUA+z)
                gota.scale=(.023*r,.031*r,(.07+.048*cos(i))*r*sin(k*pi))
                gota.keyframe_insert(data_path='location',frame=f)
                gota.keyframe_insert(data_path='scale',frame=f)

def navegacion():
    barco=lancha.construir()
    for f in PLAN:
        barco.location,barco.rotation_euler=mov(f)
        barco.keyframe_insert(data_path='rotation_euler',frame=f)
        barco.keyframe_insert(data_path='location',frame=f)
    base=obj('Estela',None)
    for f in PLAN:
        x,y=ruta(f)
        base.location=(x,y,AGUA)
        base.rotation_euler.z=rumbo(f)
        base.keyframe_insert(data_path='location',frame=f)
        base.keyframe_insert(data_path='rotation_euler',frame=f)
    espuma=mat('Estela • blanco','#b9efff',.97)
    mar=mat('Estela • verde','#44bfd4',.66)
    luz=mat('Estela • nata','#edfcff',1.18)
    rng=Random(601)
    for lado in (-1,1):
        for i in range(6):
            def punto(t):
                x=-1.98+.49*i+.263*t+i*.08
                y=.16+.55*(1-max(0,1-(x+2)/2.13)**2)+i*.014
                return (x,lado*y,.045+.042*cos(x*5))
            o=tubo('Filete de agua',[punto(j/8) for j in range(9)],.033,espuma,5)
            o.parent=base
        for i in range(36):
            gota=bola('Espuma',(0,0,0),1,rng.choice([mar,espuma,espuma,luz]),8)
            gota.parent=base
            d=rng.uniform(0,1)
            largo=rng.uniform(.064,.31)
            r=rng.uniform(.012,.036)
            for f in range(160,999,3):
                u=(d+f*.023)%1
                x=-2.18+6.84*u
                y=.07+.65*(1-max(0,1-(x+2.18)/2)**2)+.32*u+.23*sin(i)*(u+.06)
                z=.017+(.043+.046*cos(i))*sin(13*u+i)+.028*sin(f*.14+i)
                a=sin(pi*u)**.52
                gota.location=(x,lado*y,z);gota.scale=(largo*a,1.52*r*a,r*a)
                gota.keyframe_insert(data_path='location',frame=f)
                gota.keyframe_insert(data_path='scale',frame=f)
        for i in range(23):
            ob=bola('Rocío de proa',(0,0,0),1,rng.choice([mar,espuma,luz]),6)
            ob.parent=base
            dur=rng.randrange(12,21)
            for f in range(160,998,2):
                u=((f+i*7)%dur)/dur
                v=sin(u*pi)
                k=.71+.98*sin(paso(f,815,920)*pi)
                x=-2.05+.31*cos(i)+(1.16+.56*cos(i*67))*u
                y=.26+.33*u+.31*v+.1*cos(i*45)
                r=k*(.013+.009*(1+sin(i)))*v
                ob.location=(x,lado*y,.03+.36*k*v*(.59+.28*cos(i)))
                ob.scale=(r*.88,r,r*1.35)
                ob.keyframe_insert(data_path='location',frame=f);ob.keyframe_insert(data_path='scale',frame=f)
    return barco

def faro_humano():
    m=estrella()
    # La tercera estrella del protagonista conserva su edad al pasar al plano de la bahía.
    ultima=obj('Se pierde en la distancia',m)
    for f in [160,447,*range(448,467),995]:
        u=f-442
        key(ultima,max(.00001,orilla.pulso(u) if 448<=f<466 else 0),orilla.posicion(u),f)
    # Luz del grupo sobre el extremo del pantalán. Las estrellas nacen de las manos.
    for j,(x,y,alto) in enumerate(actores.LOCAL):
        for i in range(4):
            ob=obj('Señal al agua',m)
            key(ob,.00001,(x,y,.78),764)
            for f in range(765,996,2):
                u=((f+7*i+11*j)%27)/27
                a=(.135+.054*cos(i*53))*sin(pi*u)**.7*(1-paso(f,973,994))
                ob.rotation_euler=(0,.36*sin(f*.14+i),.42*sin(f*.21+j))
                key(ob,max(.00001,a),(x+.46*sin(i*9+f*.06),y-.23-u*.34,.51*alto+(1.45+.53*sin(i*5+j))*u),f)
    señal=obj('Faro de palmas',m)
    key(señal,.00001,(0,0,1.9),764)
    for f in range(765,996):
        señal.rotation_euler=(0,.16*cos(f*.17),.37*cos(f*.12))
        key(señal,max(.00001,(.32+.045*sin(f*.35))*(1-paso(f,971,991))),(0,.2,2.1+.055*sin(.14*f)),f)
    for i,lc in enumerate([(-1,0,1.78),(1,0,1.78)]):
        fl=noche.foco('Luz de llegada',lc,'#ffb341',0,.52)
        fl.data.use_shadow=False
        for f,v in [(160,0),(764,0),(765,110),(955,85),(988,0)]:
            fl.data.energy=v;fl.data.keyframe_insert(data_path='energy',frame=f)
    # Las luces lejanas pertenecen al muelle. En el giro guían el canal por fuera de las rocas.
    pasos=[(10.49,-11.89),(9.48,-12.58),(8.44,-12.91),(7.22,-12.66),(6.1,-11.92),(5,-10.9),
            (4.39,-9.6),(3.96,-8.44),(3.43,-7.12),(2.98,-6.02),(2.72,-5.1),(2.05,-4.26),
            (1.3,-3.65),(.64,-2.86)]
    for i,(x,y) in enumerate(pasos):
        ob=obj('Baliza de luz',m)
        if i%2==0:
            fl=noche.foco('Reflejo de la baliza',(x,y,AGUA+.27),'#ffb036',0,.14)
            fl.data.use_shadow=False
            fl.data.keyframe_insert(data_path='energy',frame=764)
        key(ob,.00001,(x,y,AGUA),764)
        for f in range(765,996,2):
            u=(f+i*3)%23
            a=sin(pi*u/23)**.69*paso(f,800,860)*(1-paso(f,954,985))
            a*=paso(hypot(x-ruta(f)[0],y-ruta(f)[1]),1.83,2.72)
            ob.rotation_euler=(0,.28*sin(u*.18+i),.3*sin(u*.28))
            key(ob,max(.00001,.21*a),(x,y,AGUA+.35+.16*sin(.145*f+i)),f)
            if i%2==0:
                fl.data.energy=19*a
                fl.data.keyframe_insert(data_path='energy',frame=f)
    # Contraplano de la piloto. Las luces que ve llegan de la izquierda.
    for i in range(6):
        ob=obj('Primera señal',m)
        key(ob,.00001,(0,0,-1),764)
        for f in range(765,820):
            x,y=ruta(f)
            u=((f+4*i)%24)/24
            a=.124*sin(pi*u)**.7*(1-paso(f,795,817))
            ob.rotation_euler=(0,.21*cos(i+u*5),.41*sin(u*4+i))
            key(ob,max(.00001,a),(x-1.6+.7*(i%3)/2+.13*sin(i+u*4),y+.49+.14*i,
                   AGUA+.94+u*1.15+.073*cos(i)),f)

if __name__=='__main__':
    print('Inicio',time.time())
    s=crear('La bahía',160,995,9)
    grupo(s,'04 • Estrecho',horizonte)
    grupo(s,'05 • Rocas',bajio)
    poses=grupo(s,'06 • Travelling',lambda:trayectoria(s,PLAN,camara))
    grupo(s,'07 • Desde tierra',lambda:reparto(poses))
    grupo(s,'08 • Lancha',navegacion)
    grupo(s,'09 • Señal',faro_humano)
    grupo(s,'10 • Viraje',lambda:rostro.montar(poses,mov))
    print('Objetos',len(bpy.data.objects),time.time())
    filmar(s,'Bahia',PLAN,MARCAS)
