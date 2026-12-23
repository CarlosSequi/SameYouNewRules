"""Estación de mediodía. Las coordenadas comparten la proyección del plató de la 02."""
from math import sin,cos,pi
from biblioteca.identidad.dibujo import group as g, rect as r, path as p, line as l, oval as o, cut
from functools import lru_cache
import random

ABIERTO=(-64,-120,2304,1296)
def alfa(s,t):
    return f'<g opacity="{t}">{s}</g>'
def grad(n,cs,d='v'):
    rad=d=='r'
    tag='radialGradient' if rad else 'linearGradient'
    ang={'v':'x2="0" y2="1"','h':'x2="1" y2="0"','d':'x2=".6" y2="1"','r':''}[d]
    stops=''.join(f'<stop offset="{i/(len(cs)-1)}" stop-color="#{c[:6]}" stop-opacity="{int(c[6:] or "ff",16)/255}"/>' for i,c in enumerate(cs))
    return f'<{tag} id="est{n}" {ang}>{stops}</{tag}>'
def t(n):return f'url(#est{n})'
def luz(x,y,w,h,opacity=1,cl='halo'):
    return alfa(o(x,y,w,h,t(cl)),opacity)
def pintura():
    return '<defs>'+''.join(grad(*spec) for spec in [
        ('muro',['c08c76','edc695','f9e4b7','ffebc1','d8a985']),
        ('azul',['244055','446d78','39556b','274055'],'h'),
        ('viga',['83524e','ad6851','693947'],'h'),
        ('laton',['bf722f','ffcf70','fff0b0','e8a047','ac5c30'],'h'),
        ('oro',['fffad5','fcdc90','e2a35c','a75630']),
        ('metal',['275369','367c85','417782','34536a']),
        ('casilla',['7b97a0','698898','5f7c8f'],'d'),
        ('fondo',['579ec8','86d3ec','ffecc2']),
        ('suelo',['cf9778','f5c69c','edb289','a46b66']),
        ('baldosa',['e5be94','ffd2a0','e5a678']),
        ('madera',['fed694','ffdd9e','c77c46']),
        ('mesa',['b76a48','844146','462e42']),
        ('mostrador',['243c52','226571','2c6e75','19515f']),
        ('halo',['fffedf','ffe1969a','ffdd8400'],'r'),
        ('sombra',['351f3bde','402941a0','1d234500'],'r'),
        ('velo',['fff8c899','ffe4b160','ffd39600'],'h'),
        ('hoja',['6eac84','38807a','214756'],'d'),
        ('pomo',['fffbd6','ffdd70','ec8537','a9452e'],'d'),
        ('rojo',['ff9860','ef5944','c02f3a'],'d'),
        ('cuero',['ffce75','f5a244','ba4b32']),
    ])+'</defs>'

def ala():
    return p('M-25 -14 H-84 L-73 -4 H-25 Z M-25 1 H-68 L-59 9 H-25 Z M-25 14 H-54 L-47 20 H-25Z','#ffde92')
def maleta_signo():
    b=ala()+g(ala(),0,0,0,-1,1)
    b+=l('M-10 -14 V-20 Q-10 -24 -6 -24 H6 Q10 -24 10 -20 V-14',5,'#ffecb3')
    b+=r(-24,-14,48,36,6,'#ffe8a6')+l('M-13 -13 V21 M13 -13 V21',3.3,'#995944')
    return b

def reloj():
    b=o(5,11,101,101,'#68404b')+o(0,0,102,102,'#193d52',5,'#51313e')
    b+=o(0,0,94,94,t('laton'))+o(0,0,86,86,'#fff6d8',6,'#293b53')
    b+=l('M-67 37 A76 76 0 0 1 54 -54',6,'#eed0a6')
    for j in range(60):
        b+=g(l('M0 -63 V-74' if j%5==0 else 'M0 -71 V-74',5 if j%5==0 else 2,'#293b53'),0,0,j*6)
    b+=l('M-32 -19 L0 0 43 -37',7,'#253950')+l('M5 -12 L-20 50',3,'#f0794a')+o(0,0,7,7,'#fe9853',3,'#382d44')
    b+=alfa(p('M-83 -9 A84 84 0 0 1 23 -81 L-70 43Z','white'),.22)
    return b

def pasillo():
    # Cristal al fondo y jamba izquierda en la misma silueta que la máscara de la 02.
    b=r(162,32,515,788,8,t('fondo'))
    b+=p('M177 250 Q220 219 240 235 Q255 192 306 214 Q341 208 357 236 L438 247Z M450 340 Q489 311 515 313 Q552 260 591 289 Q636 276 669 327Z','#fff7db')
    b+=p('M176 453 L281 330 348 379 451 339 530 411 671 305 V580 H176Z','#a3c8c0')
    b+=p('M165 455 L227 404 317 433 402 387 521 417 583 381 660 449 V621 H165Z','#80afa8')
    rng=random.Random(61)
    for x in range(208,658,34):
        h=rng.randint(396,472)
        b+=r(x,h,33,160,1,rng.choice(['#fddcb0','#9abcb3','#d7c7a2']))+p(f'M{x-4} {h} l18 -13 22 13Z','#cd8e70')
    b+=r(176,493,481,226,0,'#468183')+r(176,500,481,11,1,'#306075')
    for x in (185,342,503,640):
        b+=r(x,53,13,455,1,'#335469')+r(x,94,3,396,1,'#f7d893')
        if x<640:b+=r(x+9,521,130,148,5,'none',5,'#316272')+r(x+13,525,123,141,3,'none',2,'#80a99b')
    b+=r(182,254,462,10,1,'#4e6f77')+r(179,257,462,3,1,'#fff2c6')
    b+=r(179,484,484,11,2,t('oro'))+r(170,691,498,20,1,'#29465f')+r(176,703,486,12,2,'#203d56')
    b+=alfa(p('M210 410 L431 62 H490 L238 470 H207Z M366 490 L623 100 H713 L455 490Z','white'),.19)
    b+=luz(341,372,500,424,.72)
    b+=p('M174 715 H649 L681 821 H162Z','#efc69f')+p('M427 715 L234 821 H641 L628 715Z','#fedfb5')
    b+=l('M206 752 H644 M199 800 H648 M460 716 L341 818 M595 716 L516 818',2,'#d7a982')
    b+=p('M193 193 L221 174 231 812 179 837Z','#724a47')+p('M664 196 L632 171 629 805 674 833Z','#bb7047')
    b+=p('M209 178 L220 170 230 800 223 812Z','#9f684e')+l('M222 178 L231 806',4,'#ffdf95')
    return b

def arquitectura():
    b=r(-80,-130,2400,1060,0,t('muro'))
    # Zócalo de azulejo esmaltado y cenefa.
    b+=r(-80,566,2450,256,2,t('metal'))
    for i in range(-1,23):
        x=i*109
        b+=r(x,595,105,193,6,'none',3,'#315769')+l(f'M{x+3} 630 V601 H{x+103}',2,'#6b9891')
    b+=r(-80,554,2400,28,2,t('mesa'))+r(-80,554,2400,8,2,t('oro'))+r(-80,576,2375,4,0,'#f1bb6f')
    b+=r(-80,786,2400,34,2,'#283e57')+r(-80,789,2400,4,2,'#b67b50')
    b+=r(-80,-125,2400,133,2,t('mesa'))+r(-80,-12,2400,15,2,t('oro'))
    b+=alfa(p('M-80 4 H2290 V80 H1620 L1220 178 1120 150 755 112 20 57Z','#824964'),.13)
    for x in (30,765,1121):
        b+=r(x,29,6,514,2,'#d19970')+r(x+6,30,3,515,2,'#ffe4b0')
    b+=r(777,33,325,498,12,'none',4,'#d5a779')
    b+=r(783,39,314,487,10,'none',2,'#fff2bd')
    b+=g(reloj(),935,103,0,.78)
    b+=p('M172 741 V145 Q172 10 324 10 H536 Q664 10 664 161 V754Z','#305571')
    b+=pasillo()
    for x in (139,650):
        b+=r(x,143,50,680,1,t('viga'),4,'#492d40')+r(x+4,149,7,668,0,'#e8a059')+r(x+18,149,10,668,0,'#69393f')
        b+=r(x-7,689,63,137,6,'#325466',4,'#26344b')+r(x-10,679,69,18,3,t('oro'),3,'#683741')
        b+=r(x-8,798,66,33,3,t('azul'),3,'#392c40')
    # Montante en arco, abanico de hierro y vidrio.
    b+=p('M136 181 V146 C138 -158 698 -158 700 146 V181Z',t('viga'),6,'#442e3c')
    b+=p('M171 136 C203 -86 642 -90 665 136Z',t('fondo'),9,'#26354d')
    for x,y in [(200,74),(244,33),(320,0),(417,-23),(519,4),(589,31),(635,73)]:
        b+=l(f'M418 142 L{x} {y}',9,'#345466')
    b+=p('M282 137 C298 34 539 34 549 137Z','#2d5762',7,'#26354d')+g(maleta_signo(),416,99,0,1.08)
    b+=r(115,132,610,33,5,t('mesa'),5,'#5e3a40')+r(116,131,608,8,2,t('oro'))
    b+=r(185,162,466,27,0,'#693b41')+r(183,167,468,6,0,'#dfa05a')
    b+=alfa(p('M139 276 L0 122 V-100 H176 L318 -12 477 -8 824 344 824 488Z','#fff2bc'),.12)
    return b

def consigna():
    b=r(1160,-22,1146,676,39,'#9b6150')
    b+=r(1180,-24,1133,676,40,t('viga'),7,'#563341')
    b+=r(1216,48,1070,590,19,'#34445b',9,'#8e5748')
    # Taquillas, los valores próximos evitan que las divisiones compitan con los ojos.
    for j in range(4):
        for i in range(7):
            a=r(0,0,149,127,7,t('casilla'),3,'#43596c')+l('M3 118 V10 Q3 3 12 3 H140',3,'#aac1bc')
            a+=l('M11 123 H140 Q146 123 146 115 V18',3,'#546478')
            a+=r(49,31,53,14,4,'#465569',3,'#637788')+r(51,30,49,6,2,'#d8ae79')
            a+=r(57,58,35,18,1,'#b8b49b',3,'#5a6975')+l('M64 67 H85',3,'#8f8778')
            for x in (57,69,81):
                a+=l(f'M{x} 101 h6',3,'#465b6b')
            b+=g(a,1228+152*i,104+130*j)
    b+=alfa(r(1215,73,1090,522,5,'#416077'),.34)
    b+=r(1163,-50,1140,144,16,t('mesa'),7,'#5c3440')
    b+=r(1165,-32,1140,107,9,t('azul'),5,'#ce8147')
    b+=l('M1193 56 H1558 M1835 56 H2288',4,'#df9954')
    b+=p('M1555 31 L1608 -25 H1788 L1846 31 1792 90 H1616Z','#285067',5,'#edb265')
    b+=g(maleta_signo(),1700,30,0,1.63)
    b+=r(1195,91,1122,8,2,'#ffe8ab')+r(1170,104,1112,5,0,'#4d3647')
    b+=alfa(p('M1213 110 H2283 V149 L1213 209Z','#1b3044'),.13)
    b+=luz(1470,107,470,80,.34)+luz(2050,107,489,76,.32)
    return b

def piso():
    b=r(-80,812,2400,420,1,t('suelo'))
    def x(i,y):return round(960+(i*225+82)*(y-385)/433,2)
    for i in range(-6,7):
        for j,(a,h) in enumerate([(812,862),(862,925),(925,1012),(1012,1130),(1130,1290)]):
            tile=f'M{x(i,a)} {a} H{x(i+1,a)} L{x(i+1,h)} {h} H{x(i,h)}Z'
            if (i+j)%2==0:b+=alfa(p(tile,'#ffe5b6'),.23)
            b+=alfa(l(tile,2.4,'#a5635e'),.53)
        b+=alfa(l(f'M{x(i,812)+3} 812 L{x(i,1250)+3} 1250',2.4,'#ffe6b4'),.42)
    b+=alfa(p('M27 820 H574 L1772 1175 H532Z M628 820 H779 L2024 1176 H1843Z','#fff2c3'),.46)
    b+=alfa(p('M-80 884 L1245 1177 H753 L-80 981Z M716 808 L1968 1161 2110 1175 825 804Z','#b26054'),.23)
    b+=luz(480,865,810,164,.51)
    for i in (0,1,2):
        b+=alfa(l('M-65 '+str(1065+10*i)+' H2250',4,'#fce5a2' if i==1 else '#855357'),.57)
    for x0 in range(-36,2300,139):
        b+=alfa(p(f'M{x0} 1075 l21 -10 21 10 -21 10Z','#763b40'),.68)
    b+=luz(1580,881,960,104,.82,'sombra')+luz(817,813,275,14,.67,'sombra')
    return b

def maceta(x,y,esc=1):
    b=luz(0,-2,140,28,.74,'sombra')
    for j in [5,2,7,3,6,0,1,4,8]:
        a=(j-4)*16
        b+=g(l('M0 0 Q1 -83 -16 -166',6,'#153e52')
            +p('M-10 -128 C-97 -190 -41 -267 -78 -315 Q16 -286 6 -194 L-8 -207 Q2 -183 -10 -128Z',t('hoja'),2,'#345658')
            +l('M-11 -129 Q-7 -215 -53 -278',3,'#9bba77'),0,-64,a,.97,.83+.17*cos(j*2.7))
    b+=p('M-79 -127 H79 L61 -11 Q58 4 0 4 Q-58 4 -61 -11Z',t('viga'),4,'#422a42')
    b+=r(-88,-140,176,27,6,t('laton'),3,'#50353c')+l('M-66 -46 Q0 -37 66 -46',6,'#eeae62')
    return g(b,x,y,0,esc)

def mostrador():
    b=r(1270,803,1089,111,12,'#273149',6,'#51374b')
    b+=r(1250,625,1120,263,18,t('mostrador'),6,'#28304d')
    for x in range(1265,2321,36):
        b+=r(x,646,14,217,7,t('azul'))+r(x+17,643,3,222,1,'#58908d')
    b+=r(1248,862,1170,18,4,t('oro'),4,'#533141')
    b+=r(1253,648,1150,9,2,t('oro'))+r(1244,618,1120,28,5,t('mesa'))
    b+=r(1352,680,654,158,35,'#193d52',5,'#352844')
    b+=r(1360,687,638,144,31,'#25566a',4,'#de9d54')
    b+=r(1368,695,622,128,26,'none',1.8,'#ffe9a8')
    for x in (1389,1969):
        for y in (717,800):b+=o(x,y,4,4,t('oro'))
    b+=g(maleta_signo(),1679,757,0,1.92)
    for k in (-1,1):
        for j in range(3):
            b+=r(1679+k*214-(31-9*abs(j-1)),746+j*11,62-18*abs(j-1),3,1,'#f6b971')
    b+=p('M1234 608 L2343 610 V638 H1250 Q1233 638 1234 622Z',t('mesa'),5,'#503343')
    b+=l('M1242 624 H2324',4,'#ffb666')
    b+=p('M1236 604 L1260 590 Q1264 587 1275 587 H2340 V614 H1249 Q1224 614 1236 604Z',t('madera'),3.6,'#925046')
    b+=l('M1240 610 H2291',4,'#ffe4a3')+l('M1268 591 H2280',2,'#fffada')
    return b

@lru_cache(None)
def fondo():
    a=pintura()+arquitectura()+consigna()+piso()+maceta(42,863,.94)
    # Haces de sol y luces rebotadas sobre los planos de fondo.
    a+=alfa(p('M-80 -120 H268 L1314 806 H1062Z M349 -120 H463 L1526 806 H1402Z',t('velo')),.43)
    a+=luz(244,158,715,558,.36)+luz(837,450,569,415,.20)
    a+=alfa(r(-66,-129,2360,1400,0,'#ffebdc'),.075)
    return a

def caja():
    # Mismas fijaciones y dimensiones que la carcasa de la 02. Origen en la base.
    a=r(-58,-4,13,5,1.4,'#352a48')+r(45,-4,13,5,1.4,'#352a48')
    for x in (-27,26):
        a+=r(x-7,-89,15,8,2,t('oro'),1.8,'#652e40')
    a+=r(-68,-84,136,81,12,t('rojo'),3.6,'#58213a')
    a+=p('M-66 -21 Q-65 -12 -51 -12 H44 Q59 -12 61 -28 L63 -74 Q68 -65 66 -41 V-15 Q65 -5 54 -5 H-57 Q-66 -7 -66 -21Z','#ac2937')
    a+=l('M-63 -56 V-68 Q-63 -79 -51 -79 H32',3.3,'#ffbf81')
    a+=l('M-66 -62 H66',1.9,'#b7393c')
    for x in (-45,44):
        a+=r(x-5,-84,10,81,2,'#873041',2,'#632039')+l(f'M{x-2} -82 V-6',1.7,'#e7684b')
        a+=r(x-8,-69,16,15,3,t('oro'),1.9,'#60253b')+r(x-5,-68,10,9,2,'#ffe08a',1.3,'#b7522d')
    a+=g(r(-21,-10,42,20,3,'#ffebc4',1.5,'#922f34')+o(-14,0,3,3,'#ec8a44')+l('M-6 -3 H14 M-6 3 H6',1.7,'#995546'),24,-32,-12)
    return a

def timbre(u,dt):
    # La corona cede 12 mm. La campana no cambia de altura.
    a=luz(3,53,65,8,.95,'sombra')
    a+=r(-40,40,81,13,5,'#43283c',2.7,'#342241')+r(-37,39,74,7,3,t('oro'),2,'#49273a')
    a+=g(r(-3,4,6,17,1,'#d87533',2.1,'#6d3543')+r(-11,1,22,6,2,t('oro'),2.3,'#5d3241'),0,4.1*u)
    a+=p('M-34 40 C-34 1 34 1 34 40Z',t('pomo'),2.75,'#532c3b')
    a+=p('M-32 38 Q17 45 26 21 Q32 27 32 38Z','#c8592b')+l('M-24 28 Q-22 21 -10 17',4.4,'#fff8c0')
    a+=l('M-36 40 H36',3,'#ffe19b')
    if 0<=dt<14:
        v=dt/14
        for sign in (-1,1):
            c=''
            for j in range(3):
                x=42+v*24
                d=f'M{x} 0 l{19*(1-v)+3} 0'
                ray=g(l(d,7,'#b14b22')+l(d,4.6,'#fff99c'),0,27,-37+j*28)
                c+=ray
            a+=alfa(g(c,0,0,0,sign,1),min(1,(1-v)*2))
    return g(a,1714,556)

if __name__=='__main__':
    from pathlib import Path
    from biblioteca.identidad.dibujo import raster
    destino=Path("cache/03")
    destino.mkdir(exist_ok=True,parents=True)
    img=raster(fondo()+mostrador()+timbre(0,-1),ABIERTO,.6)
    img.save(destino/'estacion.png')
