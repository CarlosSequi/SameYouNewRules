"""Identidad del protagonista. Coordenadas de modelo respecto al centro de la cabeza."""
from math import sin, cos, radians, atan2, degrees, hypot, sqrt
from pathlib import Path
import re
from io import BytesIO
import resvg_py
from PIL import Image

INK='#2c1857'
EYE='#311961'
VIO='#7137ed'
SUN='#ffcc19'
GOLD='#ff9916'
NIGHT='#4522a6'
DEF = '''<defs>
<radialGradient id="perla" cx="60%" cy="37%" r="66%">
 <stop stop-color="#fff"/><stop offset=".54" stop-color="#fffcff"/>
 <stop offset=".81" stop-color="#f6f1ff"/><stop offset="1" stop-color="#e0daf6"/>
</radialGradient>
<radialGradient id="rubor"><stop stop-color="#f6b6be" stop-opacity=".42"/><stop offset="1" stop-color="#f6b6be" stop-opacity="0"/></radialGradient>
<linearGradient id="guante" x1="20%" y1="15%" x2="61%" y2="100%"><stop stop-color="white"/><stop offset=".62" stop-color="#fbf8ff"/><stop offset="1" stop-color="#ddd7f5"/></linearGradient>
<linearGradient id="tela" x1="28%" y1="0%" x2="67%" y2="100%"><stop stop-color="#8146f6"/><stop offset=".48" stop-color="#7137ed"/><stop offset="1" stop-color="#672ddd"/></linearGradient>
<linearGradient id="visera" x1="0%" y1="0%" x2="35%" y2="100%"><stop stop-color="#ffda32"/><stop offset=".62" stop-color="#ffcc19"/><stop offset="1" stop-color="#ffbd11"/></linearGradient>
</defs>'''

def group(s,tx=0,ty=0,a=0,sx=1,sy=None):
    if sy is None: sy=sx
    return f'<g transform="translate({tx} {ty}) rotate({a}) scale({sx} {sy})">{s}</g>'
def path(d,f=INK,w=0,k=INK,extra=''):
    return f'<path d="{d}" fill="{f}" stroke="{k if w else "none"}" stroke-width="{w}" {extra}/>'
def line(d,w=6,k=INK,extra=''):
    return path(d,'none',w,k,extra)
def oval(x,y,rx,ry,f,w=0,k=INK):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{k if w else "none"}" stroke-width="{w}"/>'
def rect(x,y,w,h,r,f,sw=0,k=INK):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{k if sw else "none"}" stroke-width="{sw}"/>'
def cut(ident,shape,s):
    return f'<clipPath id="{ident}">{shape}</clipPath><g clip-path="url(#{ident})">{s}</g>'
def svg(s,box=(0,0,1920,1080)):
    x,y,w,h=box
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{x} {y} {w} {h}">{DEF}<g stroke-linecap="round" stroke-linejoin="round">{s}</g></svg>'
def render(s,box=(0,0,1920,1080),zoom=1):
    return resvg_py.svg_to_bytes(svg_string=svg(s,box),skip_system_fonts=True,zoom=zoom)
def raster(s,box=(0,0,1920,1080),zoom=1):
    return Image.open(BytesIO(render(s,box,zoom))).convert('RGBA')
def mix(a,b,u):
    return a+(b-a)*u
def limit(v):
    return max(0,min(1,v))
def interp(a,b,t):
    # Dos dibujos con los mismos nudos Bézier.
    rex=r'-?\d+(?:\.\d+)?'
    vals=iter(map(float,re.findall(rex,b)))
    return re.sub(rex,lambda m:f'{mix(float(m[0]),next(vals),t):.3f}',a)

def cabeza(g):
    # g = 0 frente, +/-1 tres cuartos. 2 corresponde al perfil inferido.
    u=min(1,abs(g))
    p=max(0,g-1)
    r=limit(g)
    l=limit(-g)
    capx=-29+7*r+7*p-7*l
    lx=-228+2*r+9*l+5*p
    ly=-55-5*r-19*l-6*p
    rx=207+3*r+15*l+4*p
    ry=-118+6*r+21*l+14*p
    dome=f'M{lx} {ly} C{lx-15} -231 -99 -280 {capx+24} -279 C102 -282 {rx-6} -225 {rx} {ry}'
    base=f'C{rx-76} {ry-34+10*r} {lx+99} {ly-88+10*l} {lx} {ly}Z'
    # La visera trasera aparece detrás del cráneo.
    brim=''
    if u>.08:
        offset=109*(1-u)+8-46*p
        b=path('M-191 -109 C-249 -101 -307 -91 -307 -66 C-307 -41 -271 -33 -186 -34Z',SUN,8)
        b+=path('M-304 -56 Q-266 -79 -180 -73 L-181 -33 Q-284 -30 -304 -56Z',NIGHT,6)
        brim=group(b,offset*(1 if g>0 else -1),16*l+10*p,0,1 if g>0 else -1,1)
    face=brim+oval(0,0,220,220,'url(#perla)',8)
    shade=f'M{lx-3} {ly+28} C{lx+105} {ly-61+12*l} {rx-82} {ry-11+8*r} {rx+7} {ry+18} L220 -243 H-230Z'
    face+=cut('sombraGorra',oval(0,0,216.2,216.2,'black'),path(shade,'#6643b1',extra='opacity=".12"'))
    cap=oval(capx,-274,25,18,VIO,7)
    cap+=path(dome+base,'url(#visera)')
    inside=path(f'M{lx-5} {ly-29} C-90 {ly-100+11*l} 237 -154 {93+28*r} -265 L220 -252 L237 -4 H-241Z',GOLD)
    inside+=line(f'M{lx+30} -172 C{lx+50} -205 -140 -241 -73 -253',11,'#fff093')
    if u:
        seamx=mix(-12,-27,r)-20*p if g>0 else 41
        inside+=line(f'M{capx+6} -280 Q{seamx-50 if g>0 else seamx+50} -225 {seamx-47 if g>0 else seamx+41} -83',4,'#db8411',f'opacity="{.9*u}"')
    cap+=cut('corona',path(dome+base),inside)+line(dome+base,8)
    strap=path('M-64 -1 C-56 -38 -31 -66 1 -66 C31 -66 57 -37 64 0Z','#fffdf8',6)
    strap+=rect(-77,-12,154,29,10,VIO,6.5)
    strap+=''.join(oval(x,2,5.25,5.25,'#fff2a1') for x in (-36,0,36))
    sx=1-.23*u-.31*p
    cap+=group(strap,-14+r*146-l*119+p*37,-138+2*r+29*l+16*p,-5+7*r-5*l+5*p,sx,1-.08*p)
    return face,cap

def ojo_base(w,abierto):
    """Óvalo abierto con dos reflejos o línea cerrada al parpadear."""
    if abierto < .105:
        return line('M-25 6 Q-2 -13 25 6',8,EYE)
    if abierto < 1:
        raise ValueError("Para el ojo entrecerrado, pasa el dibujo del párpado en dibujar_ojo.")
    return (oval(0,0,w,38*max(1,abierto),EYE)
            +oval(-w*.32,-16,6.9,6.9,'#fff')
            +oval(w*.33,18.3,3.8,3.8,'#fff'))


def rasgos(g,dx=0,dy=0,abierto=1,alza=0,desnivel=0,inclina=0,sonrisa=1,ancho=1,labios=0,dientes=0,rojo=0,dibujar_ojo=ojo_base):
    u=min(abs(g),1)
    p=max(0,g-1)
    centro=43*max(-1,min(1,g))+dx+87*p
    yy=30+dy
    ojos=cejas=tono=''
    for i in [-1,1]:
        if p and i==1: continue
        lejos=limit(i*g)
        x=centro+i*(77-4*u)+94*p
        y=yy
        w=(27.3-3.1*lejos-3*p)
        tono+=oval(x+11*i,y+46,53+7*rojo,18+5*rojo,'url(#rubor)')
        if rojo:
            tono+=f'<g opacity="{rojo}">'+oval(x+11*i,y+46,53,18,'url(#rubor)')+'</g>'
        ojo=dibujar_ojo(w,abierto)
        ojos+=group(ojo,x,y)
        z=-59+dy*.40-alza+i*desnivel
        curva=12+min(8,max(-4,alza*.22))
        cejas+=group(line(f'M-38 0 Q0 {-curva} 38 0',19.7,EYE),x,z,-i*inclina,1-.12*lejos-.12*p,1)
    smile=sonrisa
    if labios<.06:
        boca=line(f'M-30 0 Q-1 {18*smile} 30 {-2*smile}',9,EYE)
    else:
        d=labios
        upper=f'M-39 0 Q-5 {12*smile-14*d} 39 {-3*smile}'
        lower=f' Q36 {25*d+17*smile} 0 {27*d+8*smile} Q-32 {24*d+14*smile} -39 0Z'
        boca=path(upper+lower,EYE)
        interior=oval(3,27*d+7*smile,23,11*d,'#f68999')
        if dientes>.02:
            interior+=path(f'M-49 -9 H46 L43 {6*dientes} Q3 {19*dientes} -44 {5*dientes}Z','#fffef7')
        boca+=cut('labio',path(upper+lower),interior)+line(upper+lower,4.2,EYE)
    boca=group(boca,centro+dx*-.55+31*p,110+dy*.51-labios*10,-3*desnivel/14,ancho*(1-.07*u-.33*p),1)
    return cut("limiteRubor",oval(0,0,215,215,"black"),tono),ojos,cejas,boca

def retrato(g,**gesto):
    cara,gorra=cabeza(g)
    return cara+gorra+''.join(rasgos(g,**gesto))

def zapatilla():
    return (path('M-54 2 Q-56 -38 -28 -55 Q-13 -65 26 -57 Q54 -54 56 1Z',SUN,6)
            +path('M13 -55 Q29 -42 15 -2 L52 -2 Q51 -55 13 -55Z',GOLD)
            +path('M-54 1 C-47 -27 13 -35 19 1Z','#fff',5)
            +rect(-58,-1,119,17,7,'white',5.9)
            +line('M-16 -46 H10 M-16 -34 H10',7,'white'))
def piernas(g):
    perfil=limit(g-1)
    t=min(g,1)
    out=''
    for i in [1,-1]:
        a=73*i*(1-.82*perfil)+i*7*(1-t)
        b=(98-7*t)*i*(1-.78*perfil)
        if i==1 and perfil: b+=20
        if i==-1 and perfil: b-=4
        out+=path(f'M{a-50} 451 L{b-50} 727 L{b-49} 784 H{b+49} L{b+50} 727 L{a+50} 451Z','#302d57',8)
        out+=path(f'M{a-51} 478 L{a-38} 478 L{b-38} 716 H{b-50}Z M{a+50} 478 L{a+37} 478 L{b+38} 716 H{b+50}Z','#252044')
        out+=rect(b-50,704,100,75,8,'#252044',6)
        k=-i if g==0 else -1
        out+=group(zapatilla(),b+(17*t+13*perfil if i==1 else 12*t+17*perfil),802,0,k*(1+.2*t+.09*perfil),1)
    return out

def bolso():
    return (path('M-103 414 L-65 355 H65 L103 414 Q0 431 -103 414Z','#5525b8')
        +line('M-101 402 L-66 353 M101 402 L66 353',7,'#37167a'))

def sudadera(g,ang=0):
    t=min(1,max(-1,g))
    p=max(0,g-1)
    width=146-15*abs(t)-18*p
    top=width+26
    base=f'M{-width+5} 451 C{-width+1} 371 {-width+31} 284 {-width+9} 195 Q{-width+6} 120 0 121 Q{width-19} 120 {width-14} 193 C{width-5} 261 {width+3} 376 {width-1} 451Z'
    cuerpo=rect(-top,-20,2*top,286,70,NIGHT,8)
    cuerpo+=path(base,'url(#tela)',8)
    curva=path(f'M{width-37} 183 Q{width+7} 326 {width-85} 449 H{width+24} V177Z',NIGHT)
    cuerpo+=cut('capucha',path(base),curva+group(bolso(),18*t+83*p,0,0,1-.28*abs(t)-.33*p,1))
    cuerpo+=line(base,7)
    cuerpo+=rect(-width,439,2*width,36,13,NIGHT,7)
    return cuerpo
def cordones(g,ang=0,vuelo=0):
    t=max(-1,min(1,g))
    p=max(0,g-1)
    out=''
    for i in [-1,1]:
        if i==1 and p:continue
        x=42*i+38*t+p*96
        y=271+i*11
        d=f'M0 0 L0 {y-152}'
        c=line(d,14.8)+line(d,8.5,'white')+rect(-7.3,y-156,14.6,23,5,SUN,3.8)
        out+=group(c,x,152,-ang+vuelo*(1+i*.15)+2*t)
    return out
def mano_reposo():
    dedos=(path('M-29 -14 Q-44 6 -41 39 C-49 57 -50 84 -34 86 Q-21 88 -18 76 C-18 101 12 111 12 79 C13 98 43 94 40 72 L40 35 Q47 12 27 -9Z','url(#guante)',3.8)
        +path('M42 35 L40 24 C46 -23 1 -31 -15 -25 Q-25 -22 -28 -15 C-57 -21 -78 32 -64 42 Q-46 59 -36 32','url(#guante)',3.8)
        +line('M-18 76 Q-18 58 -10 42 M12 79 Q12 60 17 42',3.3)
        +line('M-28 -15 Q-20 -15 -16 -12 M-28 -1 Q-26 7 -17 10',2.4,'#c7c0e8'))
    return dedos

def puno_reposo(lado):
    """Puño centrado sin girar. Con -1, la derecha del protagonista."""
    return rect(-38,-21,77,43,9,SUN if lado==-1 else VIO,6)


def muestra():
    lienzo=Image.new("RGB",(1920,660),"#f8f6ff")
    for vista,centro in enumerate((313,953,1621)):
        cara=raster(retrato(vista),(-360,-312,610,560),zoom=2)
        cara=cara.resize((610,560), Image.Resampling.LANCZOS)
        lienzo.paste(cara,(centro-360,54),cara)
    return lienzo


if __name__=="__main__":
    muestra().save(Path(__file__).with_name("vistas.png"))
