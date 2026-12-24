"""Estrellas biseladas de cinco puntas. Se animan en el espacio del muelle."""
from math import sin,cos,tau,pi
from .arte import *
from .noche import foco
from .actores import paso
from .elenco import INICIO,PLAN

def estrella():
    # Frente con crestas alternas, canto oro y reverso.
    verts=[];caras=[]
    for factor,prof in ((.86,-.14),(1.,-.052),(1.,.052),(.86,.14)):
        for j in range(10):
            ang=j*tau/10;r=factor*(.536 if j%2 else 1)
            verts.append((r*sin(ang),prof,r*cos(ang)))
    verts.extend([(0,-.294,0),(0,.294,0)])
    for i in range(10):
        j=(i+1)%10
        caras.append((40,j,i))
        caras.append((41,i+30,j+30))
    for k in (0,10,20):
        for i in range(10):
            j=(i+1)%10
            caras.append((i+k,j+k,j+k+10,i+k+10))
    ma=mat('Estrellas • núcleo','#ffb446',5.45,0,.2)
    m=malla('Estrella con relieve',verts,caras,ma)
    m.materials.append(mat('Estrellas • oro','#ff7615',1.84,.18,.27))
    for j in m.polygons:j.material_index=int(j.index>=20)
    return m

def key(ob,v,pos,t):
    ob.location=pos;ob.scale=(v,)*3
    for attr in ('location','scale','rotation_euler'):ob.keyframe_insert(data_path=attr,frame=t)
def construir(elenco):
    m=estrella()
    pm=malla('Chispa',[(.4,0,0),(0,.39,0),(-.4,0,0),(0,-.39,0),(0,0,1.1),(0,0,-1.1)],
              [(i,(i+1)%4,4) for i in range(4)]+[((i+1)%4,i,5) for i in range(4)],mat('Destello','#ffd171',3.6))
    for j,(f0,signo) in enumerate([(590,1),(638,-1),(622,1),(654,1),(670,-1)]):
        fl=foco('Luz de las palmas',(0,0,-2),'#ffac34',0,.23)
        fl.data.use_shadow=False
        piezas=[obj('Estrella • palma',m) for _ in range(2)]
        chispas=[obj('Brizna',pm) for _ in range(7)]
        for t,f in enumerate(PLAN,INICIO):
            x,y,giro,alto=elenco[j][t-INICIO]
            k=alto/1.67
            if f<f0-1 and t!=INICIO:continue
            u=(f-f0)%16
            fl.location=(x+.1*sin(giro),y-.26,.77*k)
            fl.data.energy=k*(0 if f<f0 else (36*(1-paso(u,0,9))+3))
            fl.keyframe_insert(data_path='location',frame=t)
            fl.data.keyframe_insert(data_path='energy',frame=t)
            for i,ob in enumerate(piezas):
                edad=(f-f0-16*i)%32
                vivo=f>=f0+16*i and edad<24
                altura=paso(edad,1,24)
                radio=(.091+.016*sin(pi*paso(edad,0,12)))*k
                r=radio*paso(edad,-1,3)*(1-paso(edad,16,24)) if vivo else .00001
                xx=(-1 if j==0 and f<672 else signo)*k*(.38*paso(edad,0,9)+.143*altura)
                zz=k*(.757+.825*altura+.118*paso(edad,0,9))
                ob.rotation_euler=(.11*cos(edad*.23),.24*sin(edad*.27),giro+.45*sin(edad*.35))
                key(ob,r,(x+xx*cos(giro)+.05*sin(giro),y+xx*sin(giro)-.081-.124*altura,zz),t)
            for i,ob in enumerate(chispas):
                a=tau*i/7+.057*u
                d=k*(.06+.26*paso(u,0,11))
                r=k*(.026+.009*cos(i*27))*(1-paso(u,3,13)) if f>=f0 else .00001
                ob.rotation_euler=(0,a+pi/2,giro)
                key(ob,r,(x+cos(a)*d,y-.14,.75*k+d*sin(a)+u*.006),t)
    # Cuando se suma la última vecina, pulsos de luz suben de los bordes al centro.
    for i in range(30):
        ob=obj('Estrella • coro',m if i%3 else pm)
        for t,f in enumerate(PLAN,INICIO):
            if f<674 and t!=INICIO:continue
            xx,yy,_,hh=elenco[(i%4)+1][t-INICIO]
            u=((f-674-i*.8)%24)/24
            a=paso(f,674+i*.8,687+i*.8)
            xx+=.35*(1 if xx>0 else -1)
            xx=xx*(1-u*u)+.145*sin(u*pi+i*8)
            yy+=.57+u*.44
            z=.88*hh+(2.31-.88*hh)*u+.27*sin(pi*u+i)
            ob.rotation_euler=(0,i*1.1+u,.6*sin(u*tau))
            key(ob,max(.00001,a*(.058+.033*sin(i*3.431))*sin(pi*u)),(xx,yy,z),t)
    faro=obj('Señal conjunta',m)
    for t,f in enumerate(PLAN,INICIO):
        if f<684 and t!=INICIO:continue
        faro.rotation_euler=(0,.13*sin(f*.14),.5*sin(f*.17))
        key(faro,max(.00001,.24*paso(f,684,750)),(0,.29,2.035+.06*sin(f*.14)),t)
