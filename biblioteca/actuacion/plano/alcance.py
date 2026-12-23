from dibujo import *
from biblioteca.expresion.poses import serie, cara
from biblioteca.actuacion.gesto import direccion, puno, mano, TOTAL, S

from biblioteca.actuacion.brazo import manga, resolver

# Dos tramos, del hombro a la muñeca. Se permite una extensión corta al alcanzar el asa.
def pose(f):
    P=direccion(f)
    b=P['b']; by=P['by']
    def tronco(x,y):
        a=radians(b)
        return 1325+S*(x*cos(a)-(y-451)*sin(a)),by+S*((y-451)*cos(a)+x*sin(a))
    def k(*keys):return serie(f,*keys)
    lift=k((1,0),(19,5),(39,25),(63,22),(70,41),(80,12),(92,32),(103,17),(132,19))
    reach=k((1,0),(20,0),(49,1),(82,1),(98,.82))
    ax,ay=hombro(tronco,P['hx'],P['hy'],reach,lift)
    # Hombro, codo y puño se resuelven juntos para no estirar la manga.
    wx=k((1,1062),(16,1069),(43,805),(62,776),(76,776),(82,773),(95,791),(106,799),(113,790),(121,800),(132,797))
    wy=k((1,1079),(11,1062),(27,780),(42,746),(54,750),(63,757),(77,757),(82,759),(94,731),(101,740),(111,730),(122,746),(132,747))
    P['wrist']=k((1,-62),(12,-61),(30,28),(42,14),(55,9),(62,12),(76,12),(81,11),(91,65),(97,83),(105,48),(113,81),(121,56),(128,68),(132,66))
    codo,(wx,wy)=resolver((ax,ay),(wx,wy))
    P.update(wx=wx,wy=wy)
    return P,tronco,(ax,ay),codo,(wx,wy)

def capas(f):
    P,tronco,a,e,w=pose(f)
    b=P['b']
    B=(*tronco(0,0),b,S)
    T=(P['hx'],P['hy'],P['ang'],S)
    brazo,rad=manga(a,e,w)
    brazo=canesu(tronco,*a)+brazo
    cuerpo=manga_reposo(1,0)
    g=P['g']
    piel,gorra=cabeza(g)
    tono,ojos,cejas,boca=rasgos(**cara(P),dibujar_ojo=ojo)
    yield 'Pantalón',piernas(0),B,(-200,420,400,410)
    yield 'Sudadera',sudadera(-.45),B,(-190,-40,380,530)
    yield 'Brazo en reposo',cuerpo,B,(34,108,264,464)
    yield 'Manga',brazo,(0,0,0,1),(620,520,720,644)
    yield 'Cordones',cordones(-.45,b,P['lag']),B,(-160,130,320,215)
    yield 'Guante',mano(P['spread'],P['flex']),(P['wx'],P['wy'],P['wrist'],1.11),(-222,-124,260,246)
    yield 'Puño',puno(),(P['wx'],P['wy'],rad,1),(-16,-65,90,130)
    yield 'Cabeza',piel,T,(-246,-245,570,490)
    yield 'Gorra',gorra,T,(-242,-312,488,280)
    yield 'Mejillas',tono,T,(-242,-40,484,226)
    yield 'Mirada',ojos,T,(-212,-52,424,172)
    yield 'Cejas',cejas,T,(-212,-134,424,148)
    yield 'Boca',boca,T,(-164,54,300,146)

fondo='''<defs>
<linearGradient id="luz" x1="0%" y1="0%" x2="95%" y2="84%"><stop stop-color="#d7f8f6"/><stop offset=".54" stop-color="#ade5ec"/><stop offset="1" stop-color="#82c7df"/></linearGradient>
<linearGradient id="reflejo" x1="30%" y1="0%" x2="56%" y2="97%"><stop stop-color="#fffdec" stop-opacity=".55"/><stop offset="1" stop-color="#fffdec" stop-opacity="0"/></linearGradient>
</defs>
<rect width="1920" height="1080" fill="url(#luz)"/>
<path d="M239 0H712L-50 680V260Z M800 0H888L-30 810V729Z" fill="url(#reflejo)" opacity=".64"/>
<path d="M0 950 Q420 840 1180 869 T1920 806 V1080H0Z" fill="#6eb5d4" opacity=".34"/>'''
maletin=Path(__file__).with_name('maletin.svg').read_text().split('>',1)[1].rsplit('</svg>',1)[0]
maletin=group(maletin,600-.73*401,870-.73*708,0,.73)
def plano(f):
    return fondo+''.join(group(s,*t) for n,s,t,r in capas(f))+maletin
