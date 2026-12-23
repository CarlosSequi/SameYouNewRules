"""Segundo término del reparto, un viajero que ofrece su billete. Pies en y=725."""
from biblioteca.identidad.dibujo import (
    EYE, INK, group, cut, path, oval, line, rect, ojo_base, mano_reposo,
)

DEFS = """<defs>
<linearGradient id="viajAbrigo" x1="0%" x2="82%" y1="8%" y2="95%">
 <stop stop-color="#ffe277"/><stop offset=".44" stop-color="#ffb534"/><stop offset=".86" stop-color="#ef8326"/><stop offset="1" stop-color="#cf5c28"/></linearGradient>
<linearGradient id="viajCoral" x1="24%" x2="56%" y1="6%" y2="88%">
 <stop stop-color="#ff965f"/><stop offset=".46" stop-color="#ff5846"/><stop offset="1" stop-color="#ce2446"/></linearGradient>
<linearGradient id="viajBota" x1="24%" x2="68%" y1="0%" y2="80%">
 <stop stop-color="#b4654d"/><stop offset=".6" stop-color="#8f4245"/><stop offset="1" stop-color="#562948"/></linearGradient>
</defs>"""
TELA='url(#viajAbrigo)'
CORAL='url(#viajCoral)'
BOTA='url(#viajBota)'
SOMBRA='#b7502e'
CREMA='#ffeda4'
TURQUESA='#14858a'
PELO='#392450'

def boina():
    s=path('M-19 -128 Q-23 -144 -36 -152 Q-43 -167 -23 -166 Q-4 -162 -4 -132Z',CORAL,5)
    s+=path('M-143 -57 C-172 -111 -99 -148 -1 -147 C109 -155 177 -115 170 -79 Q168 -55 126 -33Z',CORAL,6)
    s+=path('M-141 -67 C-143 -125 -39 -148 33 -143 Q-92 -136 -141 -67','#ffa86c')
    s+=line('M-122 -97 Q-100 -122 -54 -130',6,'#ffe596')
    s+=path('M57 -143 Q137 -118 125 -90 Q118 -74 72 -73 L123 -41 Q162 -53 167 -75 C169 -103 134 -130 57 -143','#ad2146')
    s+=path('M-139 -78 Q-24 -103 141 -58 L133 -27 C54 -48 -28 -78 -138 -48Z','#c82546',5.5)
    for i in range(-10,11):
        x=i*12
        y=-81+.071*x+.00081*x*x
        s+=line(f'M{x} {y} l-1.6 16',3.3,'#ec474b')
    s+=line('M-134 -72 Q-61 -87 5 -74',3.5,'#ffb476')
    return group(s,0,-29,-6)

def cabeza():
    s=oval(0,0,144,141,'url(#perla)',5.7)
    s+=cut('viajSombraGorro',oval(0,0,140,138,'white'),
           path('M-149 -41 Q-35 -101 149 -46 V-153 H-150Z','#685990',extra='opacity=".14"'))
    s+=path('M113 -66 Q132 -67 137 -55 Q156 -15 135 19 Q129 13 114 -1 L106 -18 Q92 -30 92 -58Z',PELO,5)
    s+=path('M105 -47 Q128 -34 137 -16 L132 -33 Q137 -27 139 -20 L137 -43Z','#6d4969')
    s+=boina()
    cara=s
    s=''
    for x,y,r in [(-94,17,40),(8,17,46)]:
        s+=oval(x+3,y+38,45,17,'url(#rubor)')
        s+=f'<g opacity=".095">{oval(x,y,r-2,41,"#77c1d0")}</g>'
        s+=group(ojo_base(25.5,1),x-7,y-.5,0,.59)
        s+=oval(x,y,r,43,'none',5,INK)
        s+=path(f'M{x-29} {y-13} q10 -22 31 -21 q-19 9 -31 21','#fff')
    s+=line('M-54 9 Q-48 2 -38 8 M53 9 L124 -18',6)
    s+=line('M57 7 L115 -15',2.2,'#b07556')
    s+=line('M-124 -34 Q-106 -51 -87 -43 M-19 -41 Q0 -58 24 -41',11.5,EYE)
    cara+=group(s,0,-6)
    s=''
    # La sonrisa asoma entre las dos puntas del bigote.
    s+=path('M-75 75 Q-54 130 -19 75Z',EYE,3)
    s+=path('M-61 95 Q-52 88 -39 95 Q-50 106 -61 95','#ff8293')
    bigote=path('M1 -4 Q16 -20 36 -7 C58 8 68 3 76 -11 C87 6 55 31 25 19 Q4 14 1 7Z',PELO,4.2)
    bigote+=path('M9 -2 Q18 -14 33 -6 Q22 -8 9 -2','#704c72')
    bigote+=path('M23 13 Q51 18 70 2 Q68 16 42 18 Q32 18 23 13','#2e1a4a')
    s+=group(bigote,-50,70,0,-.8,1)+group(bigote,-52,70)
    return group(cara+group(s,1,7),305,224,-5)

def piernas():
    s=''
    for x,dx in [(234,-11),(364,12)]:
        p=path(f'M-39 0 H39 L{dx+36} 121 L{dx-36} 121Z','#34315b',5.5)
        p+=path(f'M12 0 H36 L{dx+34} 121 L{dx+15} 121Z','#252044')
        p+=group(rect(-38,-17,76,30,7,'#252044',4.6),dx,111)
        b=path('M-34 -40 Q6 -51 34 -43 L38 -6 H-71 Q-77 -33 -48 -34 Q-37 -34 -34 -40Z',BOTA,5.3)
        b+=path('M-68 -15 Q-57 -37 -39 -28 Q-22 -22 -21 -13Z','#cd7952')
        b+=line('M-60 -23 L-55 -25 M-33 -36 Q-15 -34 -12 -27 M-26 -41 L-13 -39',4,CREMA)
        b+=rect(-74,-13,114,14,6,'#292048',4.8)
        s+=group(p+group(b,dx,158,0,1 if x<300 else .95,1),x,564)
    return s

def abrigo():
    d='M-121 -85 C-152 -49 -170 32 -150 111 Q-69 136 42 127 Q143 123 161 107 C177 42 141 -55 110 -94 Q-3 -141 -121 -85Z'
    s=path(d,TELA,5.6)
    sombra=path('M-159 62 C-113 131 122 95 109 -24 L156 -15 L180 149 H-168Z','#d4642b')
    s+=cut('viajCola',path(d),sombra)+line(d,5.5)
    s+=line('M-142 2 Q-151 30 -146 71',5,CREMA)
    s+=path('M-90 -106 H32 L-32 -11Z','#1a506c',4)
    s+=line('M-33 -16 Q-48 17 -38 127',4.5,'#753145')
    s+=path('M-109 -60 L-125 -95 L-87 -106 L-33 -11 L-117 -39 L-91 -55Z',TELA,4.6)
    s+=path('M52 -113 L83 -64 L49 -58 L70 -42 L-34 -10 L24 -104Z',TELA,4.6)
    s+=line('M50 -106 L71 -70 M51 -48 L56 -44 L-1 -26',3.4,CREMA)
    s+=group(rect(-30,-9,65,21,6,'#c6612e',4),89,46,-18)
    for x in (-69,-8):
        for y in (16,63):
            s+=oval(x,y,9,9,PELO,2.4)
            s+=oval(x-2,y-2,3,2,'#a27080')
    s+=path('M-104 -129 Q-7 -156 69 -120 Q58 -71 -47 -68 Q-92 -71 -104 -97Z',TURQUESA,5)
    s+=path('M-82 -94 Q-27 -80 53 -103 Q41 -79 -51 -70 Q-77 -75 -82 -94Z','#07516a')
    s+=line('M-81 -91 Q-68 -81 -52 -80',4,'#5ad2bf')
    return group(s,302,454)

def billete():
    d='M-44 -30 H29 Q29 -23 36 -23 V23 Q29 23 29 30 H-44 Q-44 23 -51 23 V-23 Q-44 -23 -44 -30Z'
    s=path(d,'#fff5ba',4.5)
    s+=line('M12 -26 V26',3.3,SOMBRA,'stroke-dasharray="4,5"')
    s+=rect(-41,-20,43,40,4,TURQUESA)
    s+=rect(-32,-13,25,22,6,CREMA)
    s+=rect(-29,-10,19,9,3,TURQUESA)
    s+=line('M-28 6 L-33 13 M-12 6 L-7 13',3,CREMA)
    s+=line('M22 -13 V13',3.6,'#da7146')
    return group(s,87,348,-23)

def mangas():
    brazo='M201 384 Q176 415 149 444 Q124 422 110 385'
    lejos=line(brazo,78)+line(brazo,67,SOMBRA)
    lejos+=line('M202 378 Q170 412 148 433 Q122 412 112 380',53,'#ffb534')
    lejos+=line('M122 423 Q109 407 108 391',5,CREMA)
    puno=rect(-36,-12,74,35,7,TELA,4.5)
    puno+=oval(19,5,5,5,PELO)
    lejos+=group(puno,116,398,-24)
    lejos+=path('M111 403 C85 413 67 402 68 381 Q69 362 99 356 Q113 340 123 346 Q137 357 130 374 Q133 393 111 403Z','url(#guante)',4.4)
    lejos+=billete()
    lejos+=path('M126 384 Q136 364 110 361 Q94 353 88 365 Q85 374 100 380 Q64 379 74 395 Q81 406 92 402 Q105 406 114 397','url(#guante)',4)
    lejos+=line('M91 401 Q86 391 100 389 M114 397 Q106 388 111 386',3.5)
    brazo='M413 390 Q448 424 463 507'
    cerca=line(brazo,79)+line(brazo,68,SOMBRA)
    cerca+=line('M410 387 Q439 422 452 505',55,TELA)
    cerca+=line('M391 383 Q410 348 431 390',4.5,CREMA)
    cerca+=group(mano_reposo(),463,518,-3,-.67,.67)
    cerca+=group(puno,460,497,-12)
    return lejos,cerca

def viajero():
    izq,der=mangas()
    return DEFS+piernas()+izq+abrigo()+der+cabeza()
