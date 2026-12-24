"""Actuación 2D de la hermana, aislada en cuerpo y guantes.

El centro y el radio definen el contacto entre la mano y el futuro objeto 3D.
Las dos capas usan las coordenadas del personaje en la toma original.
"""
from math import atan2, cos, degrees, hypot, radians, sin, sqrt
import re

from biblioteca.identidad.dibujo import (
    cut, group, limit, line, mix, oval, path, rasgos, rect,
)
from biblioteca.expresion.pestanas import ojo
from biblioteca.expresion.poses import serie
from biblioteca.actuacion.gesto import mano
from biblioteca.voz.bocas import dibujar
from biblioteca.reparto.reparto import curva

CORAL = 'url(#lanCoral)'
BRONCE = 'url(#lanBronce)'
PELO = 'url(#lanPelo)'
CREMA = '#ffefce'
TEJA = '#ab214d'
GUANTE = 'url(#guante)'
ESCALA = 138/220
TIMON = -72,-207
RADIO = 68

DEFS = """<defs>
<linearGradient id="lanCoral" x1="13%" y1="5%" x2="73%" y2="100%">
 <stop stop-color="#ff9659"/><stop offset=".36" stop-color="#ff5c51"/><stop offset=".7" stop-color="#ec365c"/><stop offset="1" stop-color="#ac2253"/>
</linearGradient>
<linearGradient id="lanBronce" x1="23%" y1="0%" x2="60%" y2="100%">
 <stop stop-color="#fff68a"/><stop offset=".45" stop-color="#ffcb23"/><stop offset="1" stop-color="#f58623"/>
</linearGradient>
<linearGradient id="lanPelo" x1="22%" y1="5%" x2="70%" y2="92%">
 <stop stop-color="#98516d"/><stop offset=".52" stop-color="#60335d"/><stop offset="1" stop-color="#34204e"/>
</linearGradient>
<radialGradient id="lanCara" cx="30%" cy="38%" r="67%">
 <stop stop-color="#fff"/><stop offset=".54" stop-color="#fffcff"/><stop offset=".81" stop-color="#f2eeff"/><stop offset="1" stop-color="#d3cef4"/>
</radialGradient>
</defs>"""


def alpha(dibujo, a):
    if a <= 0:
        return ''
    return f'<g opacity="{min(a,1):.3f}">{dibujo}</g>'


def estrella():
    d = ('M-5 -27 Q0 -37 5 -27 L12 -14 L27 -12 Q38 -11 30 -2 L19 8 '
         'L22 23 Q23 34 13 29 L0 22 L-14 29 Q-23 33 -21 23 L-19 8 '
         'L-30 -3 Q-37 -11 -26 -12 L-12 -14Z')
    return (path(d, BRONCE, 4.7)
            +line('M-21 -6 L-8 -8 L-1 -22',4.4,'#fff8bc')
            +path('M-16 21 L0 12 L17 21 L14 25 L0 19 L-15 26Z','#f49228'))


def capucha():
    d = ('M-90 124 C-146 99 -169 63 -167 -14 C-166 -114 -103 -182 -4 -185 '
         'C104 -189 173 -111 176 -15 Q182 85 105 129 Q39 174 -90 124Z')
    s = path(d,CORAL,6)
    s += path('M38 -177 Q170 -141 173 -11 Q173 93 76 139 L91 87 C165 11 158 -119 38 -177Z',TEJA)
    s += path('M-153 -68 C-126 -169 -23 -202 59 -170 C-20 -184 -101 -149 -136 -80Z','#ffba77')
    s += line('M-153 -62 C-142 -104 -99 -153 -47 -166',6,'#ffe7a2')
    s += line('M62 -165 Q146 -128 164 -45',4,'#ff8480')
    s += oval(-2,-4,150,155,'#782048',5.5)
    return s


def flequillo():
    # Los dos mechones se abren sobre las cejas. El broche queda del lado de cámara.
    d = ('M-137 -22 C-145 -122 -64 -162 9 -151 C107 -142 156 -62 132 22 '
         'Q129 50 107 62 Q117 41 110 20 Q105 41 92 44 '
         'C107 -22 55 -34 39 -80 Q31 -65 -12 -65 Q7 -78 8 -93 '
         'C-26 -63 -77 -77 -106 -62 Q-127 -50 -137 -22Z')
    s = path(d,PELO,5)
    s += path('M-126 -66 C-95 -145 -6 -162 63 -128 Q7 -132 -21 -108 L-14 -119 Q-43 -102 -84 -98 L-71 -108 Q-103 -98 -126 -66Z','#b96572')
    s += line('M-104 -105 Q-80 -127 -46 -134 M-30 -137 L-22 -138',5,'#ffba94')
    s += path('M56 -85 Q116 -62 118 16 Q114 -22 86 -35 Q99 -35 105 -31 Q69 -59 56 -85Z','#9a4c6b')
    s += line('M119 1 Q120 19 113 31',3,'#c07084')
    s += group(estrella(),88,-86,16,1.04)
    return s


def gesto(f):
    a = lambda *c: serie(f,*c)
    # Primero explora con la mirada. La cabeza la alcanza en segundo término.
    g = a((135,-.93),(153,-.66),(168,-.76),(185,-.97),(202,-.79),(220,-.96),
          (329,-.94),(346,-.67),(360,-.98),(463,-.85),(475,-1),(764,-.72),
          (781,-.99),(811,-.95),(837,-.8),(856,-1),(885,-.92),(913,-.72),(958,-.83))
    dx = a((145,-27),(150,-2),(164,-8),(167,-36),(185,-24),(192,0),(204,1),(207,-31),
           (229,-22),(322,-16),(331,-33),(336,-31),(339,9),(349,11),(353,-29),
           (375,-26),(454,-24),(462,-14),(467,-34),(492,-29),(759,-12),(767,-8),
           (771,-37),(783,-28),(808,-25),(813,-7),(819,-4),(822,-29),(868,-23),
           (889,-32),(900,-28),(927,-20),(942,-30),(1030,-24))
    dy = a((145,1),(150,18),(167,12),(170,-3),(186,-4),(192,17),(204,14),(208,-7),
           (220,7),(315,12),(328,1),(332,-8),(338,16),(351,13),(354,4),(370,2),
           (454,0),(469,11),(497,19),(756,16),(767,15),(771,-15),(788,-8),
           (807,-7),(813,27),(817,25),(823,-7),(858,-4),(887,-9),(917,-4),(945,-12))
    op = a((145,1.08),(154,1),(162,.75),(169,1.03),(178,1),(189,1.11),(205,.87),
           (209,1.09),(218,1.03),(310,.88),(334,1.03),(345,.92),(359,1.12),
           (370,1.05),(448,.69),(463,.81),(473,1.16),(496,1.11),(511,1.04),
           (760,.86),(768,.75),(774,1.16),(792,1.11),(813,.82),(828,.66),(842,.69),
           (859,.87),(872,1.07),(883,1),(900,1.05),(911,.98),(924,1),(953,1.01))
    for centro in (160,179,198,219,326,349,460,501,792,815,856,879,917,956,1002,1037):
        op *= a((centro-2,1),(centro,0),(centro+1,0),(centro+4,1))
    alza = a((144,12),(156,2),(170,16),(183,2),(189,11),(198,-4),(205,15),
             (219,6),(321,-3),(344,6),(355,17),(367,10),(449,-10),(460,-10),(475,14),
             (495,8),(760,3),(768,-5),(776,18),(795,14),(810,0),(818,-8),(844,-14),
             (857,-3),(869,11),(879,2),(889,13),(899,2),(909,13),(923,7),(952,12))
    tilt = a((140,-18),(160,-26),(172,-16),(196,-27),(206,-23),(223,-18),(325,-12),
             (345,-20),(362,-27),(450,-10),(469,-23),(485,-29),(510,-24),(767,-22),
             (777,-8),(797,-5),(811,4),(826,19),(845,14),(865,-8),(885,-20),(912,-5),(950,-10))
    diff = a((150,7),(162,-6),(169,-3),(178,-10),(190,4),(197,-4),(209,7),(222,3),
             (311,8),(335,-6),(353,7),(369,-4),(451,-9),(477,6),(495,2),(765,-7),(776,3),
             (805,8),(813,2),(847,-5),(870,6),(887,-7),(900,8),(917,-8),(944,11))
    smile = a((140,-1.2),(167,-1),(190,-1.15),(219,-1.2),(324,-1.1),(350,-1.28),
              (376,-.8),(450,-1.43),(476,-.66),(493,-1.1),(764,-1.32),(778,-.05),
              (797,.02),(814,-.1),(842,-.23),(863,.27),(874,.48),(883,.88),(903,1),(922,1.25),(983,1.1))
    width = a((145,.87),(224,.85),(320,.95),(362,.66),(452,1.15),(474,.65),(505,.89),
              (766,.83),(780,.49),(799,.49),(814,.98),(849,.94),(867,.78),(880,1.17),
              (917,1.12),(930,1.24),(985,1.1))
    lips = a((143,.47),(148,0),(221,0),(232,.42),(318,.34),(330,.09),(342,0),(353,.83),
             (372,.62),(445,0),(463,0),(475,1),(490,.83),(510,.63),(766,.21),(777,.94),
             (797,.78),(811,0),(866,0),(884,.36),(889,0),(915,0),(924,.91),(940,.7),
             (956,.95),(987,.53),(1012,.84),(1044,.67))
    return dict(g=g,dx=dx,dy=dy,abierto=op,alza=alza,inclina=tilt,desnivel=diff,
                sonrisa=smile,ancho=width,labios=lips,dientes=limit(smile),rojo=.48+.35*limit(smile))


def cabeza(f,boca,luz):
    p = gesto(f)
    mejilla,ojos,cejas,labios = rasgos(**p,dibujar_ojo=ojo)
    v = re.search(r'data-apertura="([0-9.]+)"', boca or '')
    a = float(v[1]) if v else p['labios']
    if not boca and p['sonrisa'] < .11:
        # La boca asustada se redondea sin que se crucen los labios al cerrarse.
        boca = dibujar('lanAsombro',32*p['ancho'],a,.38+.43*a,0,.37,p['sonrisa']*1.35)
    if boca:
        labios = group(boca,43*p['g']+.45*p['dx'],111+.51*p['dy']+4*a,
                       -3*p['desnivel']/14,.95,1)
    facciones = (mejilla+ojos+cejas+labios).replace('limiteRubor','lanMejilla').replace('labio','lanLabio')
    s = capucha()
    s += oval(0,3*a,138,138+3*a,'url(#lanCara)',5.7)
    s += cut('lanPeloSombra',oval(0,0,135,135,'black'),
             alpha(path('M-148 -1 Q-129 -69 -53 -62 Q-8 -53 36 -70 Q96 -17 100 59 L160 43 V-171 H-163Z','#7661a2'),.18))
    s += alpha(path('M-125 -50 C-157 44 -92 114 -39 128 C-90 106 -135 48 -125 -50Z','#ffcb67'),.12+.78*luz)
    s += group(facciones,0,0,0,ESCALA)
    s += group(flequillo(),8*(1+p['g']),-6)
    s += alpha(line('M-163 12 Q-158 85 -83 121 M-159 -64 Q-136 -142 -57 -171',6,'#fff3ac'),luz)
    return s


def pose(f):
    a = lambda *c: serie(f,*c)
    x = a((138,52),(155,37),(171,45),(184,65),(197,39),(212,40),(224,59),(311,49),
          (331,39),(346,72),(362,55),(379,75),(447,42),(464,31),(480,73),(499,82),
          (520,62),(763,52),(772,42),(783,63),(797,64),(810,44),(817,58),(835,23),
          (845,25),(861,55),(873,62),(881,49),(896,70),(914,51),(925,68),(942,52),
          (957,69),(971,61),(1001,58),(1056,69))
    y = a((140,-447),(153,-432),(161,-422),(171,-445),(182,-437),(188,-446),(198,-419),
          (208,-451),(222,-429),(310,-430),(325,-417),(338,-444),(348,-426),(358,-458),
          (374,-438),(452,-422),(462,-413),(474,-456),(489,-440),(504,-422),(516,-440),
          (765,-419),(772,-424),(783,-455),(796,-447),(811,-422),(819,-435),(833,-409),
          (849,-424),(864,-446),(876,-441),(882,-434),(891,-462),(900,-447),(907,-455),
          (917,-438),(927,-451),(943,-444),(956,-461),(975,-446),(1046,-443))
    ang = a((145,-7),(161,-12),(174,4),(182,0),(199,-13),(209,-3),(222,-7),(310,-7),
            (333,1),(349,-9),(360,6),(379,3),(450,-11),(467,-7),(477,6),(493,2),(511,-6),
            (764,-11),(773,-4),(785,6),(800,3),(814,-10),(828,-16),(843,-11),(858,2),
            (869,4),(882,-4),(893,6),(905,3),(917,-3),(926,6),(945,-3),(960,6),(985,3))
    x += 2.7*sin(.23*f)
    y += 2.6*cos(.31*f)
    ang += 1.4*sin(.21*f)
    return x,y,ang


def giro(f):
    a = serie(f,(135,-11),(149,2),(164,-7),(179,8),(195,3),(208,11),(224,0),
              (302,-9),(322,9),(339,-16),(351,-5),(367,11),(381,7),(447,7),(461,-17),
              (480,12),(493,20),(515,-10),(750,4),(772,10),(784,5),(810,4),(818,12),
              (834,-61),(841,-58),(852,-39),(864,-28),(881,5),(891,-4),(916,1),(944,-4),
              (961,5),(990,-6),(1012,5),(1042,-5))
    return a+1.4*sin(.28*f)


def anillo(i,ang):
    theta = radians(ang)
    return TIMON[0]+i*RADIO*cos(theta), TIMON[1]+i*RADIO*sin(theta)


def agarre(i):
    # La palma abraza por detrás el aro, tres falanges y pulgar lo cruzan por delante.
    s = path('M-9 -28 Q6 -40 21 -29 Q33 -23 32 -9 L34 9 Q32 27 9 29 L-6 28Z',GUANTE,4.2)
    s += path('M9 -28 L-13 -31 C-29 -31 -31 -17 -22 -12 C-35 -11 -34 5 -23 7 '
              'C-31 13 -25 28 -12 27 L8 27 Q20 25 21 12',GUANTE,4.1)
    s += line('M-22 -12 L-3 -10 M-23 7 L-3 8',3.3)
    s += path('M20 -23 Q17 -35 1 -37 Q-22 -40 -18 -27 Q-17 -22 -5 -21 Q9 -20 11 -9',GUANTE,4)
    s += line('M-15 20 L-4 20',3,'#cac4e6')
    return group(s,0,0,0,i,1)


def abrigo(f):
    s = path('M-77 -10 Q-50 -43 -3 -46 Q49 -46 76 -14 C90 39 96 107 94 204 H-93 Q-99 86 -77 -10Z',CORAL,5.6)
    s += path('M52 -4 Q69 105 10 204 H90 Q92 41 70 -5Z',TEJA)
    s += line('M-23 3 Q-33 86 -29 190',10,TEJA)
    s += line('M-23 3 Q-33 86 -29 190',4,'#ffba76')
    for y in (35,75,115):
        s += oval(-15,y,6,6,BRONCE,3)
    s += path('M-84 -4 Q-107 -27 -89 -55 Q-65 -74 72 -62 Q114 -51 99 -15 '
              'L66 8 Q19 35 -17 12 Q-64 27 -84 -4Z',CORAL,5.2)
    s += path('M-72 -34 L87 -45 Q84 -5 -18 13 Q-65 6 -72 -34Z',TEJA)
    s += line('M-89 -38 Q-101 -9 -63 4',5,'#ffd285')
    s += line('M-16 12 Q-3 3 26 0',3.8)
    for i in (-1,1):
        cable = line('M0 0 L1 37',8)+line('M0 0 L1 37',4,CREMA)
        cable += rect(-4,34,10,14,3,BRONCE,2.6)
        s += group(cable,-18+i*24,7,-9+9*sin(f*.22+i*.45))
    return s


def brazo(hombro,muneca,i,f):
    # Dos segmentos con codo hacia abajo. En el saludo éste sale hacia cámara.
    x,y = hombro
    u,v = muneca
    dx,dy = u-x,v-y
    d = max(1,hypot(dx,dy))
    alto = sqrt(max(0,96**2-(d/2)**2))
    nx,ny = -dy/d,dx/d
    sentido = -1 if dx < 0 else 1
    ex,ey = (x+u)/2+nx*alto*sentido,(y+v)/2+ny*alto*sentido
    if i == 1 and 927 <= f <= 947:
        # Al cruzar por delante del pecho, el codo se acerca a cámara y el
        # antebrazo se acorta en proyección antes de quedar del otro lado.
        t = serie(f,(927,0),(931,1),(941,1),(947,0))
        ex = mix(ex,curva(f,(926,118),(930,143),(934,163),(937,192),(940,218),
                           (943,235),(947,241)),t)
        ey = mix(ey,curva(f,(926,-189),(930,-182),(934,-183),(937,-192),
                           (940,-217),(943,-259),(947,-277)),t)
    ang = degrees(atan2(v-ey,u-ex))
    a,b = u-22*cos(radians(ang)),v-22*sin(radians(ang))
    def arco(px,py):
        return (f'M{x+px} {y+py} L{mix(x,ex,.70)+px} {mix(y,ey,.70)+py} '
                f'Q{ex+px} {ey+py} {mix(ex,a,.25)+px} {mix(ey,b,.25)+py} L{a+px} {b+py}')
    s = line(arco(0,0),60)+line(arco(0,0),50,TEJA)+line(arco(-2,-3),42,'#fa4b50')
    s += line(f'M{x-20} {y-4} Q{x-16} {y-20} {x+3} {y-21}',4.5,'#ffb075')
    puno = rect(-28,-26,34,52,7,TEJA,4.2)
    puno += rect(-19,-24,11,48,2,BRONCE)
    return s+group(puno,u,v,ang)


def capas(f,boca='',luz=None):
    if luz is None:
        luz = serie(f,(765,0),(780,1),(800,.84),(843,.72),(876,1),(949,.75),(1056,.92))
    x,y,ang = pose(f)
    bx = 71+.54*(x-60)
    by = y+170
    r = giro(f)
    hx,hy = anillo(-1,r)
    tx,ty = anillo(1,r)
    suelta = serie(f,(217,0),(233,1))
    recoge = serie(f,(232,0),(242,1))
    mx = mix(x-144,-193,suelta)-17*sin(suelta*3.14159)
    my = mix(y+91,-173,suelta)
    lx = mix(mx,hx,recoge)
    ly = mix(my,hy,recoge)-23*sin(recoge*3.14159)
    saluda = serie(f,(926,0),(947,1))
    onda = sin((f-943)*.38)
    alza = serie(f,(925,0),(928,1),(942,1),(947,0))
    wx = mix(tx+27*cos(radians(r)),277-7*onda,saluda)
    wy = mix(ty+27*sin(radians(r)),-365+6*onda,saluda)
    wx = mix(wx,curva(f,(925,23),(930,52),(934,99),(937,166),(940,235),(943,257),(947,270)),alza)
    wy = mix(wy,curva(f,(925,-205),(930,-204),(934,-226),(937,-251),(940,-289),(943,-341),(947,-359)),alza)
    izq = brazo((bx-72,by+5),(lx+mix(23,-7,recoge),ly+19),-1,f)
    der = brazo((bx+74,by+2),(wx,wy),1,f)
    s = izq+group(abrigo(f),bx,by)+der
    s += group(cabeza(f,boca,luz),x,y,ang)
    cuerpo = DEFS+s
    s = group(agarre(-1 if recoge>.55 else 1),lx,ly,-6*(1-recoge)+r*recoge)
    if f<929:
        s += group(agarre(1),wx-27*cos(radians(r)),wy-27*sin(radians(r)),r)
    else:
        abrir = serie(f,(928,.22),(940,1))
        s += group(mano(abrir,.3).replace('sombraDedo','lanSombraDedo'),wx,wy,
                   11+saluda*(83+18*onda),.43,-.43)
    return cuerpo,s


def hermana(f,boca='',luz=None):
    return ''.join(capas(f,boca,luz))
