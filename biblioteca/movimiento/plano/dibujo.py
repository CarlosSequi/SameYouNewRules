"""Dibujos de la 02. Cada pieza se sitúa desde los controles en metros."""
import base64, math
from math import degrees, atan2
from biblioteca.identidad.dibujo import *
from biblioteca.expresion.pestanas import ojo
from biblioteca.contacto.guante import agarre,mano_carrera
from .movimiento import *
from functools import lru_cache

F=1920*53/36
ca,sa=cos(.055),sin(.055)
def uv(v):
    x,y,z=v
    profundidad=ca*(y+8.17)-sa*(z-1.53)
    return V(960+F*(x-.05)/profundidad,540-F*(sa*(y+8.17)+ca*(z-1.53))/profundidad)
def escala(v):return F/(ca*(v[1]+8.17)-sa*(v[2]-1.53))
def traza(a,b):return degrees(atan2(b[1]-a[1],b[0]-a[0]))
def grad(p):return f'{p[0]:.3f} {p[1]:.3f}'

def expresion(f,P):
    k=lambda *keys:llave(f,keys)
    g=k((1,1),(8,.81),(17,0),(26,.04),(34,.86),(43,1),(60,1),(68,.68),(78,1),(98,.94),(105,.78),(114,.61),(123,1),(164,1),(172,.78),(181,.06),(192,.12))
    op=k((1,1),(18,1),(28,.87),(36,1),(60,1.08),(62,.03),(64,.05),(67,1),(82,.87),(94,.88),(101,.65),(105,.02),(109,.04),(112,1.08),(117,1),(130,.78),(153,.79),(161,.53),(165,.92),(171,1),(174,.05),(176,.05),(179,1))
    ceja=k((1,4),(24,-8),(31,5),(54,-5),(60,14),(65,-7),(73,4),(91,0),(103,-10),(113,16),(122,1),(155,-7),(165,1),(179,8),(190,4))
    inclina=k((1,10),(24,17),(31,-5),(46,13),(58,11),(64,-12),(74,4),(84,9),(104,21),(111,-11),(127,12),(156,15),(166,0),(176,-4),(183,-9),(192,-7))
    dx=k((1,31),(10,22),(14,2),(22,0),(25,39),(40,32),(60,34),(68,27),(87,29),(98,24),(114,26),(120,35),(154,28),(168,27),(171,-7),(181,0))
    dy=k((1,4),(20,6),(26,-6),(46,1),(56,12),(68,16),(100,19),(112,2),(128,8),(153,15),(171,14),(176,0))
    smile=k((1,.95),(28,.86),(43,1.18),(55,.7),(61,-.3),(76,.78),(95,.45),(101,-.8),(114,-.34),(155,-.7),(164,.32),(172,.72),(181,1.34),(192,1.25))
    openmouth=k((1,.4),(24,.33),(42,.7),(56,0),(61,1),(68,0),(99,0),(104,.65),(109,.71),(113,1),(120,0),(158,0),(162,.63),(171,0),(180,.85),(192,.67))
    width=k((1,.7),(42,1.0),(56,.5),(60,.43),(67,.6),(80,.8),(103,.9),(112,.48),(124,.76),(160,.8),(165,.44),(171,.8),(181,1.04))
    return retrato(g,dx=dx,dy=dy,abierto=op,alza=ceja,desnivel=k((1,0),(27,1),(33,-6),(47,0),(70,5),(95,0),(114,4),(128,0),(173,-2),(181,12),(192,8)),inclina=inclina,sonrisa=smile,ancho=width,labios=openmouth,dientes=k((1,.6),(55,.6),(61,0),(95,0),(103,1),(110,0),(171,0),(182,1)),rojo=P['esfuerzo']*.82,dibujar_ojo=ojo)

def tramo(a,b,c,r,ropa,solape=False):
    # Línea exterior, relleno, sombra y pliegue interior al flexionarse.
    u,v=normal(b-a),normal(c-b)
    d=f'M{grad(a)} L{grad(b)} {grad(c)}'
    oscuro,claro=('#242044','#34305b') if not ropa else (NIGHT,'url(#tela)')
    ancho=r*(.16 if ropa else .148)
    def redondo(x,t,color):
        return line(x,t,color)
    out=line(d,2*r+ancho,INK)+line(d,2*r,oscuro)
    sol=V(-.105,-.099)*r
    dg=f'M{grad(a+sol)} L{grad(b+sol)} {grad(c+sol)}'
    out+=line(dg,1.715*r,claro if not ropa else '#7338ee')
    if ropa:
        out+=path(f'M{grad(a+V(-.86,-.38)*r)} Q{grad(a+V(-.48,-1.05)*r)} {grad(a+V(.23,-.93)*r)} Q{grad(a+V(-.53,-.90)*r)} {grad(a+V(-.86,-.38)*r)}Z','#9562fc')
    bend=limit((.74-np.dot(u,v))/.9)
    if solape and bend>0:
        # Seguir el borde interior del antebrazo hasta la costura, incluso
        # cuando el puño se superpone al hombro en la vista frontal.
        n=normal(v*np.dot(u,v)-u)
        medio=norm(v+u)/2
        inicio=min(norm(v-u)/max(.2,2*medio),norm(c-b)/r+.52)
        w=b+(n*1.012+inicio*v)*r
        q=b+(.82*n+(inicio*(1-.59*bend))*v)*r
        out+=line(f'M{grad(w)} Q{grad(w-v*.38*r*bend)} {grad(q)}',.115*bend*r,oscuro)
    elif bend>0:
        l=normal(v-u)
        w=b+l*min(1.43,1/max(.45,norm(v+u)/2))*r
        q=w-l*r*.63*bend
        out+=line(f'M{grad(w)} Q{grad(q-.21*r*v)} {grad(q)}',.11*bend*r,oscuro)
    return out

def asa():
    d='M-77 61 V14 Q-77 0 -63 0 H63 Q77 0 77 14 V61'
    return line(d,22,'#202e3a')+line(d,17,'#425667')+line('M-80 32 V12 Q-80 -5 -64 -5 H63 Q73 -5 76 1',4,'#637784')
@lru_cache(maxsize=1)
def carcasa():
    # Fotograma de la maleta original de Blender. La barra se compone aparte.
    png=(CACHE/'caja.png').read_bytes()
    tipo=base64.b64encode(png).decode()
    base=uv(A)
    return f'<image xmlns:xlink="http://www.w3.org/1999/xlink" x="{7488/6-base[0]}" y="{2916/6-base[1]}" width="{1729/6}" height="243" xlink:href="data:image/png;base64,{tipo}"/>'

def sombra(rx,ry,alpha):
    return '<defs><radialGradient id="sombra"><stop stop-color="#272341" stop-opacity=".85"/><stop offset=".55" stop-color="#30264a" stop-opacity=".53"/><stop offset="1" stop-color="#37244d" stop-opacity="0"/></radialGradient></defs>'+f'<g opacity="{alpha}">'+oval(0,0,rx,ry,'url(#sombra)')+'</g>'

def originales(f,P,caja=carcasa):
    pt=lambda v:uv(P[v])
    k=lambda *keys:llave(f,keys)
    S=escala(P['pelvis'])
    sc=S*.00188
    yaw=P['giro']; g=min(1,yaw/62)
    incl=P['incl']
    # Referencia de cada pieza, dibujo relativo al punto y nombre de la capa.
    anim=P['carrera'];esf=P['esfuerzo']
    x,y,z=P['maletin'];h=max(0,z-.88)
    yield 'Peso','raiz',sombra(.416*S,.064*S,.36)
    for l in 'ID':
        pie=pt('pie'+l);suela=P['suela'+l];su=uv((suela[0],suela[1],0))
        v=suela[2]
        yield 'Apoyo'+l,'pie'+l,group(sombra(S*(.192+v*.19),.031*S,.68*math.exp(-v*15)),*(su-pie))
    yield 'Contacto','maletin',group(sombra(S*(.232+.6*h),S*(.019+.1*h),.7*math.exp(-h*10)),*(uv((x,y,.88))-pt('maletin')))
    yield 'Maleta','maletin',caja()
    for l in 'ID':
        p=pt('cadera'+l);e=pt('rodilla'+l);w=pt('pie'+l)
        pantal=tramo(V(0,0),e-p,w-p+normal(e-w)*.043*S,.086*S,False)
        yield 'Pantalón'+l,'cadera'+l,pantal
        a=P['rotpie'+l]
        oy=P['orient'+l]
        direc=-1 if l=='I' or oy>18 else 1
        tam=escala(P['pie'+l])*.00189
        # La base de cada suela permanece fija durante los apoyos.
        x0=sin(radians(oy))*13
        y0=(uv(P['suela'+l])[1]-w[1])/tam-18.9
        calc=rect(-48,-53,96,81,12,'#27214a',6)
        zapato=group(zapatilla(),x0,y0,0,direc*(1+.29*sin(radians(oy))),1)
        yield 'Deportiva'+l,'pie'+l,group(calc+zapato,0,0,a,tam)
    def brazo(l):
        sh=pt('hombro'+l);e=pt('codo'+l);w=pt('mano'+l)
        fac=escala(P['mano'+l])*.001
        mov=k((75,0),(85,1),(174,1),(182,0)) if l=='I' else 0
        ang=traza(e,w)
        if ang>154:ang-=360
        if ang<-190:ang+=360
        distancia=norm(w-e)
        tapa=min((.073+.011*mov)*S,.82*distancia)
        m=tramo(V(0,0),e-sh,w-sh+normal(e-w)*tapa,.077*S,True,f<89 or f>170)
        yield 'Manga'+l,'hombro'+l,m
        color=SUN if l=='D' else VIO
        punito=rect(-76,-78,152,79,16,color,11)
        punito+=path('M-70 -32Q-7 -4 70 -39V-16Q70 -6 61 -6H-61Q-70 -6 -70 -15Z',GOLD if l=='D' else NIGHT)
        punito+=line('M-51 -41V-53Q-51 -59 -44 -59H-17',7,'#fff093' if l=='D' else '#a884ff')
        if mov>0:
            # La palma rota sobre la muñeca antes de envolver el tramo horizontal.
            atras,delante=agarre(P['dedos'])
            # La palma se vuelca cuando los dedos ya han librado la barra.
            horizontal=paso(f,80,86)*(1-paso(f,172,177))
            orient=(1-horizontal)*ang
            def posicion(guante):return group(group(guante,80,10),0,0,orient,fac)
            yield 'Palma','manoI',posicion(atras)
            yield 'Barra','asa',group(asa(),0,0,0,escala(P['asa'])*.001)
            yield 'DedosI','manoI',posicion(delante)
        else:
            if l=='I':yield 'Barra','asa',group(asa(),0,0,0,escala(P['asa'])*.001)
            canto=k((72,0),(75,1),(182,1),(185,0)) if l=='I' else 0
            dedos=mano_carrera(paso(f,57,65),canto) if f<65 or canto else mano_reposo()
            mano=group(dedos,0,0,ang-90,sc*.88 if l=='D' else -sc*.88,sc*.88)
            yield 'Dedos'+l,'mano'+l,mano
        if mov:
            ang=ang*(1-mov*.46)-28*mov*.46
        yield 'Puño'+l,'mano'+l,group(group(punito,0,-13*mov),0,0,ang-90,fac)
    lejano=f<7 or 34<=f<64
    if lejano:yield from brazo('I')
    pos=pt('pelvis')
    dx=17*anim*sin(P['fase']-.35)+11*sin(f*.46)*esf
    prenda=sudadera(g)+cordones(g,incl,dx)
    yield 'Tronco','pelvis',group(group(prenda,0,-458),0,0,incl,sc)
    if not lejano:yield from brazo('I')
    yield from brazo('D')
    yield 'Cara','cabeza',group(expresion(f,P),0,0,P['ang'],sc)

def piezas(f,P,caja=carcasa):
    ls=list(originales(f,P,caja))
    if f<18:
        xls=[]
        for n,clave,d in ls:
            x,y=uv(P[clave])
            mascara=path(f'M{222-x} {-y} L{231-x} {805-y} H{1920-x} V{-y}Z')
            xls.append((n,clave,cut('puerta'+n,mascara,d)))
        ls=xls
    if 73<=f<=180:
        frente=['Palma','Barra','DedosI','PuñoI']
        ls=[i for i in ls if i[0] not in frente]+[i for i in ls if i[0] in frente]
    yield from ls
def composicion(f,P):
    return ''.join(group(d,*uv(P[clave])) for nombre,clave,d in piezas(f,P))

def encuadre(f,P,zoom=.5,box=(0,0,1920,1080)):
    x,y,w,h=box
    placa=fondo().crop((round(1.2*x),round(1.2*y),round(1.2*(x+w)),round(1.2*(y+h))))
    actor=raster(composicion(f,P),box,zoom)
    placa=placa.resize(actor.size,Image.Resampling.LANCZOS)
    placa.paste(actor,mask=actor.getchannel('A'))
    return placa
@lru_cache(maxsize=1)
def fondo():return Image.open(CACHE/'fondo.png').convert('RGB')
