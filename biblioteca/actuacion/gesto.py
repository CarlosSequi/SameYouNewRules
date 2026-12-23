"""Movimiento del torso, la cabeza y la mano del protagonista a 24 fps."""
from pathlib import Path
from ..identidad.dibujo import SUN, GOLD, path, rect, line, interp, limit, cut, group, raster
from ..expresion.poses import serie, expresion

TOTAL=132
S=1.36
def mano(abrir,flex):
    def paso(d,s):return interp(d,s,flex)
    # Los dos dedos de detrás se ven bajo el índice en escorzo.
    f1=paso('M-65 -32 C-124 -26 -129 22 -128 41 C-125 68 -94 69 -92 44 Q-90 13 -47 23',
            'M-65 -32 C-125 -20 -121 39 -111 57 C-100 74 -72 67 -79 42 Q-86 20 -47 23')
    f2=paso('M-68 -45 C-119 -42 -157 -25 -160 23 C-162 54 -134 64 -125 38 Q-117 4 -78 1',
            'M-68 -45 C-122 -42 -155 -11 -145 43 C-140 70 -106 70 -112 40 Q-119 9 -78 1')
    d1=paso('M20 -25 C-26 -45 -61 -67 -119 -53 C-158 -44 -188 -13 -186 20 C-185 41 -158 47 -149 25 C-136 -3 -108 -12 -83 -4',
            'M20 -25 C-26 -45 -69 -65 -125 -40 C-165 -22 -180 13 -171 45 C-165 68 -134 66 -136 42 C-141 16 -113 -6 -83 -4')
    d2=paso('M-87 -12 C-74 1 -76 24 -90 48 C-105 75 -74 91 -56 72 C-34 51 -43 34 -21 29 L16 29',
            'M-87 -12 C-71 2 -72 43 -93 59 C-113 77 -90 104 -66 91 C-37 75 -48 43 -21 34 L16 29')
    if abrir<.22:
        # Relaja el pulgar al volver la palma.
        t=abrir/.51
        d2=interp(d2,'M-63 -15 C-74 -1 -93 14 -115 15 C-144 19 -137 52 -109 54 C-72 57 -50 39 -21 32 L16 29',t)
        out=path(f1,'#e1dbf7',6.3)+path(f2,'#efeaff',6.5)
        out+=path(d1+' L-76 9 Q-44 21 -10 14 L18 9Z','#fffeff')
        out+=path(d2+' L19 -17 Q-64 -37 -87 -12Z','#fffeff')
        out+=cut('sombraDedo',path(d2+' L19 -17 Q-64 -37 -87 -12Z'),path(interp('M-92 60 Q-81 85 -57 49 Q-43 27 -17 23 Q-36 37 -41 50 C-57 96 -98 81 -92 60Z',
                         'M-96 76 Q-78 93 -58 62 Q-43 30 -17 28 Q-36 38 -40 57 C-48 94 -92 104 -96 76Z',flex),'#dcd5f5',extra=f'opacity="{1-t}"'))
        out+=line(d1,6.6)+line(d2,6.6)+line('M16 29 Q47 0 20 -25',6.6)
        return out
    # Cinco dibujos de paso para el cambio de escorzo. El pulgar se
    # desliza por la palma mientras se separan los otros tres dedos.
    if abrir<.43:
        base='M22 14 Q-15 36 -64 46 L-108 61 C-127 69 -139 47 -130 27 L-126 18 Q-131 23 -134 37 C-140 59 -167 52 -161 22 L-154 3 Q-159 5 -162 17 C-168 36 -195 25 -186 1 C-171 -51 -103 -72 -39 -47 L20 -25 Q36 -3 22 14Z'
        pulgar='M-81 -9 C-78 3 -91 16 -113 26 C-145 39 -124 77 -94 64 Q-56 49 -35 36 Q-5 28 16 26'
        return path(base,'url(#guante)',6.7)+line('M-154 3 Q-126 -19 -83 -5',5)+path(pulgar+' L18 -10 Q-34 -33 -81 -9Z','#fffefe')+line(pulgar,6.6)
    if abrir<.575:
        base='M22 14 Q-19 35 -63 47 L-117 66 C-141 76 -154 46 -137 30 L-123 19 L-150 33 C-174 45 -192 13 -171 -4 L-142 -18 L-168 -12 C-193 -4 -204 -35 -174 -48 Q-122 -78 -40 -48 L20 -25 Q36 -3 22 14Z'
        pulgar='M-61 -15 Q-89 -2 -112 -4 C-143 -8 -153 30 -119 37 Q-70 47 -40 35 Q-18 25 16 24'
        return path(base,'url(#guante)',6.7)+path(pulgar+' L18 -10 Q-34 -33 -61 -15Z','#fffefe')+line(pulgar,6.6)
    if abrir<.71:
        base='M22 14 Q-18 48 -96 64 L-126 75 C-156 87 -166 47 -142 38 L-114 23 L-158 29 C-191 33 -199 -5 -168 -11 L-124 -23 L-173 -30 C-204 -35 -192 -69 -168 -67 Q-111 -64 -58 -50 L20 -25 Q36 -3 22 14Z'
        pulgar='M-67 23 Q-79 13 -105 -6 C-132 -24 -111 -57 -86 -43 Q-65 -32 -37 -28 Q-19 -27 17 -17'
        return path(base,'url(#guante)',6.7)+path(pulgar+' L-13 22 Q-44 35 -67 23Z','#fffefe')+line(pulgar,6.4)
    if abrir<.84:
        base='M22 14 Q-16 46 -92 67 L-130 84 C-155 97 -174 60 -150 46 L-105 26 L-170 33 C-199 35 -207 2 -179 -7 L-112 -19 L-172 -37 C-202 -45 -187 -80 -165 -75 Q-119 -72 -74 -48 L20 -25 Q36 -3 22 14Z'
        pulgar='M16 -24 Q-28 -30 -75 -67 C-98 -85 -119 -54 -98 -37 Q-70 -8 -59 15'
        return path(base,'url(#guante)',6.7)+path(pulgar+' Q-19 20 16 -24Z','#fffefe')+line(pulgar,6.4)
    v=limit((abrir-.84)/.16)
    contour=interp(
        'M22 14 Q-9 32 -33 52 C-52 68 -76 66 -98 73 L-136 92 C-158 103 -177 73 -156 56 Q-133 41 -107 30 L-182 38 C-210 40 -213 4 -190 -2 Q-157 -11 -110 -14 L-174 -36 C-200 -45 -192 -82 -167 -80 Q-122 -74 -77 -47 C-73 -49 -82 -52 -90 -64 L-95 -74 C-105 -96 -77 -105 -65 -88 Q-34 -53 -13 -38 Q0 -29 24 -22 Q32 -2 22 14Z',
        'M22 14 Q-9 32 -33 52 C-52 68 -76 66 -98 73 L-136 92 C-158 103 -177 73 -156 56 Q-133 41 -107 30 L-182 38 C-210 40 -213 4 -190 -2 Q-157 -11 -110 -14 L-174 -36 C-200 -45 -192 -82 -167 -80 Q-122 -74 -77 -47 C-73 -49 -86 -68 -90 -85 L-91 -91 C-95 -113 -64 -120 -55 -100 Q-34 -53 -13 -38 Q0 -29 24 -22 Q32 -2 22 14Z',v)
    return path(contour,'url(#guante)',6.7)+line('M-77 -47 Q-86 -19 -62 1',4,'#c6bce8')

def puno():
    return (rect(-6,-56,68,112,13,SUN,9)
            +path('M0 26 Q21 43 57 29 L57 42 Q57 51 46 51 H9 Q-1 51 0 42Z',GOLD)
            +line('M6 -24 V-37 Q6 -44 14 -44 H39',6,'#ffe97f'))

def direccion(f):
    def k(*keys):return serie(f,*keys)
    # La mirada se adelanta a la cabeza. La muñeca termina el viaje por inercia.
    b=k((1,-1),(14,-2),(21,1),(53,-15),(65,-15),(74,-12),(80,-13),(94,-6),(101,-7),(132,-6))
    by=k((1,1062),(15,1053),(23,1068),(53,1074),(63,1074),(70,1050),(81,1070),(93,1057),(101,1062),(132,1067))
    hx=k((1,1310),(14,1302),(21,1330),(53,1110),(62,1109),(71,1143),(78,1138),(93,1221),(101,1204),(132,1212))
    hy=k((1,449),(14,438),(22,461),(53,505),(62,506),(68,448),(73,454),(79,472),(91,434),(99,447),(132,448))
    ang=k((1,-2),(12,-4),(22,-1),(52,-11),(61,-11),(69,1.5),(75,0),(81,-3),(93,9),(100,7),(119,8),(132,6))
    wx=k((1,1051),(15,1044),(22,1003),(43,644),(56,565),(62,551),(76,551),(82,548),(93,543),(101,558),(111,544),(120,557),(132,553))
    wy=k((1,989),(14,973),(37,547),(44,531),(57,557),(63,569),(77,569),(82,566),(94,545),(101,554),(111,542),(121,553),(132,559))
    wrist=k((1,-62),(15,-61),(25,-24),(34,21),(41,13),(47,5),(56,-2),(62,-6),(76,-6),(81,-10),(91,84),(97,108),(105,64),(113,105),(121,73),(128,89),(132,87))
    flex=k((1,1),(21,.88),(37,.09),(51,.2),(63,.7),(78,.7),(86,0))
    spread=k((1,0),(81,0),(91,1))
    lag=k((1,0),(22,-4),(42,8),(56,-4),(65,0),(80,2),(92,-7),(105,2),(114,-1),(132,0))
    return dict(b=b, by=by, hx=hx, hy=hy, ang=ang, wx=wx, wy=wy, wrist=wrist,
                flex=flex, spread=spread, lag=lag, **expresion(f))


if __name__=="__main__":
    # Recortes centrados en la muñeca para revisar la transición del pulgar.
    from PIL import Image
    muestra=Image.new("RGB",(1830,412),"#c9eff4")
    for i,(f,angulo) in enumerate([(54, 39.3216), (85, 35.6785), (87, 36.8134), (105, 40.283), (113, 39.9224)]):
        p=direccion(f)
        forma=group(mano(p["spread"],p["flex"]),0,0,p["wrist"],1.11)
        forma+=group(puno(),0,0,angulo,1.11)
        im=raster(forma,(-250,-254,420,408),2)
        box=im.getbbox()
        x=(box[0]+box[2])//2
        y=(box[1]+box[3])//2
        im=im.crop((x-364,y-402,x+364,y+402)).resize((364,402),Image.Resampling.LANCZOS)
        muestra.paste(im,(i*366+1,5),im)
    muestra.save(Path(__file__).with_name("mano.png"))
