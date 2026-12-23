"""Mirada, cejas y boca. Fotogramas del ejemplo a 24 fps."""
from pathlib import Path
from PIL import Image
from ..identidad.dibujo import limit, mix, raster, retrato

def serie(f,*keys):
    if f<=keys[0][0]:return keys[0][1]
    for (a,x),(b,y) in zip(keys,keys[1:]):
        if f<=b:
            t=limit((f-a)/(b-a))
            return mix(x,y,t*t*(3-2*t))
    return keys[-1][1]

def expresion(f):
    def k(*keys):return serie(f,*keys)
    g=k((1,-.035),(7,-.035),(16,-.95),(21,-.85),(44,-1),(59,-1),(69,.045),(74,-.02),(81,0),(94,.02),(104,0))
    dx=k((1,-4),(6,-4),(9,-39),(17,-25),(52,-32),(55,-32),(58,42),(59,42),(69,-2),(73,1),(83,0))
    dy=k((1,2),(6,2),(9,20),(17,13),(50,11),(55,11),(58,-8),(61,-8),(68,0),(80,1),(92,-3),(121,-3),(127,0))
    op=k((1,1),(13,1),(18,.96),(27,.8),(55,.8),(58,1.09),(65,1.11),(71,1.09),(75,1),(77,0),(79,0),(82,1),(90,1.01),(114,1.01),(116,0),(118,0),(121,.98))
    brow=k((1,0),(9,9),(18,0),(31,-12),(56,-12),(60,7),(65,12),(72,9),(78,-4),(87,7),(101,6),(119,6),(132,5))
    diff=k((1,0),(10,7),(21,-8),(48,-9),(56,-9),(62,2),(75,4),(91,10),(111,9),(122,13),(132,12))
    tilt=k((1,0),(12,-6),(29,13),(56,13),(62,-6),(70,-1),(80,3),(90,-15),(123,-13),(132,-16))
    smile=k((1,.78),(11,.28),(25,.96),(44,1.15),(58,1.06),(62,-.09),(75,-.10),(80,.43),(90,1.14),(111,1.08),(132,1.1))
    size=k((1,.98),(12,.62),(33,.93),(58,.94),(63,.41),(77,.44),(83,1.0),(90,1.34),(110,1.21),(132,1.21))
    lips=k((1,0),(80,0),(89,.96),(98,.82),(126,.81),(132,.75))
    pink=k((1,0),(64,0),(87,.89),(132,.65))
    return dict(g=g, dx=dx, dy=dy, op=op, brow=brow, diff=diff, tilt=tilt,
                smile=smile, size=size, lips=lips, pink=pink)


def cara(p):
    return dict(g=p["g"], dx=p["dx"], dy=p["dy"], abierto=p["op"], alza=p["brow"],
                desnivel=p["diff"], inclina=p["tilt"], sonrisa=p["smile"],
                ancho=p["size"], labios=p["lips"], dientes=1, rojo=p["pink"])


if __name__=="__main__":
    muestra=Image.new("RGB",(2080,552),"#f8f6ff")
    for j,f in enumerate((12,69,78,105)):
        imagen=raster(retrato(**cara(expresion(f))),(-252,-312,588,563),1.7)
        imagen=imagen.resize((500,479),Image.Resampling.LANCZOS)
        muestra.paste(imagen,(j*520+23,37),imagen)
    muestra.save(Path(__file__).with_name("gestos.png"))
