"""One Little Star • costa norte y puesto de socorro. Metros, mar a -0.82."""
from math import sin, cos, pi, atan2, hypot
from random import Random
import bpy
from .arte import mat, caja, cilindro, bola, tubo, aro


def _prisma(nombre, perfil, y, fondo, material):
    n=len(perfil)
    vertices=[(x,y+lado*fondo,z) for lado in (0,1) for x,z in perfil]
    caras=[list(range(n)), list(reversed(range(n,n*2)))]
    caras += [(j,j+n,(j+1)%n+n,(j+1)%n) for j in range(n)]
    mesh=bpy.data.meshes.new(nombre)
    mesh.from_pydata(vertices,[],caras)
    mesh.materials.append(material)
    obj=bpy.data.objects.new(nombre,mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _radio():
    azul=mat('Estación • tinta','#193051')
    agua=mat('Estación • listones','#268b91')
    menta=mat('Estación • salitre','#55bbaf')
    crema=mat('Estación • vainilla','#ffedc5')
    madera=mat('Estación • teca','#925742')
    bronce=mat('Estación • herrajes','#eba957',metal=.48)
    coral=mat('Estación • tejado','#d44845')
    rubi=mat('Estación • chapa','#a63249')
    cristal=mat('Estación • cristales','#ffc572',2.45)
    laton=mat('Estación • dial encendido','#ffce63',3.4)
    techo=mat('Estación • candil','#fff1b0',3.6)
    testigo=mat('Estación • señal','#ff4339',5.)
    fondo=mat('Estación • interior','#ba7342',.32)
    piso=mat('Estación • tablas','#e49955',.23)
    # Caja hueca y jambas. Las dos hojas se abren hacia el interior.
    caja('Umbral',(0,14,-.095),(5.5,4.0,.19),madera,.035)
    caja('Tarima',(0,14,-.037),(4.92,4,.074),piso,.015)
    caja('Tabique de popa',(0,15.92,1.53),(4.9,.16,3.06),fondo,.025)
    caja('Friso',(0,12.075,2.7),(1.72,.15,.7),menta,.02)
    caja('Cornisa',(0,11.94,3.01),(5.25,.25,.19),azul,.027)
    caja('Alero',(0,11.865,3.055),(5.3,.14,.12),crema,.02)
    _prisma('Frontón',[(-2.51,3),(2.51,3),(0,4.34)],11.98,4.02,agua)
    for i in (-1,1):
        caja('Costado',(i*2.424,14,1.5),(.155,4,3.01),agua,.018)
        caja('Paño frontal',(i*1.65,12.1,1.5),(1.68,.18,3),agua,.014)
        for j in range(10):
            x=i*(.91+j*.164)
            caja('Revestimiento',(x,11.996,1.51),(.155,.057,2.92),menta if j%4 else agua,.011)
        caja('Guardacanto',(i*2.42,11.954,1.5),(.16,.18,3.04),crema,.022)
        caja('Rodapié',(i*1.65,11.916,.22),(1.7,.16,.29),azul,.014)
        caja('Cantonera',(i*1.65,11.86,.406),(1.68,.107,.081),crema,.012)
        caja('Marco de acceso',(i*.868,11.915,1.19),(.17,.24,2.41),crema,.017)
        caja('Hoja abierta',(i*.896,12.89,1.17),(.11,1.61,2.34),madera,.012)
        for j in range(2):
            caja('Cuarterón',(i*.844,12.88,.606+j*1.12),(.048,1.26,.932),piso,.008)
        # Luz ámbar y cuarterones profundos.
        x=i*1.642
        caja('Hueco de ventana',(x,11.915,1.579),(1.07,.15,1.56),azul,.033)
        caja('Cristal',(x,11.824,1.58),(.9,.05,1.38),cristal,.022)
        for j in (-1,0,1):
            caja('Mainel',(x+j*.465,11.774,1.58),(.055,.105,1.42),madera,.008)
            caja('Palillo',(x,11.77,1.58+j*.68),(.989,.11,.056),madera,.008)
        caja('Alféizar',(x,11.763,.816),(1.22,.345,.141),crema,.022)
        caja('Guardapolvos',(x,11.767,2.39),(1.21,.38,.123),rubi,.015)
        # Cubierta a dos aguas con juntas metálicas y tablas de remate.
        g=i*atan2(1.46,2.92)
        caja('Cubierta',(i*1.46,14,3.66),(3.36,5.1,.24),rubi,.038,(0,g,0))
        caja('Teja coral',(i*1.46,14,3.79),(3.32,5.16,.128),coral,.032,(0,g,0))
        for j in range(14):
            caja('Junta alzada',(i*1.46,11.53+.38*j,3.859),(3.34,.045,.04),rubi,.012,(0,g,0))
        caja('Remate de alero',(i*1.46,11.43,3.676),(3.35,.17,.17),crema,.027,(0,g,0))
        caja('Canalón',(i*2.977,13.93,2.939),(.149,5.16,.149),bronce,.045)
        for j in range(3):
            caja('Pilote bajo la casa',(i*2.34,12.34+j*1.65,-.605),(.39,.39,1.12),azul,.04)
        caja('Zuncho',(i*1.71,12.06,-.227),(1.8,.26,.23),azul,.025)
    caja('Dintel',(0,11.887,2.406),(1.946,.259,.16),crema,.02)
    caja('Cumbrera',(0,14,4.57),(.205,5.31,.184),rubi,.038)
    caja('Mesa de transmisiones',(0,15.34,.443),(3.6,.588,.886),madera,.015)
    caja('Tablero del escritorio',(0,15.25,.882),(3.76,.81,.079),piso,.02)
    caja('Radio del puesto',(-.49,15.17,1.16),(1.21,.42,.52),azul,.043)
    caja('Frecuencias',(-.238,14.95,1.27),(.531,.04,.109),laton,.01)
    for i in range(3):
        cilindro('Dial',(-.44+.196*i,14.96,1.074),(-.44+.196*i,14.89,1.074),.064,bronce)
    caja('Bastidor de la carta',(0,15.814,2.154),(2.4,.15,1.25),madera,.022)
    caja('Carta marina',(0,15.724,2.154),(2.18,.044,1.06),crema,.014)
    for i in range(2):
        cilindro('Cable del candil',(0,13.5+i*1.14,3),(0,13.5+i*1.14,2.722),.017,azul)
        cilindro('Reflector',(0,13.5+i*1.14,2.52),(0,13.5+i*1.14,2.75),.36,bronce,r2=.116)
        bola('Bombilla',(0,13.5+i*1.14,2.518),(.21,.21,.115),techo)
    # Medallón de bronce con el símbolo de transmisión en relieve.
    z=3.378
    cilindro('Emblema',(0,12,z),(0,11.61,z),.548,azul,48)
    aro('Bisel del emblema',(0,11.583,z),.501,.037,bronce,(pi/2,0,0),48)
    aro('Círculo de sintonía',(0,11.567,z),.448,.013,laton,(pi/2,0,0),48)
    bola('Emisor',(0,11.538,z+.066),(.068,.034,.068),laton)
    for i in (-1,1):
        cilindro('Base del emisor',(i*.079,11.529,z-.286),(0,11.529,z+.062),.026,laton)
        for radio in (.192,.306):
            tubo('Onda',[(i*radio*cos(j*.108),11.53,z+.066+radio*sin(j*.108)) for j in range(-8,9)],.021,laton)
    # Mástil y vientos.
    cilindro('Antena',(.98,14.6,3.98),(.98,14.6,6.287),.066,azul,12,.025)
    for j in range(3):
        longitud=.69-j*.139
        cilindro('Dipolo',(.98-longitud,14.6,5.14+.378*j),(.98+longitud,14.6,5.14+.378*j),.03,bronce,10)
    for x in (-1.6,2.61):
        cilindro('Viento',(x,14.6,4.586-.5*abs(x)),(.98,14.6,5.774),.011,azul,6)
    bola('Baliza',(.98,14.6,6.32),(.086,.086,.092),testigo)


def _faro(rng, piedra):
    marfil=mat('Faro • cal','#ffedcf')
    rojo=mat('Faro • bermellón','#de424b')
    hierro=mat('Faro • hierro marino','#304766',metal=.24)
    vidrio=mat('Faro • linterna apagada','#38638a',metal=.38,aspereza=.26)
    laton=mat('Faro • bronce','#da8254',metal=.45)
    x,y=-10,15
    def torre(r1,r2,z1,z2,m):
        cilindro('Faro',(x,y,z1),(x,y,z2),r1,m,32,r2)
    for i in range(14):
        a=i*pi/7
        r=rng.uniform(.66,1.29)
        bola('Escollo',(x+1.89*cos(a),y+1.53*sin(a),-.52),(r,r*.94,rng.uniform(.68,1.23)),rng.choice(piedra),9)
    bola('Islote',(x,y,-.28),(2.76,2.4,1.19),piedra[1],14)
    torre(1.63,1.43,.144,.92,hierro)
    torre(1.48,1.48,.91,1.12,marfil)
    torre(1.185,.77,1.1,5.97,marfil)
    for j in (1,3):
        torre(1.19-.083*j,1.19-.083*(j+1),1.1+.974*j,1.1+.974*(j+1),rojo)
    torre(.8,1.106,5.88,6.127,rojo)
    torre(1.205,1.205,6.118,6.32,hierro)
    torre(.734,.734,6.32,6.549,marfil)
    torre(.692,.692,6.549,7.503,vidrio)
    torre(.92,.92,7.5,7.637,hierro)
    torre(.923,.2,7.637,8.205,rojo)
    torre(.144,.144,8.205,8.389,laton)
    torre(.049,.021,8.389,8.98,hierro)
    aro('Barandilla',(x,y,6.87),1.123,.047,hierro,n=32)
    for j in range(12):
        a=pi*j/6
        xx,yy=x+1.123*cos(a),y+1.123*sin(a)
        cilindro('Montante',(xx,yy,6.282),(xx,yy,6.861),.031,hierro,6)
        xx,yy=x+.698*cos(a),y+.698*sin(a)
        cilindro('Montante',(xx,yy,6.531),(xx,yy,7.54),.038,hierro,6)
    for j in range(3):
        a=-1.24
        z=2.31+j*1.382
        r=1.214-(z-1.10)*.084
        x1,y1=x+r*cos(a),y+r*sin(a)
        caja('Aspillera',(x1,y1,z),(.255,.09,.514),hierro,.032,(0,0,a+pi/2))
    caja('Acceso al faro',(x,y-1.133,1.682),(.722,.167,1.246),hierro,.05)


class _Casa:
    """Una casa por malla. Cada fachada se orienta hacia el puerto."""
    def __init__(self,x,y,z,angulo):
        self.vertices=[]
        self.caras=[]
        self.materiales=[]
        self.indices=[]
        self.centro=(x,y,z)
        self.giro=angulo

    def v(self,x,y,z):
        cx,cy,cz=self.centro
        self.vertices.append((cx+x*cos(self.giro)-y*sin(self.giro),cy+y*cos(self.giro)+x*sin(self.giro),cz+z))

    def perfil(self,x,y,z,puntos,fondo,m,giro=0):
        i=len(self.vertices)
        n=len(puntos)
        for lado in (-1,1):
            for dx,dz in puntos:
                self.v(x+dx*cos(giro)+dz*sin(giro),y+lado*fondo/2,z+dz*cos(giro)-dx*sin(giro))
        self.caras.extend([list(range(i,i+n)),list(reversed(range(i+n,i+2*n)))])
        self.caras.extend([(i+j,i+j+n,i+(j+1)%n+n,i+(j+1)%n) for j in range(n)])
        if m not in self.materiales:self.materiales.append(m)
        self.indices.extend([self.materiales.index(m)]*(n+2))

    def panel(self,x,y,z,w,d,h,m,giro=0):
        self.perfil(x,y,z,[(-w*.5,-h*.5),(w*.5,-h*.5),(w*.5,h*.5),(-w*.5,h*.5)],d,m,giro)

    def objeto(self,nombre):
        mesh=bpy.data.meshes.new(nombre)
        mesh.from_pydata(self.vertices,[],self.caras)
        for m in self.materiales:mesh.materials.append(m)
        mesh.polygons.foreach_set('material_index',self.indices)
        obj=bpy.data.objects.new(nombre,mesh)
        bpy.context.collection.objects.link(obj)
        return obj


def _poblado(rng,piedra):
    # Tres cotas, del paseo a las lomas. Los tejados lejanos se enfrían.
    pintura=[mat('Aldea • fachada '+str(i),c) for i,c in enumerate(
      ('#ce7b63','#ffc083','#83babe','#76a89d','#d5a89d','#617fa8','#aa6872','#acc1c5'))]
    pizarra=[mat('Aldea • tejado '+str(i),c) for i,c in enumerate(
      ('#843c53','#4e5878','#a2555c','#663f5d','#425679'))]
    cristales=[mat('Aldea • interior '+str(i),c,b) for i,(c,b) in enumerate((
      ('#ffac55',1.85),('#ffc776',1.2),('#ffdf9a',1.8),('#ff9858',.85),('#3b6291',.04),('#386391',.08)))]
    oscuro=mat('Aldea • añil','#22345a')
    claro=mat('Aldea • molduras','#eadbc9')
    abetos=[mat('Aldea • pino '+str(i),c) for i,c in enumerate(('#1e4c61','#185366','#316475','#34797a'))]
    montes=[mat('Isla • cumbre '+str(i),c) for i,c in enumerate(('#325177','#446286','#627a9a'))]

    def casa(x,y,z,ancho,nivel):
        casa=_Casa(x,y,z,-atan2(x,y+5)+rng.uniform(-.17,.17))
        p=casa.panel
        h=rng.uniform(2.42,3.98)-.19*nivel
        d=rng.uniform(2.2,2.81)
        w=ancho/2
        alzada=w*rng.uniform(.51,.91)
        alfa=atan2(alzada,w)
        m1=rng.choice(pintura)
        m2=rng.choice(pizarra)
        if nivel==2:
            m1=rng.choice(pintura[2:])
            m2=rng.choice(pizarra[3:])
        casa.perfil(0,d*.5,0,[(-w,-.15),(w,-.15),(w,h),(0,h+alzada),(-w,h)],d,m1)
        p(0,d*.5,h+alzada+.078,.152,d+.525,.175,m2)
        p(0,-.041,.133,w*2,.115,.267,oscuro)
        p(0,-.064,.706,.529,.18,1.412,oscuro)
        p(0,-.163,1.27,.326,.032,.31,rng.choice(cristales))
        p(0,-.062,h+.18,.456,.15,.507,oscuro)
        p(0,-.156,h+.18,.334,.041,.403,rng.choice(cristales))
        p(w*.514,d*.676,h+.038,.39,.45,alzada*1.57,m1)
        p(w*.514,d*.676,h+.038+alzada*.785,.526,.549,.188,m2)
        for i in (-1,1):
            lng=hypot(w,alzada)+.322
            p(i*(w/2+.065),d*.5,h+alzada*.5,lng,d+.468,.215,m2,i*alfa)
            p(i*(w/2+.065),-.248,h+alzada*.5,lng,.07,.111,claro,i*alfa)
            for fila in range(2 if h>2.91 else 1):
                a=i*.602*w
                b=1.04+fila*1.304
                p(a,-.048,b,.708,.145,.84,oscuro)
                p(a,-.132,b,.557,.066,.722,rng.choice(cristales))
                p(a,-.173,b,.055,.047,.73,oscuro)
                p(a,-.173,b+.104,.572,.043,.064,oscuro)
                if nivel==0:p(a,-.139,b-.441,.799,.313,.126,claro)
            # También los costados se leen a través de los pasillos.
            p(i*(w+.037),d*.39,1.38,.096,.71,.83,oscuro)
            p(i*(w+.092),d*.39,1.38,.066,.606,.708,rng.choice(cristales))
        casa.objeto('Casa de pescadores')

    def pino(x,y,z,h):
        m=rng.choice(abetos)
        cilindro('Tronco',(x,y,z-.32),(x,y,z+h*.66),.106,oscuro,7)
        for j in range(3):
            cilindro('Copa',(x,y,z+h*(.12+.208*j)),(x,y,z+h*(.584+.208*j)),h*(.215-.036*j),m,8,.014)

    for i in range(-10,11):
        x=i*3.746
        costa=21.14-.00323*x*x
        # Malecón continuo a lo largo del arco de costa.
        muro=_Casa(x,costa,0,-.00644*x)
        muro.panel(0,1.78,-.43,3.91,3.72,1.58,piedra[1])
        muro.panel(0,-.107,.306,3.91,.307,.214,piedra[2])
        for j in (-1.71,-.19,1.26):
            muro.panel(j,-.271,-.279,.262,.245,1.603,oscuro)
            muro.panel(j,-.271,.49,.263,.261,.114,claro)
        muro.objeto('Malecón')
        for k in range(3):
            xx=x+rng.uniform(-.24,.24)+(.87 if k==1 else 0)
            yy=costa+.788+4.18*k+rng.uniform(-.326,.42)
            z=.36 if k==0 else .44+k*1.83+(.6+1.04*k)*(.5+.5*cos(.323*x+1.91))
            if k>0:
                caja('Terraza',(x,costa+2.291+4.18*k,(z-1.01)/2),(4.5,4.96,z+1.01),piedra[k],.18)
            if rng.random()>.154 and not (k>0 and abs(xx)<2.78):
                casa(xx,yy,z,rng.uniform(2.66,3.178),k)
            else:
                pino(xx-.62,yy+.618,z,rng.uniform(2.26,4.55))
                pino(xx+.32,yy+1.09,z,rng.uniform(3.606,5.21))
            if k==2 or rng.random()>.662:
                pino(xx+1.86,yy+2.15,z,rng.uniform(2.12,4.622))
        if rng.random()>.45:
            for j in range(4):
                bola('Roca de costa',(x+j*.451,costa-.85,-.711),(.591,.59,rng.uniform(.26,.712)),rng.choice(piedra),7)
    for k in range(3):
        for i in range(-7,8):
            x=i*10.51+rng.uniform(-2.141,2.366)
            h=10.14+k*2.9+rng.uniform(-2.61,1.6)+2.19*cos(.23*x)
            bola('Loma',(x,39+k*7,-3.681),(rng.uniform(10.21,17.1),8.43,h),montes[k],14)


def construir():
    rng=Random(5137)
    piedra=[mat('Costa • roca '+str(i),c) for i,c in enumerate(('#35446a','#47567a','#637698'))]
    _radio()
    _faro(rng,piedra)
    _poblado(rng,piedra)
