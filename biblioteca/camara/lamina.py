"""Reparto a una escala común y contraste de ambientes. Fuentes vectoriales independientes."""
import re
from .escena import cuadro, plano
from biblioteca.expresion.pestanas import ojo
from biblioteca.identidad.dibujo import group as g, rect, path, line, retrato, raster, svg, INK
from biblioteca.identidad.modelo import modelo, manga_reposo
from biblioteca.identidad.dibujo import piernas,sudadera,cordones
from biblioteca.entornos.anden import anden
from biblioteca.reparto.viajero import viajero
from biblioteca.reparto.reparto import figura
from PIL import ImageFont, Image, ImageDraw
from biblioteca.entornos.consigna import ABIERTO, alfa, fondo, mostrador, timbre, luz, pintura
from pathlib import Path

def de_viaje():
    # Ya ha visto el billete. Pequeña inclinación para dirigir los ojos.
    b=piernas(1)+manga_reposo(1,1)+sudadera(1)+cordones(1)+manga_reposo(-1,1)
    cara=retrato(.98,dx=30,dy=25,alza=7,desnivel=-9,inclina=-3,abierto=1,
            ancho=.9,sonrisa=.83,labios=.65,dientes=.4,dibujar_ojo=ojo)
    return b+g(cara,7,5,11)

def ocaso():
    defs="""<defs>
    <filter id="ambiente" color-interpolation-filters="sRGB">
      <feColorMatrix type="matrix" values=".938 .018 .013 0 .025  0 .825 .025 0 .025  0 .012 .92 0 .093  0 0 0 1 0"/>
    </filter>
    <filter id="bordeCalido" color-interpolation-filters="sRGB">
      <feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 .85  0 0 0 0 .52  0 0 0 1 0"/>
    </filter>
    <filter id="rebote" x="-35%" y="-35%" height="170%" width="170%" color-interpolation-filters="sRGB">
      <feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 .55  0 0 0 0 .26  0 0 0 1 0"/>
      <feGaussianBlur stdDeviation="11"/>
    </filter>
    <filter id="contraluz"><feGaussianBlur stdDeviation="3.7"/></filter>
    </defs>"""
    b=pintura()+defs+anden()
    actores=[('prota',g(de_viaje(),740,943-822*.595,0,.595),740,943,-1,125),
             ('viajero',g(viajero(),1175-300*.765,952-725*.765,0,.765),1175,952,1,152)]
    for name,d,x,y,side,tam in actores:
        q=f'M{x-tam*.5} {y-4} h{tam} l{side*206+90} 167 h{-tam-210}Z'
        b+=f'<g filter="url(#contraluz)" opacity=".42">'+path(q,'#2d153d')+'</g>'
        b+=luz(x,y,tam*1.3,18,.92,'sombra')
        b+=luz(x+tam*.44,y-1,tam*.57,10,.91,'sombra')+luz(x-tam*.43,y-1,tam*.55,9,.91,'sombra')
        b+=f'<defs><g id="estFigura{name}">{d}</g></defs>'
        def copia(fil,dx=0,dy=0):
            return f'<g transform="translate({dx} {dy})" filter="url(#{fil})"><use xmlns:xlink="http://www.w3.org/1999/xlink" xlink:href="#estFigura{name}"/></g>'
        b+=alfa(copia('rebote',-side*6,-2),.60)+copia('bordeCalido',-side*3,-1.7)+copia('ambiente')
    b+=luz(887,471,252,239,.23)
    return b

def guardar(nombre,d,box):
    nombre.with_suffix('.svg').write_text(svg(d,box))

def timbre_editable():
    # La escena se aprobó como SVG independiente. Los párpados numerados al
    # dibujar el reparto no deben cambiar los identificadores de esta escena.
    ids = {}
    def mascara(m):
        return ids.setdefault(m[0], f'parpado{len(ids)}')
    return re.sub(r'\bparpado\d+\b', mascara, plano(203))

def sombra(x,y,w):
    return luz(x,y,w,29,.46,'sombra')
def elenco():
    y=1532
    poses=[('Protagonista',modelo(.91),310,y-821*.78,.78,204),
           ('Encargada',figura(),845-300*1.228,y-925*1.228,1.228,198),
           ('Viajero',viajero(),1394-290*.98,y-725*.98,.98,194)]
    d=pintura()+rect(0,0,1680,1920,0,'#fff9ee')
    d+=alfa(path('M0 1532 H1680 V1920 H0Z','#f4e7d6'),.76)
    d+=line('M0 1532 H1680',3,'#e1cfc3')
    for n,(name,p,x,base,sc,m) in enumerate(poses):
        xx=[310,845,1394][n]
        d+=sombra(xx,y+2,m)+f'<g id="{name}">'+g(p,x,base,0,sc)+'</g>'
    return d

def fuente(tam,peso=2):
    return ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',tam,index=peso)

def lamina():
    dep=Path('cache/03')
    dep.mkdir(exist_ok=True,parents=True)
    env=ocaso()
    guardar(dep/'Anden',env,(0,0,1920,1080))
    guardar(dep/'Consigna',fondo()+mostrador()+timbre(0,-1),ABIERTO)
    guardar(dep/'Encargada',figura(),(0,0,600,960))
    guardar(dep/'Viajero',viajero(),(0,0,600,760))
    guardar(dep/'Reparto',elenco(),(0,0,1680,1920))
    guardar(dep/'El_timbre',timbre_editable(),ABIERTO)
    noche=raster(env,(0,0,1920,1080),1.25).convert('RGB')
    dia=cuadro(192,'abierto',2304,1.3)
    dia.save(dep/'SYNR_03_consigna.png')
    noche.save(dep/'SYNR_03_anden.png')
    board=Image.new('RGB',(3384,1920),'#231e40')
    board.paste(raster(elenco(),(0,0,1680,1920),1.5).resize((1680,1920),Image.Resampling.LANCZOS),(0,0))
    draw=ImageDraw.Draw(board)
    draw.text((107,115),'SAME YOU, NEW RULES',font=fuente(39,8),fill='#6237c8',anchor='lm')
    draw.line((640,117,1405,117),fill='#ddcdbe',width=3)
    draw.rounded_rectangle((1453,70,1576,156),radius=42,fill='#ffcb28')
    draw.text((1514,112),'03',font=fuente(47,8),fill=INK,anchor='mm')
    draw.text((96,287),'La consigna',font=fuente(160,8),fill=INK,anchor='lm')
    draw.text((107,433),'Reparto y luz',font=fuente(60,5),fill='#715985',anchor='lm')
    for x,name in [(310,'Protagonista'),(845,'Encargada'),(1394,'Viajero')]:
        draw.text((x,1651),name,fill=INK,font=fuente(50,0),anchor='mm')
    draw.line((112,1770,1568,1770),fill='#cfbbac',width=3)
    for i,(tag,img,hora) in enumerate([('Consigna',dia,'Mediodía'),('Andén',noche,'Anochecer')]):
        sy=i*960
        board.paste(img.resize((1704,959),Image.Resampling.LANCZOS),(1680,sy))
        draw.rounded_rectangle((1721,sy+40,2224,sy+118),radius=36,fill='#261d42')
        draw.text((1758,sy+78),tag,fill='#ffce35',font=fuente(39,0),anchor='lm')
        draw.text((2188,sy+78),hora,fill='#fff9ed',font=fuente(38,5),anchor='rm')
        draw.ellipse((1981,sy+74,1991,sy+84),fill='#ac92be')
    board.save(dep/'SYNR_03_lamina.png')
if __name__=='__main__':lamina()
