"""Lámina de dirección. Mismo modelo y fotogramas que el plano."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from dibujo import INK,VIO,SUN

W,H=2880,2130
canvas=Image.new('RGB',(W,H),'#f8f6ff')
d=ImageDraw.Draw(canvas)
def rotulo(x,y,texto,tam,weight=0,color=INK,anchor='lm',esp=0):
    font=ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',tam,index=weight)
    if esp:
        length=sum(font.getlength(l) for l in texto)+esp*(len(texto)-1)
        if anchor=='mm':x-=length/2
        if anchor=='rm':x-=length
        for l in texto:
            d.text((x,y),l,font=font,fill=color,anchor='lm')
            x+=font.getlength(l)+esp
    else:d.text((x,y),texto,font=font,fill=color,anchor=anchor)
def barra(x,y,x2,c='#ddd6f0',w=3):d.line((x,y,x2,y),fill=c,width=w)
def pegar(im,x,y,w,h):
    im=im.resize((w,h),Image.Resampling.LANCZOS)
    canvas.paste(im,(x,y),im if 'A' in im.getbands() else None)

# Título, dos tintas de referencia y guías de proporción.
rotulo(90,97,'Same You, New Rules',88,8)
rotulo(100,185,'PRUEBA 01    /    ALCANCE DEL BRAZO    /    V03',32,0,VIO,esp=4)
for x,col in ((2138,SUN),(2492,VIO)):
    d.ellipse((x,82,x+76,158),fill=col)
    rotulo(x+100,124,col.upper(),43,0)
for y in (291,571,791,1031,1387):
    barra(91,y,W-91)
xs=[399,1095,1794,2480]
for j,(x,n) in enumerate(zip(xs,['Frente','Tres cuartos','Perfil provisional','Silueta'])):
    im=Image.open('cache/'+n+'.png').convert('RGBA')
    off=[0,25,48,0][j]
    pegar(im,x-365+off,252,698,1150)
    if j!=2:
        rotulo(x,1460,n,49,0,anchor='mm')
    else:
        rotulo(x-11,1460,'Perfil',49,0,anchor='rm')
        rotulo(x+13,1462,'provisional',45,2,VIO)
# Tríptico sin pistas de interpretación.
d.rectangle((0,1540,W,H),fill=INK)
for i,f in enumerate((25,54,105)):
    x=74+i*921
    im=Image.open(f'cache/f{f}.png')
    pegar(im,x,1582,890,501)
    d.rectangle((x,1582,x+117,1638),fill=INK)
    rotulo(x+52,1608,f'F{f:03d}',30,0,'#faf9ff','mm')
canvas.save('SYNR_01_lamina.png')
canvas.resize((1440,1065),Image.Resampling.LANCZOS).save('cache/lamina.png')
