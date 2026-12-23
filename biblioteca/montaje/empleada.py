"""Actuación de la encargada en la consigna. Espacio de la 03, 24 fps."""
from math import sin, cos
import re
from xml.etree import ElementTree as ET

from biblioteca.reparto import reparto as r
from biblioteca.identidad.dibujo import group, line, oval, path, rect, EYE, mix, rasgos
from biblioteca.expresion.pestanas import ojo


def _plantilla():
    # Conserva la silueta y el orden de las capas de la ficha del reparto.
    original = ET.fromstring('<g>'+r.cabeza(195, True)+'</g>')
    facciones = next(g for g in original if g.find('clipPath[@id="encMejillas"]') is not None)
    del facciones[:]
    facciones.text = '{facciones}'
    cara = original.find('ellipse[@fill="url(#perla)"]')
    cara.set('cy', '{mandibula}')
    cara.set('ry', '{radio}')
    return ET.tostring(original, encoding='unicode')


CABEZA = _plantilla()


def _pose(f, *claves):
    return [r.k(f, *((p[0], p[i]) for p in claves)) for i in range(1,len(claves[0]))]


def _rostro(f, boca):
    # La mirada sale antes que el mentón.
    dx,dy = _pose(f, (0,14,54),(227,14,54),(231,-12,40),(240,-32,23),
        (254,-32,25),(258,-26,-5),(291,-26,-4),(295,-26,20),(310,-25,19),
        (315,-22,-4),(367,-21,-4),(385,-26,-3),(431,-22,-2),(449,-20,1),
        (456,0,45),(472,1,44),(478,-24,0),(490,-24,-1),(494,-32,25),
        (519,-32,26),(528,-24,12),(535,-23,10),(540,3,44),(545,3,43),
        (551,-25,21),(571,-25,17),(577,-25,-7),(584,-24,-6),(589,-32,22),
        (593,-32,23),(601,-8,30),(617,-8,29),(622,-24,-3),(655,-24,-4),
        (660,-15,22),(668,-17,21),(672,-26,-5),(706,-26,-4),(710,-14,21),
        (717,-14,20),(720,-24,-4))
    # Apertura, elevación, desnivel, giro de las cejas y comisuras.
    ap,al,de,inc,son = _pose(f, (0,.67,0,-6,5,.3),(223,.67,0,-6,5,.3),
        (231,.84,7,-5,2,.1),(237,1,23,-3,0,-.2),(249,1,18,-6,3,-.25),
        (259,.68,0,-12,15,-.85),(267,.95,4,-3,23,-.83),(278,.76,-4,-1,18,-.9),
        (297,.73,-7,-7,22,-.9),(312,.7,-3,-9,16,-.86),
        (333,.69,1,-17,14,-.62),(362,.57,-3,-21,8,-.4),(380,.76,4,-21,14,-.82),
        (400,.86,6,-14,16,-.75),(419,.64,-4,-14,19,-.84),(449,.68,-3,-9,17,-.6),
        (465,.72,-3,-7,11,-.5),(477,.63,-2,-18,8,-.35),(490,.63,-4,-14,7,-.43),
        (501,.96,14,-6,3,-.44),(519,1,20,-7,5,-.51),(536,.78,3,-12,8,-.5),
        (548,1,19,-7,2,-.12),(565,1,16,-8,2,-.14),(582,.79,4,-17,7,-.55),
        (595,1,20,-5,2,-.13),(613,1,19,-3,0,-.07),(625,.52,-1,-21,7,-.27),
        (636,.54,1,-21,7,-.24),(651,.72,2,-25,11,-.74),(662,.8,4,-15,18,-.86),
        (674,.54,-4,-18,10,-.58),(705,.53,-4,-18,10,-.58),(710,.84,9,-14,2,-.48),
        (722,.48,-6,-19,10,-.79))
    for t in (58,147,227,254,323,375,448,480,572,620,689):
        if abs(f-t)<3:
            ap*=r.k(f-t,(-3,1),(-1,.03),(0,0),(3,1))
    g = r.k(f,(227,-.46),(238,-1),(447,-1),(460,-.73),(471,-.73),(478,-1))
    rubor, ojos, cejas, gesto = rasgos(g,dx,dy,ap,al,de,inc,son,.94,rojo=.15,dibujar_ojo=ojo)
    sorpresa=r.k(f,(232,0),(236,1),(249,1),(254,0),(494,0),(503,.66),(525,.66),
                 (535,0),(544,0),(550,.73),(564,.73),(574,0),(590,0),(598,1),(615,1),(621,0))
    apertura = sorpresa*.4
    if boca:
        valor=re.search('data-apertura="([0-9.]+)"',boca)
        apertura=float(valor[1]) if valor else .38+.24*sin(f*1.1)
    elif sorpresa:
        boca=oval(0,0,26-9*sorpresa,4+17*sorpresa,EYE)
    if boca:
        gesto=group(boca,43*g+.45*dx,110+.51*dy+apertura*3,-3*de/14,.92,1)
    facciones=rubor.replace('limiteRubor','encMejillas')+ojos+cejas+gesto
    return CABEZA.format(facciones=facciones,mandibula=2.6*apertura,radio=132+2.6*apertura)


def _trabajo(f):
    """La libreta se tumba y sale de cuadro mientras ella alza la vista."""
    baja=r.paso(f,229,246)
    y=188+135*baja
    alto=1-.70*baja
    libreta=rect(-59,-12,118,144,8,r.MARINO,4.8)
    libreta+=rect(-51,-4,102,126,5,'#fff6d5',3.4)
    libreta+=rect(-23,-15,46,16,5,r.ORO,3.8)
    for i,ancho in enumerate((61,47,64,32)):
        libreta+=line(f'M-34 {22+15*i} h{ancho}',3.7,'#b7b1b8')
    dx = (5*sin(f*.27)+3*sin(f*.86))*(1-baja)
    dy = (3*cos(f*.86)+sin(f*.24))*(1-baja)
    izq=(68+27*baja,y+59*alto)
    der=(-87-12*baja+dx,y+55*alto+dy)
    brazo=r.manga((84,166),(140-16*baja,227+22*baja),izq)
    brazo+=group(libreta,-8,y,7*(1-baja),1,alto)
    brazo+=group(r.guante(0,0),*izq,8-72*baja)
    lapiz=rect(-4,-53,8,68,2,r.LATON,2.7)+path('M-4 15 H4 L0 26Z',r.CREMA,2.4)
    lapiz+=rect(-4,-53,8,11,2,r.ROJO,2.6)
    mano=group(r.guante(0,0),*der,177+87*baja)
    mano+=group(lapiz,der[0]+30-27*baja,der[1]+24*baja,-26-55*baja)
    return brazo+mano+r.manga((-77,166),(-129+31*baja,229+23*baja),der)


def _indice(t):
    # Índice en horizontal, con el pulgar por delante de los dedos doblados.
    forma=r.interp(
        'M8 -15 C-11 -20 -34 -19 -43 -7 Q-51 8 -40 19 C-34 25 -26 22 -24 13 L-23 12 C-30 30 -18 31 -15 21 C-13 28 0 25 0 16 Q7 9 10 5Z',
        'M8 -15 C-15 -19 -66 -24 -75 -19 Q-85 -10 -72 -4 C-68 -3 -48 -4 -43 -2 L-42 -2 C-53 11 -43 21 -34 17 C-29 26 -18 24 -13 20 Q0 26 10 5Z',t)
    nudillos=r.interp('M-32 19 L-30 14 M-15 21 L-14 16',
                      'M-34 17 L-36 11 M-13 20 L-17 15',t)
    pulgar=r.interp('M3 -11 Q-2 -3 -21 -3 C-38 -4 -36 11 -24 13 Q-4 18 2 7',
                    'M-6 -15 Q-16 -23 -29 -16 C-39 -11 -41 2 -33 4 Q-27 6 -21 0',t)
    return path(forma,r.GUANTE,3.8)+line(nudillos,3.2)+path(pulgar,r.GUANTE,3.8)


def _brazos(f):
    if f<248:
        return _trabajo(f)
    # La izquierda se posa en la cintura. La derecha gira por delante
    # del cuerpo al volver, evitando que el antebrazo atraviese la maleta.
    t=r.paso(f,248,265)
    izq=(mix(95,77,t),mix(340,262,t))
    brazo=group(r.mano_reposo(),*izq,54*t,-.49,.49)
    brazo+=r.manga((84,166),(mix(124,155,t),mix(249,225,t)),izq)
    ex,ey,wx,wy,ang,abre=_pose(f,(249,-98,252,-99,341,-90,0),
        (254,-117,244,-186,308,-42,0),(259,-139,224,-215,212,1,0),
        (263,-142,208,-193,140,21,0),(268,-151,201,-209,125,5,0),
        (276,-147,208,-201,138,9,0),(282,-150,210,-203,142,8,0),
        (286,-145,204,-190,134,14,0),(289,-153,203,-210,141,7,0),
        (293,-149,203,-201,147,9,0),(296,-153,209,-211,163,-15,0),
        (306,-149,214,-208,169,-12,0),(320,-136,229,-198,173,9,0),
        (337,-129,236,-180,162,20,0),(365,-128,237,-177,165,21,0),
        (374,-121,237,-172,178,15,0),(381,-116,235,-172,158,4,1),
        (387,-124,222,-177,141,1,1),(395,-118,235,-171,165,-5,1),
        (400,-127,226,-181,154,0,1),(418,-118,231,-175,164,1,1),
        (425,-117,232,-172,161,7,1),(430,-119,232,-149,149,44,.31),
        (434,-110,245,-122,160,71,0),(439,-120,240,-73,188,115,0),
        (444,-129,235,-51,230,155,0),(450,-126,246,-69,293,220,0),
        (458,-98,249,-97,341,265,0))
    if f<326:
        dedo=r.k(f,(253,0),(262,1),(309,1),(325,0))
        mano=_indice(dedo)
    else:
        mano=r.guante(abre,0)
    # El guante debe pasar por delante del hombro, pero detrás del puño.
    manga,etiqueta,puno=r.manga((-77,166),(ex,ey),(wx,wy)).rpartition('<g transform=')
    return brazo+manga+group(mano,wx,wy,ang)+etiqueta+puno


def empleada(f,boca=''):
    x,y,a=_pose(f,(0,1911,291,-11),(227,1911,291,-11),(235,1899,278,-6),
        (241,1914,266,3),(252,1904,279,0),(259,1912,286,-5),(268,1883,272,8),
        (277,1893,281,5),(289,1888,276,8),(296,1885,280,6),(312,1893,282,3),(327,1907,279,-5),
        (370,1909,282,-7),(381,1894,276,5),(388,1889,272,8),(395,1895,280,4),(400,1883,275,9),
        (421,1893,281,5),(444,1906,282,-3),(468,1902,287,-8),(478,1904,280,4),
        (491,1902,282,5),(506,1891,280,2),(524,1895,277,1),(538,1897,289,-8),
        (553,1912,264,6),(566,1906,277,4),(582,1909,281,-6),(591,1893,288,-9),
        (601,1918,269,2),(616,1915,276,4),(626,1900,284,-6),(638,1897,281,-3),
        (651,1888,277,4),(657,1890,280,3),(662,1884,277,9),(675,1888,281,6),
        (705,1889,282,6),(710,1896,277,3),(723,1890,284,6))
    cabeza=group(_rostro(f,boca),-9,2.2*cos(f*.145),a)
    cuerpo=r.guerrera()+_brazos(f)+r.cuello(f)+cabeza
    return r.DEFS+group(cuerpo,x,y+1.6*sin(f*.11))
