"""Tres intentos y el epílogo. La estrella de F442 cruza el corte de F448."""
from .estudio import *
from biblioteca.muelle.luz import estrella,key
PLAN=list(range(374,448))+list(range(996,1057))
MARCAS={374:'Una sola persona',386:'Una estrella',414:'Otra',442:'De cerca',996:'Regreso',1018:'Para ti'}

def camara(f):
    if f<996:
        return claves(f,(374,.82,-2.62,1.05,.05,0,1.135,46,3.8),
                        (416,.04,-2.88,1.17,.23,0,1.14,44,3.3),
                        (448,-.48,-2.46,1.27,.23,.01,1.17,40,3.1))
    return claves(f,(996,-.42,-2.89,1.16,.19,0,1.09,45,2.7),
                    (1019,-.08,-2.62,1.08,.23,0,1.15,44,2.85),
                    (1048,.26,-2.35,1.24,.165,.015,1.21,45,2.6),
                    (1056,.28,-2.34,1.25,.162,.015,1.215,45,2.6))

def posicion(u):
    v=paso(u,0,23)
    return (.43*paso(u,0,9)+.162*v, -.115-.16*v, .762+.796*v+.084*paso(u,1,7))

def pulso(u):
    return (.113+.028*sin(pi*paso(u,0,12)))*paso(u,-1,3)*(1-paso(u,16,24))

def intento():
    m=estrella()
    clave=obj('Una estrella',m)
    aura=noche.foco('Luz de las palmas',(0,0,-2),'#ffb545',0,.19)
    aura.data.use_shadow=False
    brillo=mat('Estelas • marfil','#ffe385',4.45)
    particulas=[bola('Destello',(0,0,0),1,brillo,8) for j in range(14)]
    for f in PLAN:
        edad=f-max([i for i in [386,414,442,1018] if i<=f],default=-50)
        v=pulso(edad)
        x,y,z=posicion(edad)
        cx,cy,*_=camara(f)
        p=(x+cx*y/cy*(1-paso(edad,1,7)),y,z+.036*(1-paso(edad,0,9)))
        clave.rotation_euler=(.06*sin(edad*.23),.24*sin(edad*.26),.45*sin(edad*.26))
        key(clave,max(.00001,v),p,f)
        aura.location=(p[0],p[1]-.12,p[2])
        aura.data.energy=0 if edad>=24 else (68*(1-paso(edad,0,7))+12*(1-paso(edad,15,24)))
        aura.keyframe_insert(data_path='location',frame=f)
        aura.data.keyframe_insert(data_path='energy',frame=f)
        for i,ob in enumerate(particulas):
            a=tau*i/14+.042*edad
            if i%2==0:
                x,y,z=0,-.14,.757
                d=.048+.27*paso(edad,0,10)
                r=.029*(1-paso(edad,3,12))
            else:
                x,y,z=p
                d=.195+.039*sin(i+edad*.26)
                r=v*(.074+.046*cos(i+edad*.6))
            ob.rotation_euler=(0,a+pi/2,0)
            key(ob,max(.00001,r),(x+cos(a)*d,y,z+sin(a)*d),f)
            ob.scale=(max(.00001,.48*r),max(.00001,.57*r),max(.00001,1.46*r))
            ob.keyframe_insert(data_path='scale',frame=f)

if __name__=='__main__':
    s=crear('La orilla',374,1056)
    poses=grupo(s,'04 • Cámara',lambda:trayectoria(s,PLAN,camara))
    grupo(s,'05 • Actores',lambda:reparto(poses))
    grupo(s,'06 • Luz',intento)
    filmar(s,'Orilla',PLAN,MARCAS)
