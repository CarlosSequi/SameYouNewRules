"""Segundo ambiente, en el andén. Las líneas de fuga confluyen en (830, 524)."""
from math import sin
from random import Random
from biblioteca.identidad.dibujo import group, path, rect, oval, line, cut

def tono(clave):
    return 'url(#and'+clave+')'

def velo(op, dibujo):
    return f'<g opacity="{op}">{dibujo}</g>'

def degradado(nombre,colores,eje='v'):
    tipo='radialGradient' if eje=='r' else 'linearGradient'
    angulo={'r':'','h':'','v':'x2="0" y2="1"','d':'x2="1" y2="1"'}[eje]
    s=f'<{tipo} id="and{nombre}" {angulo}>'
    for i,c in enumerate(colores):
        pos=i/(len(colores)-1)
        if isinstance(c,tuple):pos,c=c
        valor,_,op=c.partition('/')
        s+=f'<stop offset="{pos}" stop-color="#{valor}" stop-opacity="{op or 1}"/>'
    return s+f'</{tipo}>'

def color():
    return '<defs>'+''.join([
        degradado('aire',['2e3374',(.23,'7158aa'),(.40,'c481c3'),(.61,'ffaea3'),(.82,'ffcd88'),'fff4c9']),
        degradado('sol',['fff1a7','ffc677/.62','ffad79/.25','ff9c6e/0'],'r'),
        degradado('cirro',['5a58a2','9872b8','ffacc0']),
        degradado('bruma',['ffdeb1/.92','ffc687/.55','ffb375/0'],'r'),
        degradado('via',['5a4666','2c2d52','272442']),
        degradado('losa',['e5a5a1',(.33,'a97fa3'),(.61,'69618b'),'444776']),
        degradado('reflejo',['ffdd8e/.95','ff9a79/.48','ffa185/0'],'r'),
        degradado('oro',['fff8c2','f2b364','c36f4a','945162']),
        degradado('brillo',['fffef5','ffeeb6','ffd581']),
        degradado('luz',['ffffea/.98',(.18,'fff395/.62'),(.38,'ffa54c/.30'),(.68,'f6754f/.1'),'f56970/0'],'r'),
        degradado('vidrio',['48508d','534880','a96698','eaba9c']),
        degradado('forja',['25284d',(.43,'334771'),(.7,'445a7e'),'212647'],'h'),
        degradado('esmalte',['1d364d','28636e','184060']),
        degradado('piedra',['312e59','1f1b3d']),
        degradado('techo',['252448','3e3b65','805975']),
        degradado('coche',['307f8f','245471','253360','342954']),
        degradado('lateral',['986e91','477893','23808c','2e4469'],'h'),
        degradado('cabina',['96d2bc',(.12,'4eb5a9'),(.64,'267d8e'),'214065']),
        degradado('parabrisas',['263566','474c8f','b780aa'],'d'),
        degradado('cristal',['ffaf6d','ffe184','fffaac','ffda81']),
        degradado('banda',['ffbd78','ff7961','d94759']),
        degradado('foco',['fffdb7/.65','ffc37e/0'],'h'),
        degradado('sombra',['241c55/.88','393265/0'],'r'),
        degradado('noche',['473b78/0','332363/.14','16103a/.36'],'r')
    ])+'</defs>'

def horizonte():
    r=Random(81)
    s=rect(0,0,1920,670,0,tono('aire'))+oval(931,505,795,498,tono('sol'))
    # El borde bajo de cada nube aún recibe luz.
    d='M-10 73 Q2 65 43 62 Q49 48 69 47 C74 19 97 14 114 23 C144 -27 205 -20 223 18 C245 14 265 27 271 44 Q298 42 310 55 Q349 56 370 69 Q298 71 248 75 Q213 85 194 83 Q152 78 96 81 Z'
    for x,y,z,a in [(1252,86,1.05,.48),(1690,26,1.35,.72),(525,139,.95,.48),
                    (1057,194,.39,.39),(1330,227,.74,.56),(1581,156,1.21,.65),
                    (691,308,.61,.38),(375,251,1.2,.49),(1100,334,.84,.39)]:
        nube=path(d,'#ffc399')+group(path(d,tono('cirro')),0,-5,0,1,1.015)
        nube+=path('M278 85 l99 -5 22 5 -72 3Z M55 96L144 92 157 95Z','#ffc399')
        s+=velo(a,group(nube,x,y,0,z,z*.8))
    for j in range(75):
        x,y=r.uniform(320,1920),r.uniform(0,210)
        l=r.uniform(.65,2.1)
        s+=velo((1-y/240)*r.uniform(.31,.95),oval(x,y,l,l,'#fffad3'))
        if j%12==2:s+=group(path('M0 -9 Q1 -1 7 0 Q1 1 0 9 Q-1 1 -7 0 Q-1 -1 0 -9','#fff1d2'),x,y)
    s+=oval(937,446,123,123,tono('sol'))+oval(937,446,42,42,'#fff6c1')
    s+=velo(.61,path('M680 435 L914 442 L754 448 Z M900 455 L1129 445 L1171 457 L995 459 Z M738 479 Q923 462 1099 474 Z','#ffd395'))
    for i in range(4):
        s+=group(line('M-16 -5 Q-4 -5 0 2 Q7 -7 15 -7',2.4,'#644876'),1020+29*i,260+9*sin(i*1.8),i*3-8,.57+i*.1)
    for j,tinta in enumerate(('#bd7595','#825c8a','#585080')):
        x=90
        while x<1920:
            w=r.randrange(30,99)
            y=r.randrange(359+j*51,493+j*26)+72*max(0,1-abs(x-900)/320)
            s+=rect(x,y,w,635-y,2,tinta)
            if r.random()<.54:s+=rect(x+7,y-14,w*.54,22,1,tinta)
            if r.random()<.32:s+=line(f'M{x+13} {y}v-37',2,tinta)
            for i in range(3):
                for k in range(0,w-16,13):
                    if r.random()<.33:s+=velo(.64,rect(x+7+k,y+6+i*17,6,9,1,'#ffd991'))
            x+=w-2
        if j==0:
            s+=path('M1277 440 V290 H1288 V257 H1298 L1310 174 L1320 257 H1333 V290 H1343 V442 Z','#895e91')
            s+=line('M1310 192 V155',3,'#765582')+oval(1310,151,3,3,'#ffecaa')
            for x in range(1290,1340,9):
                s+=line(f'M{x} 302 v50',3,'#ffc191')
        s+=oval(913,506,652-45*j,189-22*j,tono('bruma'))
    s+=rect(0,536,1920,78,0,tono('via'))
    return s

def vias():
    # Balasto, traviesas y carriles vistos bajo el morro.
    s=path('M830 524 H1920 V1080 Z',tono('via'))
    for dist in [1200,1078,974,887,811,745,687,636,591,551,514,480,450,423]:
        y=dist*.324+524
        s+=path(f'M{830+dist+160} {y-14} l-275 28 l16 8 l275 -28Z','#493854')
    for ex in [778,884]:
        s+=line(f'M830 525 L1960 {ex}',13,'#21223c')
        s+=line(f'M830 522 L1960 {ex-5}',6,'#a2657d')
        s+=line(f'M830 519 L1960 {ex-9}',2,'#ffbd91')
    return s

def tren():
    # Cajas en perspectiva, media luz en las ventanillas y cabina redondeada.
    s=''
    for x in [1345,1401,1479,1580,1647,1798,1842]:
        y=526+.287*(x-830)
        s+=oval(x,y-30,30,39,'#231d3d',7,'#191933')+oval(x,y-30,14,18,'#533f63')
    s+=path('M895 521 L1590 289 L1857 569 V760 L1665 793 L888 541Z','#1d1b40')
    s+=path('M895 497 L1557 231 Q1592 215 1670 220 L1788 275 L1716 769 L895 537 Z',tono('lateral'),5,'#342745')
    s+=path('M893 506 L1590 282 L1576 324 L893 509Z','#253662')
    s+=path('M893 525 L1595 509 V775 L893 543Z',tono('coche'))
    s+=path('M897 529 L1598 570 L1598 621 L897 534Z',tono('banda'))
    s+=line('M898 529 L1586 568 M904 535 L1604 631',4,'#ffdb9a')
    s+=path('M896 499 L1556 230 Q1622 205 1710 236 Q1625 230 1557 258 L896 501Z','#6eb5b6')
    s+=line('M935 482 L1549 230 Q1608 206 1682 225',5,'#ffd395')
    s+=line('M899 538 L1620 734',5,'#5d6b8c')
    for a,b in [(95,107),(116,131),(139,157),(168,190),(201,225),(241,272),(293,334),(359,414),(444,518),(573,670)]:
        x=830+a
        h=a*.307
        marco=f'M{x} {524-.292*a} L{830+b} {524-.292*b} L{830+b} {524-.027*b} L{x} {524-.027*a}Z'
        s+=path(marco,tono('cristal'),min(13,a*.033),'#223250')
        s+=line(f'M{x} {524-.229*a} L{830+b} {524-.229*b}',max(1.5,a*.009),'#ae5265')
        s+=velo(.42,path(f'M{x+4} {528-.292*a} L{830+b} {528-.292*b} L{x+3} {524-.107*a}Z','#fffcd0'))
        s+=oval(830+.5*(a+b),524-.155*a,h*.57,h*.75,tono('luz'))
        if a in (139,293,573):
            s+=line(f'M{x-a*.052} {524-.326*a} V{524+.252*a}',a*.011,'#23345a')
            s+=line(f'M{x-a*.045} {524-.324*a} V{524+.249*a}',a*.004,'#7fc5b2')
    s+=path('M1544 245 C1595 218 1682 204 1762 253 Q1837 292 1864 401 L1890 554 Q1903 671 1878 713 Q1857 757 1683 767 Q1578 758 1559 723 L1532 334 Q1527 274 1544 245Z',tono('cabina'),6,'#272546')
    s+=path('M1549 247 Q1646 200 1748 247 Q1630 218 1561 273 Q1548 286 1541 329 Q1534 268 1549 247Z','#a7dac1')
    s+=path('M1567 333 Q1571 297 1613 290 Q1668 278 1736 294 Q1811 311 1827 378 L1841 460 Q1846 479 1823 483 L1622 498 Q1571 501 1570 460Z','#247483',9,'#95ccb4')
    s+=path('M1567 333 Q1571 297 1613 290 Q1668 278 1736 294 Q1811 311 1827 378 L1841 460 Q1846 479 1823 483 L1622 498 Q1571 501 1570 460Z',tono('parabrisas'),10,'#233356')
    s+=velo(.52,path('M1572 345 L1622 294 Q1652 284 1698 290 L1576 425Z M1582 470 L1745 302 L1761 307 L1595 487Z','#9286ba'))
    s+=path('M1698 287 L1716 287 L1732 492 L1710 495 Z','#233356')
    s+=path('M1542 566 Q1630 576 1716 620 Q1800 566 1894 555 L1896 608 Q1811 620 1716 677 Q1650 634 1548 621Z',tono('banda'),3,'#ffcd85')
    s+=line('M1547 632 Q1650 646 1715 689 Q1810 633 1894 618',5,'#ffdc93')
    s+=path('M1555 701 Q1681 749 1885 693 L1872 732 Q1857 779 1691 789 Q1563 785 1555 740Z','#282142')
    s+=line('M1566 719 Q1692 766 1873 714',6,'#7d6a86')
    s+=rect(1689,741,94,43,9,'#231e39',5,'#191d37')+rect(1694,747,84,12,4,'#48405c')
    s+=line('M1616 597 L1714 618 L1819 588 M1630 617 L1716 635 L1805 611',6,'#fff4b1')
    s+=oval(1715,603,49,49,'#223954',5,'#2b2949')+oval(1715,603,39,39,tono('oro'))+oval(1715,603,32,32,'#ffffd3')
    s+=oval(1720,603,200,192,tono('luz'))+oval(1715,603,28,28,'#fffdec')
    s+=velo(.3,path('M1719 580 L1920 468 V817 L1716 632Z',tono('foco')))
    for x in (1610,1833):
        s+=oval(x,677,16,15,'#364065',3,'#272543')+oval(x,677,11,10,'#fffdb1')
        s+=oval(x,677,48,48,tono('luz'))
    s+=oval(958,526,504,271,tono('bruma'))
    return s

def suelo():
    s=rect(0,524,1920,556,0,tono('losa'))
    s+=oval(256,978,456,238,tono('reflejo'))
    s+=oval(914,576,356,594,tono('reflejo'))
    s+=oval(1500,885,194,88,tono('reflejo'))
    for i in range(-10,6):
        x=830+255*i
        s+=velo(.51,line(f'M830 525 L{x} 1080',3,'#493f73'))
        s+=velo(.21,line(f'M830 525 L{x+5} 1080',3,'#ffd397'))
    for y in [555,569,587,613,649,703,786,928]:
        s+=velo(.47,line(f'M0 {y}h1920',3,'#53406f'))
        s+=velo(.25,line(f'M0 {y+4}h1920',2,'#ffd492'))
    s+=path('M830 524 L1920 992 V1025Z','#d58e61')
    s+=path('M830 524 L1920 992 V1003Z','#ffc969')
    s+=path('M830 524 L1920 1041 V1053Z','#e7c2a8')
    # Reflejos quebrados de cada hilera de focos sobre las baldosas.
    r=Random(72)
    for x,y,f in [(293,968,1),(551,761,.5),(648,677,.34),(1288,818,.5),(1490,893,.78)]:
        s+=velo(.8,oval(x,y,126*f,221*f,tono('reflejo')))
        for _ in range(48):
            s+=velo(r.uniform(.06,.27),oval(r.gauss(x,44*f),r.gauss(y,63*f),r.uniform(5,47)*f,r.uniform(.5,2.6)*f,'#ffdea4'))
    for _ in range(140):
        x=r.gauss(925,95)
        y=r.uniform(552,1068)
        s+=velo(r.uniform(.09,.4),oval(x,y,r.uniform(3,57),r.uniform(.6,2.4),'#ffedab'))
    return cut('andPiso',path('M0 521 H830 L1960 1010 V1090 H0Z'),s)

def farol():
    s=line('M0 0 V48',7,'#22203d')
    s+=oval(0,111,193,240,tono('luz'))
    s+=path('M-42 75 L-31 147 L0 168 L31 147 L42 75Z',tono('brillo'),5,'#502f47')
    s+=path('M-54 75 L-23 45 L-6 39 V31 H6 V39 L23 45 L54 75Z',tono('forja'),4,'#291f3f')
    s+=line('M-49 74 H49 M-28 149 H28 M0 162 V175',7,'#33213d')
    s+=line('M-20 76 L-13 147 M20 76 L13 147',4,'#b66946')
    s+=oval(0,115,98,110,tono('luz'))
    return s

def pilar():
    s=oval(0,0,115,26,tono('sombra'))
    s+=rect(-23,-756,46,730,6,tono('forja'),5,'#1b1b3d')
    s+=line('M16 -755 V-140',4,'#a16a79')
    s+=line('M-9 -710 V-150 M-1 -710 V-150',4,'#262444')
    s+=path('M-20 -652 L-173 -754 L-168 -713 Q-55 -652 -20 -564Z','#2e3057',4,'#292246')
    s+=line('M20 -557 C81 -709 164 -666 317 -539',12,'#201e41')
    s+=line('M21 -551 C82 -703 166 -661 317 -534',3,'#df8a63')
    s+=path('M19 -712 L24 -605 Q93 -687 176 -643Z','#2b294d',5,'#262241')
    s+=oval(65,-672,18,18,'#685477',5,'#262241')
    s+=line('M41 -667 L65 -686 L85 -662 L65 -650Z',4,'#bc785c')
    s+=rect(-34,-646,68,31,5,tono('piedra'))
    s+=rect(-35,-647,70,6,2,tono('oro'))+rect(-33,-619,66,8,2,tono('oro'))
    s+=rect(-36,-188,72,172,8,tono('forja'),4,'#1f1b3b')
    s+=rect(-49,-54,98,48,8,tono('piedra'),5,'#201c3d')
    s+=rect(-40,-185,80,10,3,tono('oro'))+rect(-40,-163,80,6,2,tono('oro'))
    s+=rect(-50,-37,100,7,3,tono('oro'))
    s+=line('M-8 -139 V-76 M8 -139 V-76',4,'#222345')
    s+=line('M30 -590 Q90 -583 155 -573 Q183 -572 183 -535 M25 -463 Q82 -584 172 -562',10,'#262243')
    s+=group(farol(),183,-545,0,.91)
    return s

def marquesina():
    s=path('M0 0 L830 524 L0 829 Z',tono('vidrio'))
    for x in (4,145,258,349,423,484,540,584,623,655,685,711,735):
        t=(830-x)/830
        s+=line(f'M{x} {524-t*484} V{524+t*298}',16*t,'#332d55')
        s+=line(f'M{x+7*t} {524-t*484} V{524+t*298}',3*t,'#f2977b')
    for y in (207,473,646,681,780):
        s+=path(f'M0 {y} L830 524 L0 {y+18} Z','#342d57')
    s+=path('M0 654 L830 524 L0 834 Z',tono('piedra'))
    s+=path('M0 667 L830 524 L0 677 Z','#a67586')
    s+=path('M0 0 H380 L836 530 L0 258Z',tono('techo'))
    for x in (64,153,220,292,336):
        s+=path(f'M{x} 0 L830 524 L{x+16} 0Z','#24204d')
    for x in (336,457,544,607,653,692):
        s+=line(f'M{x} {524-(830-x)*1.12} L{x-200} {524-(830-x)*.56}',6,'#352749')
    s+=path('M0 0 H157 L836 532 L0 91Z','#222044')
    s+=path('M0 54 L830 524 L0 66Z','#a47273')
    for escala in (.085,.12,.17,.23,.34,.52,1):
        p=group(pilar(),830-720*escala,524+363*escala,0,escala)
        s+=velo(.54+.46*min(1,escala*2),p)
    s+=path('M29 -23 H228 L838 528Z','#27274f')
    s+=path('M46 -8 H166 L830 524Z','#4a466b')
    s+=path('M205 -8 H225 L829 524Z','#f0a276')
    s+=line('M417 169 V236 M330 97 V236',7,'#1f1f3a')
    techo=s
    s=''
    s+=rect(257,218,183,161,19,'#22203c',6,'#1f1f37')
    s+=rect(254,213,181,160,17,tono('esmalte'),6,'#ffb66c')
    s+=rect(264,223,161,140,11,'none',2,'#ffd58b')
    for x in [277,412]:
        for y in [235,351]:
            s+=oval(x,y,3,3,'#ffcf88')
    s+=line('M318 257 Q344 238 366 253 C392 272 369 290 342 290 C389 288 385 334 350 338 Q329 342 313 325',19,'#fff0ab')
    s+=line('M280 294 H293 M397 294 H410',5,'#ffcd79')
    return techo+group(s,25,-20)

def anden():
    s=color()+horizonte()+vias()+tren()+suelo()+marquesina()
    s+=oval(899,518,391,168,tono('bruma'))
    s+=oval(937,446,42,42,'#fff8c6')
    s+=path('M860 456 L949 448 L1060 456 L954 461Z','#ffd995')
    s+=velo(.21,rect(0,0,1920,1080,0,tono('noche')))
    return cut('andMarco',rect(0,0,1920,1080,0,'#000'),s)
