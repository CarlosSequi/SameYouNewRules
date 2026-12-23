"""Escena 04. Coordenadas de la consigna. Los tiempos se cuentan desde el uno."""
import re, math
from biblioteca.camara.escena import decorado
from biblioteca.identidad.dibujo import *
from biblioteca.identidad.dibujo import group as g
from biblioteca.movimiento.plano.dibujo import uv, escala, pose, piezas, asa, tramo, traza, grad
from biblioteca.movimiento.acciones import paso, llave, curva, V, norm, normal
from biblioteca.contacto.guante import agarre
from biblioteca.entornos.consigna import alfa, pintura, luz, caja, timbre
from biblioteca.actuacion.gesto import mano, direccion
from biblioteca.expresion.pestanas import ojo
from .empleada import empleada
from functools import lru_cache
from math import pi
from biblioteca.voz.bocas import boca
def interpola(f,*claves,fluido=False):
    return V(*[(curva if fluido else llave)(f,[(p[0],p[j]) for p in claves]) for j in range(1,len(claves[0]))])
def acento(f,a,d):
    return .5+.5*cos(pi*min(1,abs(f-a)/d))
def K(f,*claves):
    return llave(f,claves)
def baile(f):
    # Acentos de cabeza y peso. Pies firmes al recibir la carga.
    x=curva(f,[(181,1485),(189,1473),(197,1363),(210,1100),(221,925),(229,908),(243,915),(252,905),(278,905),(319,905),(333,963),(350,1188),(369,1440),(375,1460),(398,1460)])
    y,inc,ang,yaw=interpola(f,(180,697,-1,-4,.12),(184,702,-1,-3,.10),
        (190,691,-4,-10,-.3),(200,705,-5,1,-.95),(211,697,-3,-5,-.88),(220,706,-5,-5,-.93),
        (226,693,-5,1,-.95),(239,694,-4,1,-.92),(244,724,7,10,-.62),(249,692,6,-3,.35),
        (255,705,3,7,.82),(262,703,2,1,.94),(268,688,-5,-8,.98),(275,697,-3,1,.98),
        (292,701,-4,-6,.93),(302,706,1,7,.92),(309,700,-5,-10,.83),
        (316,685,-7,-13,.8),(324,701,-3,-1,.87),(333,707,2,2,.97),(347,695,4,-5,.92),
        (359,701,4,0,.98),(367,695,4,-6,.96),(374,708,1,4,.86),(380,699,0,-1,.9),
        (396,701,-2,-4,.86),(409,708,-4,4,.75),(418,704,-4,8,.55),(425,685,0,-9,.92),
        (433,700,1,-1,.94),(440,699,-3,-5,.81),(449,718,-4,8,.89),
        (458,688,-1,-4,.86),(466,695,4,2,.91),(472,712,6,9,.93),(480,702,4,4,.91),
        (488,695,-1,-6,-.18),(497,703,-5,-13,-.77),(510,694,-3,-9,-.73),
        (524,705,-5,-15,-.88),(531,699,-2,-3,-.67),(539,689,0,-5,.32),(547,690,2,2,.63),
        (553,701,5,7,.81),(557,716,8,12,.76),(564,692,2,-5,.92),(572,698,2,4,.91),
        (581,698,3,3,.84),(590,695,-2,-5,-.45),(599,692,-2,-10,-.69),
        (604,706,-5,-14,-.82),(611,697,0,-5,-.4),(616,692,1,1,.35),(622,695,2,-4,.9),
        (636,695,2,-6,.9),(660,698,1,-3,.82),(675,698,0,3,.66),(683,695,-1,-4,.16),
        (696,700,-3,-10,-.61),(704,691,-4,-7,-.74),(708,679,-4,-15,-.66),
        (716,701,-1,2,-.12),(724,699,1,6,.16),(744,701,1,5,.16))
    for step in (199,210,221,335,352,373):
        y+=9*acento(f,step,4)-8*acento(f,step-5,4)
    return V(x,y),inc,ang,yaw

def base(f):
    # La aceleración y la frenada son las aprobadas. Una anticipación breve
    # sustituye el gesto de recoger la carga. Avanza hasta el segundo hueco.
    t=f if f<=76 else round(K(f,(76,76),(86,79),(99,95),(109,113),(116,120),(157,161),(181,185)))
    if 110<=f<=181:t=f+4
    t=min(t,185)
    p=pose(t)
    off=V(110*paso(f,114,151),0)
    S=escala(p['pelvis'])
    pv=uv(p['pelvis'])+off
    sc=S*.00188
    a,b=p['incl'],p['ang']
    c=uv(p['cabeza'])+off
    yaw=min(1,p['giro']/62)
    sh=[uv(p['hombro'+l])+off for l in 'DI']
    if f>180:
        pv,a,b,yaw=baile(f)
        c=pv+V(304*sin(radians(a)), -305*cos(radians(a)))
        sh=[pv+V(s*(81-7*abs(yaw))+138*sin(radians(a)),-139+s*a*1.25) for s in (-1,1)]
        sh[1]+=V(13,-14)*paso(f,445,459)*(1-paso(f,481,490))
        sh[0]+=V(-12,0)*paso(f,182,193)*(1-paso(f,206,214))
        sh[0]+=V(-10,-3)*paso(f,487,494)*(1-paso(f,528,535))
    return t,p,off,S,sc,pv,c,a,b,yaw,sh

def cara(f,habla):
    # Ojos, cejas y mentón se anticipan al giro del cuerpo.
    giro,dx,dy=interpola(f,(70,.88,30,18),(79,.69,32,28),(85,.7,32,28),(89,.91,38,-17),
       (101,.95,38,-17),(105,.91,26,22),(111,.86,23,22),(116,.97,37,-12),(140,.97,37,-12),
       (145,.98,26,20),(164,.9,34,22),(170,.85,27,-16),(178,.35,18,-6),(184,.1,1,0),
       (188,-.32,-38,-5),(193,-.94,-36,-4),(239,-.97,-34,-4),(243,-.64,17,17),(249,.67,34,26),
       (255,.91,28,30),(262,.91,29,30),(266,1,42,-19),(290,1,39,-17),(295,.87,22,32),
       (302,.87,20,33),(306,.99,45,-23),(349,.97,39,-18),(356,.88,21,24),(361,.84,20,28),
       (366,.98,43,-22),(403,.98,43,-19),(408,.68,19,32),(417,.63,18,32),
       (422,.99,44,-22),(441,.97,35,-20),(446,.83,26,27),(451,.79,25,30),(458,.95,35,-16),
       (464,.95,41,-17),(468,.94,28,25),(480,.89,31,24),(486,-.22,-37,24),(496,-.86,-32,23),
       (503,-.85,-31,22),(511,.49,38,-17),(516,.44,38,-18),(522,-.86,-30,25),(531,-.78,-29,26),
       (536,.32,19,-7),(541,.69,35,18),(552,.88,32,28),(559,.83,28,31),
       (564,.97,37,-19),(579,.98,38,-15),(585,.33,-35,7),(590,-.67,-37,20),
       (602,-.85,-31,22),(609,-.74,-30,24),(614,.17,28,-14),(619,.94,39,-18),(667,.97,42,-18),
       (679,.8,35,-15),(685,.01,-34,27),(696,-.64,-25,27),(704,-.76,-27,22),(710,-.68,-30,21),
       (717,-.14,-4,1),(724,.1,-6,-2),(744,.09,-6,-2))
    op,al,dif,rot,son,lab,w=interpola(f,
       (70,1,5,0,0,.78,0,.8),(79,.8,-5,4,6,.2,0,.8),(93,1,10,9,-11,1.18,.72,1.08),
       (101,.97,8,9,-9,1,0,.91),(105,.42,-8,0,14,-.62,.26,.9),(111,1,9,0,9,-.3,.96,.53),
       (120,.83,-1,2,8,.57,0,.9),(142,.87,2,6,8,.83,0,1.05),(158,.81,-7,4,9,-.35,0,.8),
       (164,.98,9,12,-7,1.1,0,1.1),(180,1,5,10,-9,1.3,.7,1.17),(193,.84,8,-8,-6,1.17,.25,1.24),
       (204,.72,3,-7,-4,1.16,0,1.1),(236,.7,3,-7,-3,1.2,0,1.14),
       (240,.88,7,-4,-2,1,0,1),(244,1.19,20,7,0,0,1.25,.58),(251,1.08,18,-17,-5,0,.76,.46),
       (260,.83,2,19,-9,-.7,0,.8),(267,1.19,21,-4,-8,0,1.24,.63),(275,1,11,7,-12,-.79,.16,.82),
       (298,.84,1,14,-5,-.9,0,.95),(310,1,14,13,-17,-.76,0,.84),(318,1.03,20,-7,-18,-.56,0,1.03),
       (327,.81,4,8,-9,-.9,0,1),(335,.96,12,-5,-7,-.3,0,1),(343,1,18,12,-18,-.7,0,.9),
       (356,.92,0,11,-7,-.65,0,.9),(364,1,9,-12,-15,-.52,0,.9),(381,.92,4,-12,-14,-.7,0,.83),
       (402,.74,-3,15,-9,-.68,0,.87),(410,.67,-4,16,6,-.5,0,.8),(419,1.06,22,10,-3,.66,.48,.54),
       (428,1.06,13,9,-6,.98,0,1.08),(442,.89,3,-6,8,.81,0,.9),(457,1,14,8,-6,.7,0,1),
       (473,.84,2,12,6,.68,0,1.05),(489,.9,5,6,11,.83,0,.96),(510,1,9,7,-7,1.14,.47,1.05),
       (525,.74,2,-4,6,.95,0,1),(536,.84,9,6,-6,1.1,0,1.09),(551,1,9,5,-4,1,.34,1.15),
       (556,.78,-1,2,5,.4,0,.94),(564,1,15,12,-6,1.22,.91,1.2),(581,.94,7,11,-6,1.23,.61,1.23),
       (591,.86,7,4,1,1.1,0,1.21),(606,1,16,-7,-6,1,.47,1),(620,1.04,18,6,-7,1.32,1,1.26),
       (646,1,10,6,-9,1.18,.6,1.25),(656,.93,6,13,-13,.54,0,.97),(675,.88,6,16,-11,-.44,0,.82),
       (690,.78,1,18,-8,-.81,0,.9),(702,.7,-3,20,2,-.36,0,.83),
       (708,1.13,18,6,-6,.05,.79,.43),(714,1.04,9,5,-1,-.3,0,.74),
       (723,.84,4,16,-13,.93,.34,1.05),(744,.75,2,18,-12,.93,.42,1.05))
    for t in (86,106,172,212,246,304,330,375,412,448,484,518,560,612,668,716):
        op*=1-acento(f,t,3.8)
    rojo=K(f,(105,.4),(155,.14),(241,.03),(262,.67),(406,.64),(425,.04),(677,.08),(726,1.43))
    rostro,vis=cabeza(giro)
    rub,oj,cej,b=rasgos(giro,dx,dy,op,al,dif,rot,son,w,lab,limit(son),rojo,ojo)
    if habla:
        v=float(re.search('data-apertura="([0-9.]+)"',habla)[1])
        b=g(habla,43*giro+.45*dx,110+.51*dy+3*v,-3*dif/14,.97,1)
        rostro=rostro.replace('cy="0" rx="220" ry="220"',f'cy="{4*v}" rx="220" ry="{220+4*v}"',1)
    sudor=''
    for t,fin in [(285,340),(678,750)]:
        u=paso(f,t,t+7)*(1-paso(f,fin-6,fin))
        if u:
            gota=path('M0 -23 C-2 -12 -15 1 -15 12 A15 15 0 0 0 15 12 Q15 3 0 -23Z','#73dbea',4.5)+line('M-8 9 Q-11 13 -6 16',5,'#fff')
            sudor+=g(gota,(-145 if t<600 else 152),11+paso(f,t,fin)*61,9 if t<600 else -9,u)
    return rostro+vis+rub+oj+cej+b+sudor

def mano_i(f,p,off,S,pv,sh):
    # Centro del asa. Se suelta al terminar de abrir, reaparece en el mismo guante.
    if f<111:
        fase=sin((f-1)*pi/7+.7)
        vuelo=(1-paso(f,57,68))
        u=S/360
        dx,dy,rot=interpola(f,(1,76,108,-3),(35,76,111,0),(55,68,109,5),
                    (62,116,85,-19),(67,101,109,-10),(73,69,135,9),(79,74,132,0),
                    (96,82,130,-1),(102,111,96,-10),(106,131,18,-9),(111,126,-76,4))
        h=sh+u*V(dx+vuelo*30*fase,dy+vuelo*9*cos(f*.88))
        return h,rot-vuelo*(12*fase+4),1
    if f<=164:
        h=uv(p['asa'])+off
        return h,K(f,(111,4),(118,-2),(124,3),(132,-4),(141,1),(150,-2),(157,0)),1
    dx,y,rot,ag=interpola(f,
       (164,0,498,0,1),(166,0,498,0,.84),(169,0,487,0,0),(174,-49,470,0,0),
       (179,-91,563,0,0),(187,-78,676,0,0),(194,-78,696,0,0),(203,-35,649,0,0),
       (214,-86,695,0,0),(223,-54,667,0,0),(231,-74,693,0,0),(239,-57,682,0,0),
       (241,-53,684,5,1),(244,-46,730,18,1),(249,-60,681,-9,1),(256,-25,621,-6,1),
       (261,-34,643,3,1),(268,-52,674,6,1),(285,-62,699,-3,1),(298,-26,637,-4,1),
       (307,-35,654,6,1),(318,-52,679,-4,1),(330,-41,655,2,1),(346,-22,625,6,1),
       (358,-15,573,-5,1),(368,-29,620,6,1),(375,-53,694,-4,1),(383,-60,685,3,1),
       (400,-68,701,0,1),(410,-56,689,-1,1),(425,-36,654,2,1),(435,-53,682,0,1),
       (448,-42,695,1,1),(454,-9,591,-8,1),(462,2,465,-4,1),(467,0,473,1,1),
       (471,0,498,0,1),(476,0,498,0,1),(481,0,488,0,0),(484,-13,461,0,0),
       (491,-35,518,0,0),(500,-64,680,0,0),(515,-71,696,0,0),(525,-59,669,0,0),
       (537,-37,602,0,0),(548,-31,591,0,0),(551,-32,602,0,0),(553,-37,615,2,1),
       (557,-48,701,-11,1),(563,-29,638,7,1),(569,-37,664,-2,1),(578,-33,653,1,1),
       (591,-56,685,-1,1),(603,-66,710,4,1),(616,-36,630,-4,1),(623,-24,596,4,1),
       (633,-28,605,0,1),(651,-33,614,1,1),(667,-53,679,-2,1),(681,-69,706,2,1),
       (698,-65,699,0,1),(707,-45,669,3,1),(713,-64,704,-4,1),(725,-65,693,0,1))
    x0=pv[0]+208
    if f<186:x0=mix(1685,x0,paso(f,169,186))
    if 448<=f<=500:x0=mix(x0,1685,paso(f,448,462)*(1-paso(f,482,500)))
    return V(x0+dx,y),rot,ag

def mano_d(f,pv):
    # Muñeca, giro de la mano y separación. La palma se ofrece bajo el timbre.
    dx,y,ang,op=interpola(f,
        (181,-131,687,-66,.18),(188,-189,589,8,.35),(195,-224,501,74,.93),(203,-221,499,90,1),
        (209,-205,527,91,1),(216,-151,648,6,.46),(225,-125,691,-64,.1),(241,-123,698,-68,.12),
        (245,-188,642,-31,.9),(251,-159,658,-40,.68),(259,-128,684,-62,.21),
        (268,-184,523,57,.99),(277,-177,556,32,.98),(300,-144,643,-33,.43),
        (310,-124,663,-57,.18),(316,-197,506,75,1),(326,-183,537,49,.97),
        (337,-140,634,-13,.91),(345,-68,605,-146,.74),(355,-88,613,-159,.89),
        (364,-184,560,26,1),(374,-169,598,-3,.99),(389,-147,649,-43,.47),
        (408,-120,692,-62,.12),(419,-127,671,-43,.33),(427,-197,521,68,.99),
        (438,-184,550,34,.97),(451,-127,689,-56,.14),(461,-145,670,-38,.33),
        (473,-112,691,-63,.16),(481,-104,680,-70,.22),(487,-94,616,-22,.38),(490,-119,585,7,.38),
        (493,-142,578,5,.37),(498,-142,577,6,.36),(508,-204,476,5,.36),
        (514,-199,481,6,.36),(523,-142,578,5,.36),(526,-142,578,5,.36),
        (529,-126,589,3,.62),(534,-98,644,-34,.84),(541,-136,683,-43,.76),
        (556,-158,682,-28,.96),(568,-145,670,-21,.98),(580,-138,677,-22,.85),
        (593,-134,680,-6,.86),(599,-134,667,0,.97),(601,-134,670,0,.97),
        (605,-139,693,-5,.93),(611,-154,634,0,.94),(619,-174,560,0,.94),
        (627,-166,583,0,.94),(640,-161,589,0,.94),(657,-160,597,0,.94),
        (673,-150,636,0,.94),(692,-167,592,0,.94),(701,-180,549,0,.94),
        (704,-183,533,6,.94),(706,-183,554,-6,.94),(710,-189,545,2,.94),
        (716,-161,598,0,.94),(727,-150,635,0,.94),(744,-151,638,0,.94))
    if 193<=f<=208:
        ang=direccion(89+round((f-193)*2.1))['wrist']
    return V(pv[0]+dx,y),ang,op

def manga(f,a,c,S,s):
    # Dos segmentos casi iguales y un polo de codo continuo. Escorzo cuando la
    # palma se acerca al pecho. Ajuste de alcance en el hombro bajo la capucha.
    v=c-a
    L=.421*S
    a=a+normal(v)*max(0,norm(v)-L)
    v=c-a
    h=sqrt(max(0,(L*.5)**2-(norm(v)*.5)**2))
    t=limit((v[1]+15)/145)
    polo=normal(V((.34+.65*t)*s,1-.94*t))
    q=polo-normal(v)*(normal(v)@polo)
    # Cuando la mano se cruza sobre el pecho, el codo sigue por fuera.
    # Mezclar antes de llegar al hombro evita invertir el plano de flexión.
    u=paso(s*v[0],4,48)*paso(norm(v),22,64)
    q=q*u+V(.74*s,.4)*(1-u)
    b=a+.47*v+q*h*.94
    if s<0 and 476<=f<=541:
        # Antebrazo hacia la cámara. El codo permanece bajo el hombro
        # durante el giro de palma, luego acompaña la elevación del objeto.
        x,y=interpola(f,(476,-35,57),(482,-18,65),(487,15,61),(494,-9,60),
            (500,-14,54),(508,-66,-7),(514,-62,-6),(521,-17,50),
            (525,-9,61),(531,16,63),(535,3,61),(541,-38,55))
        fuerza=paso(f,476,482)*(1-paso(f,535,541))
        b=b*(1-fuerza)+(a+V(x,y))*fuerza
    # Límites de proyección para ambos tramos.
    for _ in range(3):
        b=a+normal(b-a)*min(norm(b-a),.202*S)
        b=c+normal(b-c)*min(norm(b-c),.224*S)
    d=normal(c-b)
    m=tramo(a,b,c-d*min(.066*S,norm(c-b)*.7),.077*S,True,True)
    p=rect(-76,-78,152,79,16,SUN if s<0 else VIO,11)
    p+=path('M-70 -32Q-7 -4 70 -39V-16Q70 -6 61 -6H-61Q-70 -6 -70 -15Z',GOLD if s<0 else NIGHT)
    p+=line('M-51 -41V-53Q-51 -59 -44 -59H-17',7,'#fff093' if s<0 else '#b28aff')
    return m,g(p,*c,traza(b,c)-90,S*.001)

def tren(f,t,p,off,pv,S,sc,a,yaw):
    # Tras la frenada se ven las rodillas al salir. En el recorrido de vuelta
    # la cámara sigue las caras. Las pisadas van alternas, con fase de apoyo.
    fondo=normalD=''
    if f<=180:
        for nombre,punto,s in piezas(t,p,caja):
            if nombre in ('Maleta','Barra','Contacto','Tronco','MangaI','PuñoI','Palma','DedosI'):continue
            pieza=g(s,*(uv(p[punto])+off))
            if nombre=='Cara':
                if f<=71:normalD+=pieza
            elif nombre in ('MangaD','PuñoD','DedosD'):normalD+=pieza
            else:
                fondo+=pieza.replace('id="sombra"',f'id="sombra{nombre}"').replace('url(#sombra)',f'url(#sombra{nombre})')
    else:
        fondo=luz(pv[0],933,156,25,.37,'sombra')
        piernas=''
        for s in (1,-1):
            # La planta no viaja con la pelvis. Despega por la puntera y se
            # apoya de talón. La rodilla queda por delante del tobillo al pasar.
            if f<300:
                if s<0:
                    x,z,rot=interpola(f,(188,1425,0,0),(191,1412,27,-14),(195,1306,42,1),
                          (198,1225,14,9),(199,1210,0,0),(207,1210,0,0),
                          (209,1193,24,-19),(213,1038,56,-8),(217,893,32,14),
                          (220,851,9,10),(221,848,0,0))
                else:
                    x,z,rot=interpola(f,(197,1439,0,0),(199,1417,24,-17),(203,1263,50,-7),
                          (207,1044,27,17),(209,989,11,13),(210,977,0,0))
            else:x,z,rot=pv[0]+s*59,0,0
            perfil=paso(f,186,197)*(1-paso(f,218,229))
            h=pv+V(s*(40-33*perfil),-1)
            pie=V(x,921+s*3-z)
            medio=.5*(pie+h)
            arco=sqrt(max(0,115**2-(norm(pie-h)*.5)**2))
            ro=medio+normal(V(h[1]-pie[1],pie[0]-h[0]))*arco*(.66*perfil+.18*limit(z/35))
            fondo+=luz(x,933+s*3,63,10,.75*math.exp(-z*.053),'sombra')
            piernas+=tramo(h,ro,pie-V(0,13),.086*S,False)
            ang=1 if s<0 or f<259 else -1
            piernas+=g(rect(-49,-87,98,90,10,'#27214a',6)+zapatilla(),*pie,rot,ang*sc*(1+.18*perfil),sc)
        fondo+=piernas
    vaiven=12*sin(p['fase']-.35)*p['carrera'] if f<65 else (sin(f*.65)*2.1+sin(f*.23)*2)
    ropa=g(sudadera(yaw)+cordones(yaw,a,vaiven),0,-458)
    return fondo+g(ropa,*pv,a,sc),normalD

def estrella(x,y,d,ang=0):
    return g(path('M0 -1 Q.06 -.09 .82 0 Q.06 .09 0 1 Q-.06 .09 -.82 0 Q-.06 -.09 0 -1Z','#fffdda',.072,'#ffc125'),x,y,ang,d)
def regreso(f,fin,pos,inicio,radio):
    # La misma figura traza cada viaje. Nunca se duplica el objeto.
    u=f-fin+72
    if u<0 or u>85:return pos,0,'',''
    peq=radio<60
    dx=-24 if fin==241 else (-142 if peq else 148)
    dy=-108 if fin==241 else (-134 if peq else -101)
    def arco(t):
        t=limit(t)
        return inicio+(pos-inicio)*(.5*t+.5*t*t)+V(dx,dy)*4*t*(1-t)
    tras=delante=''
    if u<=61:
        # Tres pulsos. Cada marca queda encendida durante la cuenta.
        y=inicio[1]+(29 if peq else 64)
        r=u%24
        fuerza=(1-paso(r,0,14))*.8+paso(u,53,61)*.68
        tras+=luz(inicio[0],y,radio*1.72,radio*1.46,.36+.38*fuerza)
        for i in range(3):
            n=u-24*i
            if n<0:break
            x=inicio[0]+(i-1)*21
            yy=inicio[1]-31-4*sin(n*.21)
            tam=1+.8*acento(n,3,4)
            delante+=luz(x,yy,27*tam,27*tam,.78)
            delante+=estrella(x,yy,10*tam)
        for j in range(3):
            a=u*.093+2*pi*j/3
            xx=inicio[0]+(radio+15)*cos(a)
            yy=y+(.69*radio+10)*sin(a)
            delante+=estrella(xx,yy,(5+fuerza*7)*(.7+.3*sin(u*.17+j)),u*4)
        return inicio+V(0,-paso(u,54,61)*8),0,tras,delante
    t=(u-61)/11
    pt=arco(t) if u<72 else pos
    ang=(-1 if peq else 1)*sin(pi*limit(t))*16
    if u<=77:
        # El rastro enmarca el volumen sin ocultar el asa.
        trozos=[arco(max(0,t-q/16)) for q in range(11)]
        for j,col,w in [(0,'#ffb347',33),(1,'#ffed86',17),(2,'#fffeef',7)]:
            for i,(p,q) in enumerate(zip(trozos,trozos[1:])):
                ft=1-i/10
                for orilla in (-1,1):
                    delta=V(0,radio*.72+orilla*radio*.47*ft)
                    tras+=alfa(line(f'M{grad(p+delta)} L{grad(q+delta)}',ft*w,col),ft*(.48+j*.22)*(1-paso(u,72,77)))
        for j in range(8):
            x,y=arco(t-j*.07)
            tras+=estrella(x+sin(j*3.6)*32,y+radio*(.5+.91*sin(j*2.7)),(14-j)*(1-paso(u,71,77)),j*13)
        tras+=luz(*(pt+V(0,.66*radio)),radio*2.1,radio*2.1,.94)
    if 72<=u<85:
        for i in range(9):
            b=2*pi*i/9
            x,y=pt+V(0,radio*.67)+V(cos(b),sin(b))*(radio+8+(u-72)*5)
            delante+=estrella(x,y,(1-paso(u,72,85))*(13+i%3*3),i*14)
    return pt,ang,tras,delante

def equipaje(f,p,off,S,pv,sh):
    h,ang,ag=mano_i(f,p,off,S,pv,sh)
    u=S/360
    w=h-u*V(28.8,3.6)
    m,pu=manga(f,sh,w,S,1)
    atras,delante=agarre(ag)
    irot=K(f,(174,0),(190,57),(206,25),(223,65),(233,43),(240,0),
            (487,0),(500,57),(520,54),(537,0))
    def guante(r):return g(g(r,80,10),*w,irot,.001*S)
    z=V(1685,498)
    fin=241 if f<=440 else 553
    libre=fin-72<=f<fin
    # El destino durante el vuelo es el del contacto. Así el rastro no salta
    # al caer el brazo por el peso.
    destino=h
    if libre and f>=fin-11:
        _,p2,o,s,_,pel,*_,h2=base(fin)
        destino=mano_i(fin,p2,o,s,pel,h2[1])[0]
    loc,rot,tr,br=regreso(f,fin,destino,z,78)
    if libre:ang=rot
    if 164<=f<=168 or 471<=f<=480:loc=z
    cuadro=g(caja(),0,110)
    bar=g(asa(),0,0,0,.346)
    def pos(r):return g(r,*loc,ang,u)
    som=luz(z[0],608,95,9,.95,'sombra') if 157<=f<=230 or 471<=f<=542 else ''
    return som+tr+pos(cuadro)+m+guante(atras)+pos(bar)+guante(delante)+pu+br

@lru_cache(maxsize=24)
def metal(u,dt):
    # La sombra se coloca en el plano del mostrador.
    obj=timbre(u,dt).replace(luz(3,53,65,8,.95,'sombra'),'')
    return g(obj,-1714,-609)

def izquierda(f,pv,S,sh):
    ini=V(1278,609)
    som=luz(1281,609,65,8,.95,'sombra')
    if f<=180:return som+g(metal(0,-1),*ini),''
    w,ang,ab=mano_d(f,pv)
    m,pu=manga(f,sh,w,S,-1)
    manoD=g(mano(ab,.15+.17*sin(f*.25)),*w,ang,.395)
    if f<488:return som+g(metal(0,-1),*ini),m+manoD+pu
    if f<529:
        pos=ini if f<=498 or f>=523 else w+V(-40,31)
        obj=g(metal(.87*acento(f,493,3),f-493 if f<522 else f-523),*pos)
        # Al agarrar el borde el pulgar queda por delante y la palma detrás.
        t=paso(f,488,491)*(1-paso(f,526,529))
        agarra=path('M5 -12 C-9 -24 -34 -24 -39 -16 C-43 -7 -28 -6 -24 -5 Q-40 -8 -40 2 C-40 8 -34 9 -28 10 Q-39 9 -36 18 Q-33 25 -17 23 Q-5 24 6 11','url(#guante)',2.9)
        agarra+=path('M2 -13 C-17 -32 -37 -21 -33 -11 Q-30 -6 -22 -7 L-14 -4','url(#guante)',2.85)
        pulgar=alfa(g(agarra,*w),t)
        return (som if f<=499 or f>=523 else ''),m+manoD+obj+pulgar+pu
    # Recepción por la base, con tres dedos bajo el metal y el pulgar
    # alrededor del lado de la corona. El botón baja con la yema.
    t=f-706
    gesto=paso(f,696,704)*(1-paso(f,707,713))
    pr=acento(f,706,2)
    if f>=591:
        d=interp('M5 -14 Q-11 -28 -29 -16 Q-39 -12 -54 -14 L-71 -20 C-86 -26 -92 -9 -78 -3 L-56 4 L-73 4 Q-91 4 -82 16 Q-78 20 -56 18 L-63 21 C-75 29 -66 38 -54 34 L-28 25 Q-9 24 7 11Z',
                 'M5 -14 Q-8 -21 -26 -13 Q-39 -6 -54 -10 L-70 -12 C-86 -17 -87 -1 -77 3 L-59 9 L-71 8 Q-83 6 -77 18 Q-72 23 -56 23 L-56 24 C-58 32 -47 32 -40 31 L-22 26 Q-4 24 7 11Z',paso(f,591,601))
        palma=path(d,'url(#guante)',2.9)+line('M-59 9 Q-48 12 -35 10 M-56 23 Q-45 24 -34 21',2.2,INK)
        pulgar=interp('M-22 4 Q-30 -9 -21 -20 Q-17 -36 -11 -38 Q0 -42 1 -30 L2 -15 Q5 -8 6 -5',
                      f'M-20 1 Q-22 -13 -18 -31 Q-18 {-58+pr*4} -42 {-62+pr*4} Q-51 {-66+pr*4} -48 {-75+pr*4} L-42 {-79+pr*4} Q-1 -79 3 -12',gesto)
        manoD=g(path(pulgar,'url(#guante)',2.8)+palma,*w,ang)
    loc=w+V(-41*cos(radians(ang))+11*sin(radians(ang)),-11*cos(radians(ang))-41*sin(radians(ang)))
    pos,rot,tr,br=regreso(f,601,V(1285,659) if f<601 else loc,ini-V(0,53),49)
    if f<601:pos+=V(0,53*(1-.5*limit((f-590)/11)-.5*limit((f-590)/11)**2))
    obj=g(metal(pr,t),*pos,rot+(ang if f>=601 else 0))
    if f<=590:return som+tr+obj+br,m+manoD+pu
    return '',m+manoD+pu+tr+obj+br

def accion(f):
    t,p,off,S,sc,pv,c,a,b,yaw,sh=base(f)
    texto=boca(f)
    dialoga=314<=f<=373 or 421<=f<=475
    persona=empleada(f,'' if dialoga else texto)
    obj,brazo=izquierda(f,pv,S,sh[0])
    torso,otro=tren(f,t,p,off,pv,S,sc,a,yaw)
    maleta=equipaje(f,p,off,S,pv,sh[1])
    cabezaD=g(cara(f,texto if dialoga else ''),*c,b,sc) if f>71 else ''
    actor=torso+maleta+otro+cabezaD+brazo
    if f<16:actor=cut('entrada',path('M222 -50 L231 805 H2240 V-50Z'),actor)
    pared=pintura()+cut('tope',rect(1173,-115,1155,703,0,'black'),persona)
    brillo=''
    if f<51:brillo=luz(322,249,371,375,.125*(1-paso(f,29,52)))
    for j in range(15):
        x=73+(57.2*j)%722+14*sin(f*.025+5*j)
        y=124+((j*193)%599)+f*.16+10*cos(j+.017*f)
        brillo+=alfa(oval(x,y,1.3+j%3,1.3+j%3,'#fffada'),.31+.3*sin(f*.052+j))
    return pared+obj+actor+brillo
