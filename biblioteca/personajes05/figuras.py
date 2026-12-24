"""One Little Star • actuación en coordenadas del rostro de radio 220."""
import re
from math import sin,cos,pi,radians,sqrt
from biblioteca.identidad.dibujo import (group as g,oval as o,line as l,path as p,rect as r,cut,INK,EYE,SUN,VIO,GOLD,NIGHT,
    cabeza,rasgos,sudadera,cordones,piernas,zapatilla,mano_reposo,mix,limit)
from biblioteca.expresion.pestanas import ojo
from biblioteca.voz.bocas import pose,dibujar
from biblioteca.movimiento.acciones import paso,curva,llave,V,normal,norm
from biblioteca.movimiento.plano.dibujo import tramo,traza
from biblioteca.contacto.guante import mano_carrera
from biblioteca.actuacion.gesto import mano
from functools import lru_cache

def alfa(d,v):return f'<g opacity="{limit(v):.3f}">{d}</g>'
def claves(f,*k):
    return [llave(f,[(q[0],q[i]) for q in k]) for i in range(1,len(k[0]))]
def ac(f,h,d):return .5+.5*cos(pi*min(1,abs(f-h)/d))
def tarde(f,a,b):return paso(f,a,a+5)*(1-paso(f,b-5,b))
def unico(s,k):
    for nombre in set(re.findall(' id="([^"]+)"',s)):
        s=s.replace('id="'+nombre+'"','id="'+nombre+k+'"').replace('url(#'+nombre+')','url(#'+nombre+k+')')
    return s
# Cada tabla utiliza poses de biblioteca y los acentos de la nueva toma.
FRASES=[
 (-.65,[(150,'K'),(153,'A'),(154,'N'),(156,'U'),(159,'I',.45),(161,'E'),(164,'R'),(166,'M'),(167,'M'),(169,'I'),(172,'M')]),
 (-.86,[(181,'A',.55),(182,'A'),(184,'I'),(185,'K'),(187,'A'),(189,'N'),(191,'S'),(193,'I'),(194,'TH'),(196,'E',.7),(197,'M'),(199,'M'),(201,'I'),(204,'R'),(208,'M')]),
 (-.35,[(533,'E',.4),(534,'E'),(536,'T'),(538,'R'),(539,'M'),(540,'A'),(542,'A'),(544,'T'),(546,'I'),(548,'I',.7),(552,'M')]),
 (-.16,[(557,'K'),(558,'L'),(560,'A'),(562,'M'),(563,'M'),(564,'U'),(565,'I'),(566,'TH'),(567,'M'),(569,'I',1.45),(573,'I'),(578,'M')]),
 (1,[(889,'A',.5),(891,'A'),(893,'I'),(895,'S'),(898,'I',1.3),(900,'I'),(902,'U',1.2),(905,'U'),(909,'M')])]
def voz(f):
    for animo,seq in FRASES:
        for a,b in zip(seq,seq[1:]):
            if a[0]<=f<=b[0]:
                u=paso(f,a[0],b[0])
                return dibujar('articula',*[mix(x,y,u) for x,y in zip(pose(a),pose(b))],animo)
    return ''

def forma(f):
    # Giro, mirada, cejas y lectura de la silueta se anticipan al movimiento.
    yaw,x,y,ang,son,lab,sube,desn,ceja,ab=claves(f,
       (1,.21,6,9,-4,.71,0,1,-7,-5,.9),(24,.14,9,22,4,1,0,7,9,1,1),
       (35,.1,3,17,-4,1,.48,5,3,0,.91),(42,.11,2,20,6,.86,0,1,2,-1,.76),
       (49,.32,13,26,3,.88,.69,13,5,-4,1.05),(61,.9,34,2,-7,1.15,.88,14,7,-4,1.03),
       (70,.92,35,-7,-8,.2,.29,5,-9,-5,.88),(84,.9,29,9,1,-.38,0,2,14,-4,.69),
       (103,.66,31,11,5,.31,0,5,11,-7,.88),(110,.83,41,-15,-5,-.35,.2,16,-7,2,1.12),
       (126,1,37,-12,-6,-.66,.35,12,-9,-10,1),(137,1,39,23,7,-.5,.15,9,10,-10,.92),
       (163,1,36,19,4,-.54,.12,16,6,-13,1.04),(177,.91,38,-8,-4,-.89,0,7,8,2,.86),
       (206,.83,37,-9,-2,-1,0,2,6,17,.91),(221,0,0,-8,-4,-.73,.45,1,0,20,.89),
       (263,0,0,-6,4,-.76,.92,2,-3,19,.98),(280,.17,4,-2,-4,-.63,.65,2,-5,18,.89),
       (293,.51,21,0,9,-.68,0,2,5,16,.91),(301,.91,36,-13,-5,-.74,.61,20,2,-10,1.15),
       (365,.85,38,0,-5,-.6,.45,12,4,-11,1.1),(379,.45,21,7,-6,-.5,0,2,2,15,.89),
       (391,.59,23,9,4,-.26,.23,10,7,7,.98),(408,.91,38,-9,-6,-.43,0,5,2,8,.95),
       (426,.99,39,-10,-6,.12,.34,12,7,-4,1),(446,.99,38,-13,-4,-.86,0,7,8,-12,.82),
       (502,.82,32,-1,-5,-.8,0,6,8,-10,.82),(510,.77,27,21,8,-.81,0,2,9,-12,.63),
       (519,.52,-31,9,10,-.25,0,13,17,-8,.99),(527,-.76,-38,-5,-8,.46,.38,16,1,4,1),
       (537,-.89,-32,-5,-3,.29,0,12,5,7,.98),(548,-.21,21,-4,3,.36,0,7,3,9,.94),
       (559,.78,35,-3,-5,.42,0,14,-3,4,1.04),(570,.62,20,3,3,.48,0,7,9,7,.88),
       (582,.14,4,14,-5,.69,.36,3,-4,10,.88),(614,.29,24,3,2,.62,0,6,7,4,.9),
       (630,-.66,-30,1,-6,.64,.39,11,7,-6,1),(665,.67,33,-7,6,1,.49,9,5,-7,.97),
       (713,.18,12,-17,-3,1,.77,11,8,-7,1),(780,.82,39,-9,-4,.88,.39,10,-3,-7,.98),
       (927,.84,36,-8,-4,1,.83,16,5,-11,1.05),(976,.82,31,-12,-2,1.2,.89,11,3,-9,1),
       (995,.93,32,-8,3,1.13,.62,8,4,-10,.94),(1010,.76,36,-11,-4,.86,0,6,3,-12,.86),
       (1022,.56,22,4,6,1,0,1,4,-8,.72),(1033,.66,26,-6,-4,1.21,.51,8,6,-11,.92),
       (1056,.72,27,-11,-7,1.38,.49,9,7,-8,1))
    for k in (18,42,76,108,135,174,268,292,386,414,442,516,552,589,660,735,995,1018):
        ab*=1-ac(f,k,5 if k==1018 else 3.65)
    habla=voz(f) if 525<f<584 else ''
    rub,oj,cej,b=rasgos(yaw,dx=x,dy=y,abierto=ab,alza=sube,desnivel=desn,inclina=ceja,sonrisa=son,
               ancho=.57 if lab and son<.6 else 1.13,labios=lab,dientes=limit(son)*.85,rojo=.15+.64*paso(f,990,1020),dibujar_ojo=ojo)
    ca,go=cabeza(yaw)
    if habla:
        v=float(re.search('data-apertura="([0-9.]+)"',habla)[1])
        ca=ca.replace('cy="0" rx="220" ry="220"',f'cy="{4*v}" rx="220" ry="{220+4*v}"',1)
        b=g(habla,43*yaw+.45*x,110+.51*y+2*v,-3*desn/14,1.07,1.15)
    # Contraluz frío en la cara y el borde de la gorra.
    borde=p('M-196 -72 Q-243 87 -83 196 Q-211 122 -215 11 Q-214 -41 -196 -72Z','#b0c8ff')
    brillo=l('M-205 -136 Q-172 -229 -80 -255',5,'#fffada')
    return g(ca+alfa(borde,.49)+go+rub+oj+cej+b,0,0,ang),yaw

def pulso(f,golpes):
    h=min(golpes,key=lambda t:abs(f-t))
    t=f-h
    cerrar=paso(t,-6,-.1)*(1-paso(t,.5,7))
    return cerrar,t

def palma(d):
    # Perfil de la palma. El borde interior se encuentra con la otra mano
    # en x=0 durante dos exposiciones. Pulgar separado hacia el exterior.
    cont='M-26 6 Q-37 -7 -37 -30 L-37 -92 C-37 -111 -15 -111 -15 -96 L-15 -104 C-15 -120 9 -118 9 -100 L9 -87 C12 -103 31 -99 31 -82 L30 -48 Q42 -67 53 -58 C67 -46 41 -18 36 -7 L19 12Z'
    s=p(cont,'url(#guante)',5)
    s+=l('M-15 -96 L-15 -54 M9 -87 L8 -60 M30 -48 Q17 -35 19 -23',4)
    s+=l('M-26 -21 Q-24 -6 -11 -4',5,'#cec9ec')
    return s

def brazos(f,cierre,abajo=0,gesto=0,saludo=0,paleta=None,correr=None):
    total=''
    for i in (-1,1):
        a=V(i*117,239)
        if correr is not None:
            va=sin(correr)*i
            frena=paso(f,283,298)
            b=V(i*(176+8*va),334-17*va)*(1-frena)+V(i*165,348)*frena
            w=V(i*(114-21*va),346-75*va)*(1-frena)+V(i*173,451)*frena+V(i*44,-19)*ac(f,293,7)
            # El guante prolonga la dirección del antebrazo al cruzar el torso.
            d=g(mano_carrera(.23+.77*frena),*w,traza(b,w)-90-10*i*frena,(.91+.09*frena)*i,.91+.09*frena)
        else:
            b=V(i*(162-23*cierre+28*gesto),365-23*cierre-17*abajo-44*gesto)
            w=V(i*(204-176.5*cierre+59*gesto),295+46*cierre-68*gesto)
            w=w*(1-abajo)+V(i*173,451)*abajo
            if i==-1 and saludo:
                b=b*(1-saludo)+V(-211,291)*saludo
                w=w*(1-saludo)+V(-276,202)*saludo
            if saludo>.55 and i==-1:
                d=g(mano(.99,.1),*w,91+sin((f-931)*.27)*22,.59)
            elif abajo>.64:
                d=g(mano_reposo(),*w,-i*14,-i,1)
            else:
                d=g(palma(i),*w,i*(15*(1-cierre)+21*gesto+151*paso(abajo,0,.64)),i*(1-.257*cierre),1)
        # Remate de la manga hasta dentro del puño, sin extender el antebrazo.
        v=normal(w-b)
        seg=tramo(a,b,w-v*min(31,norm(w-b)*.52),39.6,True,True)
        color=SUN if i<0 else VIO
        if paleta:
            claro,oscuro,alto,puno=paleta
            seg=seg.replace('#7338ee',claro).replace(NIGHT,oscuro).replace('#9562fc',alto)
            color=puno
        borde=r(-41,-39,82,42,9,color,6)+l('M-28 -27 H-3',4.5,'#fff5b4')
        total+=seg+d+g(borde,*w,traza(b,w)-90)
    return total

def heroe(f):
    cab,yaw=forma(f)
    cerr,t=pulso(f,[42,386,414,442,*range(590,816,16),1018])
    baja,abre,saluda=claves(f,(1,.82,0,0),(22,.1,0,0),(30,0,.51,0),(37,0,0,0),(64,0,0,0),
        (84,.62,0,0),(103,.94,0,0),(114,.47,.12,0),(135,.89,0,0),(159,.87,0,0),
        (214,.99,0,0),(299,.83,0,0),(309,.87,0,0),(374,0,.31,0),(381,0,0,0),
        (426,.05,0,0),(447,0,0,0),(465,.95,0,0),(511,.94,0,0),(523,.63,0,0),(534,0,.83,0),
        (542,0,1,0),(553,0,.24,0),(560,0,.7,0),(577,0,.06,0),(820,0,0,0),
        (910,.8,0,0),(925,.6,0,.1),(937,.56,0,1),(976,.63,0,1),(994,.84,0,.27),(1000,.63,0,0),(1010,0,.17,0),(1014,0,0,0),(1027,0,0,0),(1043,.87,0,0),(1056,.97,0,0))
    oy=5*sin(f*.14)-9*abre+10*cerr+6*ac(f,1018,8)
    base=piernas(0)
    torso=sudadera(yaw)+cordones(yaw,0,4*sin(f*.25)+9*cerr)
    brazosD=brazos(f,cerr,baja,abre,saluda)
    return base+g(torso+brazosD+cab,0,oy),oy

# Los cuatro testigos del muelle se distinguen por silueta y postura.
TELAS=[
 ('#d88139','#994030','#ffbe55','#295989'),('#58bc85','#167978','#bef47b','#fff5a2'),
 ('#2f87ad','#214570','#86ddeb','#f59750'),('#be5689','#6b345e','#ffabbb','#5d3175')]
def gorro(j):
    if j in (0,3):
        color,osc,ref=('#207286','#124462','#54b1ae') if j==0 else ('#ce598d','#923577','#ff9cc0')
        c=o(-46 if not j else 24,-244,54 if j==3 else 37,51 if j==3 else 32,ref,7)
        c+=p('M-216 -73 Q-220 -237 -37 -254 Q183 -271 214 -96Z',osc,8)
        c+=p('M-201 -87 Q-209 -232 -32 -250 Q112 -245 148 -126Z',color)
        for k in (-2,-1,0,1,2):c+=l(f'M{k*84} -127 Q{k*72} -189 {k*45-8} -219',6,ref)
        c+=p('M-228 -122 Q-249 -119 -238 -62 L-230 -29 Q-228 -14 -208 -25 Q-18 -94 222 -69 Q247 -65 236 -112 L228 -141 Q217 -157 189 -157 Q-47 -178 -228 -122Z',color,8)
        c+=l('M-220 -104 Q-26 -158 197 -140',8,ref)
        c+=r(87,-136,63,54,10,'#ffeabd',4)+l('M102 -110 H134 M117 -125 V-93',6,osc)
        if j==3:c+=p('M-216 -15 Q-168 -24 -109 -49 Q-163 -11 -215 11Z M110 -58 Q139 3 216 29 L215 -64Z','#49204a')
        return c
    if j==1:
        c=g(o(0,0,45,44,'#92d554',7)+o(1,1,27,29,'#f8ffbc',5)+o(7,3,12,17,EYE),-124,-198)
        c+=g(o(0,0,45,44,'#92d554',7)+o(1,1,27,29,'#f8ffbc',5)+o(7,3,12,17,EYE),124,-198)
        c+=p('M-240 -26 Q-260 -207 -6 -202 Q241 -215 238 -32 Q0 -135 -240 -26Z','#9cd74b',8)
        c+=p('M-241 -52 Q-80 -125 200 -94 Q267 -88 273 -65 Q269 -42 213 -52 Q10 -87 -236 -8 Q-313 9 -266 -35Z','#c6f979',8)
        c+=l('M-190 -82 Q-152 -146 -57 -166',10,'#edffaf')
        return c
    c=p('M-222 -77 C-241 -89 -303 -219 -153 -216 Q-44 -276 75 -217 Q222 -220 216 -82Z','#faf6fa',8)
    c+=p('M-224 -120 Q-105 -136 218 -106 L221 -71 Q-4 -87 -220 -63Z','#34417a',7)
    c+=p('M-221 -62 Q-25 -85 221 -72 Q221 -33 65 -36 Q-238 -21 -221 -62Z','#473560',7)
    c+=o(-59,-126,39,39,'#ffb43d',5)+o(-59,-126,24,24,'#fff789',3)+l('M-59 -144 V-108 M-76 -118 Q-60 -99 -42 -118',6)
    return c

def local(j,f,signo):
    entra=[638,622,654,670][j]
    arranca=paso(f,entra-18,entra-6)
    t0=f-entra
    ultimo=974
    cero=entra
    cl,t=pulso(f,list(range(cero,ultimo+1,16)))
    atencion=paso(f,508+j*6,527+j*6)
    sonrisa=paso(f,entra-13,entra+5)
    nervio=ac(f,577+j*3,13)
    parp=1-max(ac(f,x+j*4,4) for x in (267,411,516,587,661,726,798,953))
    giro=signo*(.53*atencion+.20)*(1-paso(f,entra+2,entra+35)*.86)
    ref=TELAS[j]
    dx=signo*(24-22*sonrisa)
    al=-9+7*atencion-7*sonrisa+7*nervio
    lista=rasgos(giro,dx=dx,dy=2-15*sonrisa,abierto=parp*(.87+.16*sonrisa+.15*nervio),alza=al,desnivel=6*signo,
        inclina=-12+13*sonrisa,sonrisa=-.81+1.97*sonrisa,labios=.77*sonrisa+.6*nervio,ancho=.53+.59*sonrisa,
        dientes=sonrisa,rojo=.69,dibujar_ojo=ojo)
    tela,osc,reflejo,pu=ref
    cabezaL=o(0,0,221,222,'url(#perla)',8)
    if j==1:
        cabezaL=o(0,-5,255,262,'#469f70',9)+cabezaL
        cabezaL+=p('M-218 -40 Q-207 30 -207 84 Q-142 45 -157 -58Z M214 -67 Q220 16 210 88 Q155 46 159 -79Z','#72304b')
    if j==0:
        cabezaL+=p('M-214 44 Q-169 61 -134 99 Q-80 80 4 89 Q112 67 179 78 L205 44 Q241 148 169 178 Q168 241 74 226 Q-8 276 -67 224 Q-167 241 -177 171 Q-246 147 -214 44Z','#c3c6e2',6)
        cabezaL+=l('M-156 138 Q-113 190 -52 183 M88 192 Q135 190 156 143',8,'#e9edf8')
    cabezaL+=g(gorro(j),0,-22)+g(''.join(lista),0,15 if j==2 else 6,0,.91,.92)
    if j==0:
        cabezaL+=g(p('M0 64 Q-19 41 -52 60 Q-77 77 -96 71 Q-73 117 -3 84 Q69 126 100 72 Q64 77 41 56 Q14 39 0 64Z','#f4f3ff',4),giro*52,0)
    if j==3:
        for i in [-1,1]:
            cabezaL+=o(i*77+giro*50,26,60,55,'none',7,'#723459')
        cabezaL+=g(l('M-16 24 Q1 9 16 24',7,'#723459'),giro*50,0)
    cuerpo=r(-142,127,284,341,59,osc,8)+r(-135,152,242,293,46,tela)
    cuerpo+=l('M0 212 V455',6,osc)+r(-137,404,273,48,13,osc,6)
    for k in [267,325,382]:cuerpo+=o(18,k,9,9,'#ffd56e',3)
    if j==2:cuerpo+=p('M-115 187 L-4 306 L116 187 L95 155 H-114Z','#f0f4ff',6)+p('M-61 217 L0 302 L69 218 Q28 270 3 266Z','#e85a43',6)
    if j==3:cuerpo+=g(r(-126,205,248,53,19,'#ff9b60',7),0,0,5)
    if j==1:cuerpo+=l('M-94 384 H91',16,'#e2ff86')
    bajo=1-arranca+paso(f,981,994)
    cabezaL=g(cabezaL,0,6*sin(.19*f+j)+6*cl,signo*(4+5*nervio+sin(.16*f+j)*2))
    t=pi*(t0/8)
    ropa=piernas(0).replace(SUN,pu).replace(GOLD,osc)
    s=ropa+g(cuerpo+brazos(f,cl,bajo,0,0,ref)+cabezaL,0,-12*arranca*cos(t)+12*cl)
    return unico(s,'local'+str(j)),cl

def carrera(f):
    """Proyección original de referencia para comprobar apoyos."""
    dibujo,x,y,escala,suelo,sombras=_paso_carrera(f,True)
    return sombras+g(dibujo,x,y,0,escala)

def corredor(f):
    """Fragmento SVG sin sombras a escala 1 y escala aparente de avance.

    El suelo entre los pies en reposo es (0,0). El dibujo conserva el
    balanceo lateral, la altura del salto y la flexión de la frenada.
    """
    dibujo,x,y,escala,suelo,_=_paso_carrera(f,False)
    return g(dibujo,(x-960)/escala,(y-suelo)/escala),escala

def _paso_carrera(f,sombras):
    # La proyección del punto de apoyo se fija en los contactos de cada pie.
    # El tamaño sigue la distancia desde la línea del horizonte.
    pisadas=[(220,.145),(228,.163),(236,.19),(244,.228),(252,.278),(260,.343),(268,.421),(276,.536),(284,.677),(292,.746),(300,.752),(310,.752)]
    escala=curva(f,pisadas)
    z=(f-236)*pi/8
    impulso=1-paso(f,282,296)
    x=960+escala*(17*cos(z)*impulso)
    suelo=465+755*escala
    salto=(-34+45*cos(z*2))*impulso
    y=suelo-escala*(818-salto-35*ac(f,293,4)+9*ac(f,299,4))
    todo=sombra(x,suelo,escala) if sombras else ''
    piernasR=''
    for i in (-1,1):
        a=V(i*62,440)
        kk=(f-236+(8 if i==1 else 0))%16
        paso0=f-kk
        factor=paso(kk,6,16)
        sp=mix(curva(paso0,pisadas),curva(paso0+16,pisadas),factor)
        alza=121*ac(kk,10,6)*impulso
        xp=960+i*sp*(74+24*(1-impulso))
        yp=465+755*sp-sp*(17+alza)
        w=V((xp-x)/escala,(yp-y)/escala)
        b=(a+w)*.5+V(i*(14+21*ac(kk,10,5)*impulso),-49*ac(kk,14,4)*impulso)
        pr=tramo(a,b,w-V(0,17),46,False)
        pr+=g(r(-47,-73,94,83,10,'#282147',6)+zapatilla(),*w,i*(-12*ac(kk,10,4)), -i*sp/escala,sp/escala)
        piernasR+=pr
        if sombras:todo+=sombra(xp,yp+17*sp,sp*.37,.74*limit(1-alza/110))
    cab,yaw=forma(f)
    ropa=sudadera(yaw)+cordones(yaw,3,17*sin(z))
    arms=brazos(f,0,correr=z+pi*.43)
    return piernasR+ropa+arms+cab,x,y,escala,suelo,todo

def sombra(x,y,s,v=.72):
    return alfa(o(x,y,193*s,32*s,'url(#suelo05)'),v)
