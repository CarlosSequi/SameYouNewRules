"""Encargada de la consigna. Controles de mirada, postura, muñeca y pulsador a 24 fps."""
from math import cos, sin, pi, atan2, degrees, radians
from biblioteca.identidad.dibujo import (
    INK, EYE, SUN, GOLD, line, oval, path, group, cut, rect, interp, limit, mix, rasgos, mano_reposo
)
from biblioteca.expresion.pestanas import ojo

VERDE='#0c797f'
SOMBRA='#11445e'
MARINO='#192e52'
LATON='#ffb330'
CREMA='#fff4c0'
ROJO='#f74936'
PELO='#382550'
ORO='url(#encOro)'
TELA='url(#encTela)'
BRILLO='#69d1c8'
GUANTE='url(#guante)'
DEFS="""<defs>
<linearGradient id="encTela" x1="25%" x2="95%" y1="0%" y2="100%"><stop stop-color="#15999a"/><stop offset="0.62" stop-color="#07737b"/><stop offset="1" stop-color="#16435f"/></linearGradient>
<linearGradient id="encOro" x1="0%" x2="60%" y1="0%" y2="100%"><stop stop-color="#fff5a2"/><stop offset=".47" stop-color="#ffcf40"/><stop offset="1" stop-color="#f28a13"/></linearGradient>
<linearGradient id="encRojo" x1="10%" x2="62%" y1="0%" y2="95%"><stop stop-color="#ff9554"/><stop offset=".4" stop-color="#fd5032"/><stop offset="1" stop-color="#cb2146"/></linearGradient>
<linearGradient id="encPelo" x1="20%" x2="75%" y1="0%" y2="100%"><stop stop-color="#654064"/><stop offset=".45" stop-color="#422b5a"/><stop offset="1" stop-color="#271d46"/></linearGradient>
</defs>"""

def paso(f,a,b):
    v=limit((f-a)/(b-a))
    return v*v*(3-2*v)

def k(f,*claves):
    if f<=claves[0][0]:return claves[0][1]
    for (a,x),(b,y) in zip(claves,claves[1:]):
        if f<=b:return mix(x,y,paso(f,a,b))
    return claves[-1][1]

def curva(f,*claves):
    """Tangentes compartidas entre los extremos de cada arco de la muñeca."""
    if f<=claves[0][0]:return claves[0][1]
    for i,((a,u),(b,v)) in enumerate(zip(claves,claves[1:])):
        if f<=b:
            t=(f-a)/(b-a)
            c,w=claves[max(0,i-1)]
            d,z=claves[min(i+2,len(claves)-1)]
            m=(v-w)*(b-a)/(b-c)
            n=(z-u)*(b-a)/(d-a)
            return u+(v-u)*paso(f,a,b)+t*(1-t)*(m*(1-t)-n*t)
    return claves[-1][1]

def pulso(f):
    return k(f,(202,0),(203,1),(204,1),(205,.4),(206,0))

def gorra():
    # Gorra de plato y distintivo de vía con dos alas.
    tela=path('M-97 -10 Q-119 -33 -109 -48 C-86 -82 38 -83 83 -54 Q99 -45 83 -20 L67 1 Q-3 -18 -97 -10Z',TELA,5)
    tela+=path('M-109 -34 C-77 -62 35 -77 86 -48 C65 -77 -80 -78 -108 -46Z','#4fc6bc')
    tela+=line('M-99 -50 Q-77 -62 -38 -65',4,'#ffe7a2')
    tela+=path('M-96 -16 C-62 -33 25 -31 76 -14 L63 11 C18 -1 -48 1 -87 15Z',MARINO,4.7)
    tela+=line('M-89 1 Q-22 -19 61 1',5.3,LATON)
    tela+=path('M66 8 C-8 -4 -49 -2 -92 11 Q-133 24 -120 39 Q-112 47 -89 36 Q-34 11 66 8Z',MARINO,4.5)
    tela+=line('M-120 36 Q-58 5 41 8',4,'#ffb822')
    tela+=oval(60,-3,6.6,6.6,ORO,2.7)
    chap=''
    for i in [-1,1]:
        chap+=group(path('M8 -5 L32 -13 Q31 -2 23 -1 Q21 6 15 7 L8 9Z',ORO,2.7),0,0,0,i,1)
    chap+=oval(0,0,14,14,ORO,3.8)
    chap+=path('M0 -8 L7 0 0 8 -7 0Z',SOMBRA)
    return tela+group(chap,-33,-17,-5)

def cabeza(f,placa=False):
    a=lambda *c:k(f,*c)
    arriba=a((160,0),(170,.2),(175,1),(189,1),(192,.53),(197,.52),(201,.98),(212,1),(218,.85),(226,1))
    pesta=a((156,1),(167,.84),(170,.73),(171,.03),(172,0),(174,1),(180,.70),(193,.72),(199,.62),
             (201,.71),(202,.04),(203,0),(205,.93),(208,.69),(216,.63),(220,.21),(221,0),(223,.93),(228,.69),(243,.70),(251,.64),(264,.75))
    alza=a((155,7),(163,25),(168,16),(176,6),(183,2),(193,-6),(197,-1),(202,7),(205,2),(214,-2),(224,14),(228,7),(246,5),(253,14),(261,8))
    desnivel=a((154,3),(167,-4),(176,-12),(185,-5),(200,-7),(204,-1),(219,-8),(226,-17),(243,-16),(252,-24),(264,-18))
    inclina=a((155,0),(166,0),(179,14),(189,19),(199,12),(205,16),(216,12),(226,9),(249,11),(264,5))
    sonrisa=a((153,.05),(164,-.28),(174,-.85),(183,-.51),(194,-.20),(202,-.58),(211,-.33),(220,-.3),(230,.47),(250,.31),(259,.94))
    giro=-.85-.15*arriba
    if placa:
        giro=-.55;arriba=.85;pesta=.92;alza=7;desnivel=-14;inclina=6;sonrisa=1.0
    facciones=rasgos(giro,dx=-16*arriba if not placa else -5,dy=22-24*arriba,abierto=pesta,alza=alza,
                   desnivel=desnivel,inclina=inclina,sonrisa=sonrisa,ancho=.94,rojo=.15,dibujar_ojo=ojo)
    facciones=''.join(facciones).replace('limiteRubor','encMejillas')
    # Moño recogido, mechas y volumen bajo la visera.
    pelo='url(#encPelo)'
    bun=oval(0,0,63,61,pelo,5.5)
    bun+=path('M-18 -59 Q-53 -33 -52 -1 C-47 -19 -31 -39 -16 -39 Q-23 -37 -24 -30 C-8 -37 18 -38 34 -30 Q11 -52 -18 -59Z','#785274')
    bun+=line('M-50 -29 Q-38 -53 -12 -55',4,'#f1ae7c')
    bun+=path('M35 -46 Q80 17 -16 57 Q45 65 57 16 Q68 -19 35 -46Z','#2e234b')
    s=group(bun,104,-128,13+2.5*sin(f*.25))
    s+=path('M49 -148 C98 -143 136 -106 146 -60 L100 -35 L31 -126Z',ORO,5)
    s+=path('M-126 18 C-170 -121 -36 -181 64 -132 Q152 -98 141 -13 Q138 51 84 78Z',pelo,5)
    s+=oval(0,0,132,132,'url(#perla)',5.5)
    sombra=path('M-139 -5 Q-124 -71 -10 -72 C37 -17 99 -36 119 28 L145 -31 L96 -140 L-98 -136Z','#d4c9e8',extra='opacity=".58"')
    s+=cut('encSombra',oval(0,0,129,129,'white'),sombra)
    s+=group(facciones,0,0,0,.60)
    s+=path('M-36 -108 C-3 -67 73 -83 105 -9 C115 6 116 26 109 40 Q158 -2 125 -75 Q92 -156 -5 -129Z',pelo,5)
    s+=path('M17 -111 Q57 -69 91 -62 Q87 -68 79 -76 Q101 -68 117 -47 Q94 -112 17 -111Z','#664167')
    s+=line('M66 -88 Q84 -73 93 -73',3.3,'#9b6681')
    s+=path('M117 -12 C102 -16 91 -4 96 14 Q97 23 105 27 Q102 17 111 15 Q119 14 120 6',PELO,4.1)
    s+=oval(116,34,8.5,8.5,ORO,3.4)
    s+=oval(114,31,2,2,'white')
    s+=group(gorra(),-39,-102,-11)
    return s

def zapatos():
    s=''
    for i,x in [(1,59),(-1,-55)]:
        dx=16*i
        pierna=path(f'M-32 331 H32 L{dx+28} 609 Q{dx+1} 619 {dx-25} 609Z','#35335e',5)
        pierna+=path(f'M17 387 L28 387 {dx+25} 601 H{dx+5}Z','#25234c')
        pierna+=group(rect(-26,-15,53,34,5,MARINO,4),dx,586)
        zapato=path('M25 -40 L32 -3 Q-14 3 -60 -1 C-62 -30 -35 -26 -23 -40Z',SOMBRA,5)
        zapato+=path('M-23 -36 Q13 -22 27 -29 L29 -7 H-55 Q-56 -24 -23 -36Z',TELA)
        zapato+=path('M-55 -9 Q-48 -17 -41 -17 Q-31 -17 -28 -9Z','#41b5af')
        zapato+=line('M-28 -29 Q-16 -23 -14 -12',6,LATON)
        zapato+=rect(-62,-8,97,14,6,'#282149',4)
        s+=group(pierna+group(zapato,dx,622,0,1 if i<0 else -.88,1),x,0)
    return s

def guerrera():
    g=path('M-76 147 Q-133 163 -75 284 L-96 380 Q-55 398 -19 385 L-10 370 L3 386 Q58 397 104 374 L77 283 Q129 148 72 140 Q5 105 -76 147Z',TELA,5.2)
    g+=path('M68 193 Q78 267 28 386 Q70 384 100 373 L74 283 L92 187Z',SOMBRA)
    g+=path('M-74 152 L-31 125 L-15 245 L-73 185 L-51 176Z',SOMBRA,4.2)
    g+=path('M60 129 L81 157 L46 181 L62 188 L-15 245 L11 132Z',SOMBRA,4.2)
    g+=path('M-43 133 L14 130 L-15 240Z','#fff7dc',3.6)
    g+=line('M-14 246 L-10 373',4,MARINO)
    for y in (254,300,346):
        for x in (-34,9):
            g+=oval(x,y,7,7,ORO,2.9)
            g+=oval(x-2,y-2,2,2.2,'#fff7c0')
    g+=rect(21,215,42,15,4,ORO,3.6)
    g+=line('M29 222 H47',2.5,'#bc6b24')
    return g

def cuello(f):
    tela='url(#encRojo)'
    s=path('M-63 106 Q-79 147 -32 169 L-8 177 L65 141 L61 108Z',tela,4.6)
    s+=path('M5 159 Q29 135 51 137 Q24 141 26 126 L-35 132Z','#bd2343')
    s+=path('M-60 125 Q-61 151 -28 158 Q-46 141 -44 117Z','#ffa45d')
    lazada=path('M-3 -3 Q20 -16 42 13 L23 15 L23 33 Q14 18 -3 13Z',tela,4.1)
    lazada+=path('M-11 0 Q16 11 9 44 L-5 34 L-18 40 Q-8 18 -21 11Z',tela,4.1)
    lazada+=path('M-20 1 Q-10 -12 1 -2 L7 8 Q3 19 -12 20 Q-23 13 -20 1Z',ROJO,4.1)
    lazada+=line('M-16 3 Q-13 -2 -8 0',3,'#ffb875')
    return s+group(lazada,-11,156,-8+3*cos(f*.24))

def manga(a,b,c):
    x,y=a
    x1,y1=b;x2,y2=c
    ang=degrees(atan2(y2-y1,x2-x1))
    dx,dy=cos(radians(ang)),sin(radians(ang))
    def brazo(dx,dy):
        return f'M{x+dx} {y+dy} L{x1+dx} {y1+dy} L{cx+dx} {cy+dy}'
    cx,cy=x2-29*dx,y2-29*dy
    d=brazo(0,0)
    s=line(d,56)+line(d,46,SOMBRA)+line(brazo(-2.6,-2),38,VERDE)
    s+=line(f'M{x-17} {y-5} Q{x-11} {y-21} {x+4} {y-18}',3.5,BRILLO)
    puno=rect(-34,-26,35,52,8,MARINO,4.6)
    puno+=rect(-22,-24,8,48,1,ORO)
    puno+=line('M-28 -18 H-25',3,BRILLO)
    return s+group(puno,x2,y2,ang)

def guante(abre,apunta):
    # La misma silueta se apoya en el índice, luego se abre para pedir la maleta.
    def trazo(inicio,fin):return interp(inicio,fin,abre)
    indice=interp(
        'M8 -15 C-11 -20 -34 -19 -43 -7 Q-51 8 -40 19 C-34 25 -26 22 -24 13 L-23 12',
        'M8 -15 C-9 -19 -34 -24 -48 -10 Q-54 -3 -50 34 C-49 44 -36 44 -34 34 L-32 19',apunta)
    dedos=trazo(indice+' C-30 30 -18 31 -15 21 C-13 28 0 25 0 16 Q7 9 10 5Z',
        'M8 -15 C-8 -15 -15 -23 -21 -28 Q-40 -46 -43 -30 C-50 -42 -64 -37 -57 -25 L-60 -28 C-68 -39 -80 -38 -77 -25 C-73 -13 -61 -2 -52 5 Q-31 23 8 17Z')
    pulgar=trazo('M3 -11 Q-2 -3 -21 -3 C-38 -4 -36 11 -24 13 Q-4 18 2 7',
        'M5 -11 Q0 -33 -15 -41 C-24 -47 -36 -38 -24 -26 Q-8 -3 2 12')
    s=path(dedos,GUANTE,3.8)
    if abre<.18:
        s+=line(trazo('M-32 19 L-30 14 M-15 21 L-14 16','M-43 -30 L-35 -20 M-57 -25 L-48 -15'),3.2*(1-abre/.18))
    if abre>.60:
        s+=line(trazo('M-31 6 L-36 8 M-37 12 L-32 13','M-43 -30 L-35 -20 M-57 -25 L-48 -15'),3.2*limit((abre-.6)/.28))
    s+=path(pulgar,GUANTE,3.8)
    return s

def brazo_derecho(f,x,y,placa):
    hombro=(-77,166)
    if placa:
        w=(-186,179)
        abre=1; apunta=1
    else:
        paso_mano=1-paso(f,165,183)
        vaiven=21*sin((f-145)*pi/10)*paso_mano
        levantar=paso(f,179,194)
        # Al tocar el timbre, el ancla se expresa respecto al botón.
        wx=curva(f,(174,-92),(181,-86),(187,-93),(190,-113),(195,-143),(199,-128),
                (202,-125),(206,-125),(212,-136),(216,-130),(223,-150),(230,-174),(239,-166),(250,-170),(264,-165))
        wy=curva(f,(176,345),(182,327),(187,265),(194,188),(197,183),(199,190),
                (202,231),(206,231),(213,177),(218,193),(226,153),(231,159),(243,164),(253,153),(264,160))
        contacto=paso(f,197,202)*(1-paso(f,205,211))
        # La yema, a 41,5 px del ancla, comparte la línea superior del botón.
        boton=556+4.1*pulso(f)-41.5-y
        w=(mix(wx+vaiven,1756-x,contacto),mix(wy,boton,contacto))
        abre=paso(f,215,228)
        apunta=levantar*(1-paso(f,211,217))
    # El antebrazo se acorta en proyección al pasar hacia delante de la chaqueta.
    # El codo permanece junto al costado, también durante el cambio de gesto.
    if placa:
        e=(-120,247)
    else:
        ex=curva(f,(147,-90),(153,-82),(162,-97),(172,-85),(181,-78),(188,-55),
                 (196,-77),(203,-58),(212,-69),(218,-71),(228,-116),(239,-112),(264,-115))
        ey=curva(f,(147,250),(171,253),(181,254),(188,243),(196,240),(203,237),
                 (212,233),(218,238),(228,245),(239,249),(264,246))
        e=ex,ey
    return group(guante(abre,apunta),*w)+manga(hombro,e,w)

def brazo_izquierdo(f,placa):
    t=1 if placa else paso(f,165,185)
    osc=19*sin((f-155)*pi/10)*(1-t)
    c=(mix(109+osc,77,t),mix(345,262,t))
    b=(mix(129+osc,155,t),mix(250,225,t))
    return group(mano_reposo(),*c,54*t,-.49,.49)+manga((84,166),b,c)

def postura(f):
    alza=1-paso(f,170,184)
    x=curva(f,(146,2488),(165,2148),(175,1958),(182,1882),(188,1894),(195,1888),
             (203,1878),(211,1893),(218,1894),(228,1876),(236,1882),(253,1878),(264,1884))
    y=curva(f,(145,287),(177,287),(181,296),(188,282),(196,277),(203,287),(213,279),
             (218,287),(226,275),(236,281),(246,280),(252,276),(264,282))+10*cos((f-146)*pi/5)*alza
    inclinacion=curva(f,(150,-8),(166,-11),(174,-4),(181,6),(188,-3),(196,-8),(203,3),
                       (210,-3),(218,-5),(225,10),(232,5),(246,6),(252,11),(264,5))
    return x,y,inclinacion,alza

def personaje(f,placa=False):
    x,y,ang,camina=postura(f)
    if placa:x,y,ang,camina=320,295,4,0
    desplazamiento=-4-12*camina-11*paso(f,216,226)
    balance=4*cos((f-145)*pi/5)*camina
    cuello_y=balance+3*cos(f*.17)
    pies=zapatos() if placa else ''
    cabeza_movil=group(cabeza(f,placa),desplazamiento,cuello_y,ang)
    s=pies+guerrera()+brazo_izquierdo(f,placa)+brazo_derecho(f,x,y,placa)+cuello(f)+cabeza_movil
    return DEFS+group(s,x,y)

def encargada(f):
    if f<148:return ''
    return personaje(f)

def figura():
    return personaje(195,True)
