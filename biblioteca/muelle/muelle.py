"""Pantalán. La cara superior de cada tabla queda a z=0. Distancias en metros."""
from math import cos, sin, tau, pi
from random import Random
import bpy
from .arte import mat, caja, cilindro, bola, tubo, aro

POSTES = (-1.38, 1.35, 3.80, 6.25, 8.70, 11.15)
FAROLES = [(lado*2.52,y,1.265) for y in POSTES[1::2] for lado in (-1,1)]


def _malla(nombre, puntos, caras, materiales, indices, suave=False):
    m = bpy.data.meshes.new(nombre)
    m.from_pydata(puntos, [], caras)
    for ma in materiales:
        m.materials.append(ma)
    for cara,i in zip(m.polygons,indices):
        cara.material_index=i
        cara.use_smooth=suave
    m.update()
    obj = bpy.data.objects.new(nombre,m)
    bpy.context.collection.objects.link(obj)
    return obj


def _entarimado(c, azar):
    tonos = [mat('Iroco %02d'%j,v,aspereza=.45) for j,v in enumerate((
        '#a4624b','#ac7059','#9c6256','#b67757','#995d4e','#986055'))]
    trazo=[mat('Anillo oscuro','#834c43',aspereza=.52),
           mat('Fibra dorada','#c78e69',aspereza=.5)]
    vetas,planos,indices=[],[],[]
    metal,bases,aleacion=[],[],[]
    def fibra(x,y,ancho,largo,color):
        # Cintas ahusadas con un perfil bajo en la dirección del corte.
        q=len(vetas)
        for k in range(7):
            t=k/6
            yy=y+ancho*(.5*sin(3*pi*t)+.26*t)
            for i in [-1,1]:
                vetas.append((x+t*largo, yy+i*ancho*(.04+sin(pi*t)),.0008))
            if k:
                a=q+2*k
                planos.append((a-2,a,a+1,a-1))
                indices.append(color)
    def remache(x,y):
        q=len(metal)
        for r,z in [(.0145,.0003),(.0095,.005)]:
            for i in range(7):
                a=tau*i/7
                metal.append((x+r*cos(a),y+r*sin(a),z))
        for i in range(7):
            j=(i+1)%7
            bases.append((q+i,q+j,q+j+7,q+i+7))
            aleacion.append(0)
        bases.append(tuple(q+7+i for i in range(7)))
        aleacion.append(1)
    vanos=48
    for j in range(vanos):
        sep=14/vanos
        y=-2+(j+.5)*sep
        corte=(-.88,.88,0,.88,-.88,0)[j%6]
        extremos=[-2.60,corte,2.60] if j%5!=1 else [-2.60,2.60]
        for x0,x1 in zip(extremos,extremos[1:]):
            centro=(x0+x1)*.5
            w=x1-x0
            caja('Traviesa %02d'%(j+1),(centro,y,-.066),(w-.008,sep-.009,.132),azar.choice(tonos),.011)
            for x in (x0+.08,x1-.08):
                for b in (-1,1):remache(x,y+b*.074)
            for _ in range(round(1.4*w)):
                largo=azar.uniform(.18,min(1.60,.69*w))
                x=azar.uniform(x0+.12,x1-.12-largo)
                fibra(x,y+azar.uniform(-.11,.11),azar.uniform(.0028,.0068),largo,azar.choice((0,0,1)))
    _malla('Vetas de las tablas',vetas,planos,trazo,indices)
    _malla('Tirafondos',metal,bases,[c['hierro'],c['perno']],aleacion)
    # Vigas y rebordes. La madera de testa queda a la vista en la proa.
    for i in (-2,-1,0,1,2):
        caja('Viga de carga',(i*1.14,5,-.257),(.22,14,.26),c['nogal'],.02)
    for lado in (-1,1):
        for j in range(4):
            y=-.25+3.5*j
            caja('Zuncho',(lado*2.54,y,-.207),(.135,3.492,.193),c['amarre'],.018)
            caja('Guardapié',(lado*2.54,y,.038),(.129,3.482,.086),c['miel'],.013)
    caja('Travesaño de punta',(0,-1.976,-.23),(5.16,.11,.21),c['amarre'],.019)
    caja('Perfil de latón',(0,-2.034,-.175),(5.11,.012,.022),c['bronce'],.004)
    for x in [-2.22,-1.16,0,1.16,2.22]:
        cilindro('Perno frontal',(x,-2.029,-.266),(x,-2.049,-.266),.026,c['perno'],8)


def _farol(x,y,c):
    def seccion(z,h,radio,m,r2=None):
        cilindro('Farol · '+m,(x,y,z),(x,y,z+h),radio,c[m],12,r2)
    seccion(.99,.066,.173,'hierro',.144)
    seccion(1.051,.045,.147,'bronce',.176)
    seccion(1.096,.021,.185,'oro')
    seccion(1.117,.295,.131,'vidrio',.149)
    seccion(1.412,.041,.197,'oro',.188)
    seccion(1.453,.092,.218,'verde',.105)
    seccion(1.54,.038,.108,'hierro',.081)
    bola('Finial',(x,y,1.582),(.043,.043,.039),c['oro'],10)
    for i in range(6):
        a=tau*(i+.5)/6
        cilindro('Nervio de la linterna',(x+.135*cos(a),y+.135*sin(a),1.107),
                 (x+.153*cos(a),y+.153*sin(a),1.43),.012,c['bronce'],6)
    aro('Cerco del cristal',(x,y,1.194),.140,.006,c['bronce'],n=12)


def _pilote(x,y,c,con_luz):
    def banda(z,h,r,ma):
        cilindro('Pilote · '+ma,(x,y,z),(x,y,z+h),r,c[ma],16)
    banda(-1.85,2.81,.135,'amarre')
    banda(.96,.034,.128,'miel')
    banda(.898,.055,.145,'bronce')
    banda(.939,.014,.147,'oro')
    banda(.14,.099,.146,'hierro')
    banda(.212,.023,.148,'bronce')
    banda(-.48,.105,.148,'hierro')
    for j in range(3):
        aro('Vuelta de cáñamo',(x,y,.688+.075*j),.151,.04,c['trenza'],rot=(.026,-.018,0),n=14)
    for i in range(12):
        a=tau*i/12
        z=.265+.082*cos(a*3+1.1)
        cilindro('Grieta',(x+.134*cos(a),y+.134*sin(a),z),
                 (x+.134*cos(a),y+.134*sin(a),z+.271+.063*sin(a*3)),.0045,c['nogal'],4)
    if con_luz:_farol(x,y,c)


def _salvavidas(lado,y,c):
    # Banda con cuatro cuartos blancos y cabo de seguridad situado por fuera del aro.
    x=2.327*lado
    z=.478
    puntos,caras,indices=[],[],[]
    n,m=48,10
    for i in range(n):
        a=tau*i/n
        for j in range(m):
            b=tau*j/m
            r=.295+.081*cos(b)
            puntos.append((x+.081*sin(b),y+r*cos(a),z+r*sin(a)))
            p=i*m+j
            q=i*m+(j+1)%m
            caras.append((p,(p+m)%(n*m),(q+m)%(n*m),q))
            indices.append(int((i+2)%12<4))
    _malla('Salvavidas',puntos,caras,[c['rojo'],c['crema']],indices,True)
    for k in range(4):
        pts=[]
        for i in range(10):
            a=pi*.5*(k+i/9)
            r=.357+.05*sin(pi*i/9)
            pts.append((x,y+r*cos(a),z+r*sin(a)))
        tubo('Cabo salvavidas',pts,.014,c['crema'],6)
    caja('Alcayata',(2.43*lado,y,.797),(.235,.05,.05),c['bronce'],.012)


def _defensa(lado,y,c):
    x=lado*2.765
    tubo('Ramal de la defensa',[(2.46*lado,y,.081),(x,y,.106),(x,y,-.17)],.019,c['trenza'],6)
    cilindro('Defensa',(x,y,-.616),(x,y,-.213),.134,c['crema'],12)
    for h in [-.61,-.216]:
        bola('Protector',(x,y,h),(.136,.136,.128),c['verde'],12)
    cilindro('Faja coral',(x,y,-.487),(x,y,-.347),.135,c['rojo'],12)


def construir():
    c={k:mat('Muelle · '+k,v,metal=metal,aspereza=a) for k,v,metal,a in [
        ('hierro','#213248',.41,.4),('perno','#5c5861',.56,.36),
        ('oro','#f0b968',.43,.34),('bronce','#b9713c',.48,.37),
        ('miel','#c18351',0,.46),('amarre','#71402e',0,.58),('nogal','#4c3040',0,.60),
        ('trenza','#d59d60',0,.69),('rojo','#e6482b',0,.34),
        ('verde','#176067',.22,.39),('crema','#fff3cc',0,.54)]}
    c['vidrio']=mat('Muelle · luz','#ffbd5b',brillo=5.0,aspereza=.22)
    _entarimado(c,Random(2705))
    for lado in (-1,1):
        x=lado*2.52
        for j,y in enumerate(POSTES):
            _pilote(x,y,c,j%2==1)
            if j:
                a=POSTES[j-1]
                pts=[(x,a+(y-a)*t/16,.766-.267*4*(t/16)*(1-t/16)) for t in range(17)]
                tubo('Cabo de borda',pts,.043,c['trenza'],8)
                cilindro('Tornapunta',(x,a,-.749),(x,y,-.262),.075,c['nogal'],8)
                _defensa(lado,.5*(a+y),c)
        for k in ((1,4) if lado==-1 else (2,5)):
            _salvavidas(lado,POSTES[k],c)
