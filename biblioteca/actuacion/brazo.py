"""Manga derecha y codo para una mano que se extiende hacia la izquierda del plano."""
from math import atan2, degrees, hypot, sqrt
from ..identidad.dibujo import NIGHT, group, limit, line, mix, path


def resolver(a, w, longitud=300):
    """Devuelve el codo y la muñeca alcanzable con una extensión máxima del 5 %."""
    ax,ay=a
    wx,wy=w
    dx,dy=wx-ax,wy-ay
    d=hypot(dx,dy)
    if longitud <= 0 or d <= longitud * .06:
        raise ValueError("La pose requiere repliegue en profundidad")
    reserva=longitud*.01
    transicion=8*longitud/300
    dist=min(d,longitud*1.05-reserva)
    # La transición a brazo extendido atenúa los cambios de ángulo del codo.
    delta=dist+reserva-longitud
    largo=longitud+max(0,delta)+max(0,transicion-abs(delta))**2/(4*transicion)
    u,v=dx/d,dy/d
    wx,wy=ax+u*dist,ay+v*dist
    prox,distal=largo*.47,largo*.53
    x=(prox**2-distal**2+dist**2)/(2*dist)
    h=sqrt(max(0,prox**2-x*x))
    ex,ey=ax+x*u+h*v,ay+x*v-h*u
    return (ex,ey),(wx,wy)


def manga(a,e,w):
    # Dos curvas tangentes en el codo con puño perpendicular al antebrazo.
    ax,ay=a;ex,ey=e;wx,wy=w
    def unit(x,y):
        m=hypot(x,y)
        return x/m,y/m
    ux,uy=unit(ex-ax,ey-ay)
    vx,vy=unit(wx-ex,wy-ey)
    tx,ty=unit(ux+vx,uy+vy)
    R=61/max(.66,tx*vx+ty*vy)
    def borde(s):
        x1,y1=ax-uy*62*s,ay+ux*62*s
        x2,y2=ex-ty*R*s,ey+tx*R*s
        x3,y3=wx-vy*53*s,wy+vx*53*s
        return (x1,y1),(x2,y2),(x3,y3)
    def punto(x,y):return f'{x:.2f} {y:.2f}'
    def trazo(s,invert=False):
        (x1,y1),(x2,y2),(x3,y3)=borde(s)
        a1=mix(x1,x2,.39)+uy*3*s,mix(y1,y2,.39)-ux*3*s
        a2=mix(x1,x2,.73),mix(y1,y2,.73)
        b1=mix(x2,x3,.27),mix(y2,y3,.27)
        b2=mix(x2,x3,.60)-vy*6*s,mix(y2,y3,.60)+vx*6*s
        if s<0:
            # Cara exterior de la manga. El codo conserva su radio incluso al doblarse.
            r=-60*s
            ini=(ex-9*ux+uy*r,ey-9*uy-ux*r)
            fin=(ex+9*vx+vy*r,ey+9*vy-vx*r)
            curvatura=9+(4*r/3)*hypot(ux-vx,uy-vy)/(2+hypot(ux+vx,uy+vy))
            c=(ini[0]+ux*curvatura,ini[1]+uy*curvatura)
            d=(fin[0]-vx*curvatura,fin[1]-vy*curvatura)
            a1=(mix(x1,ini[0],.46)+uy*3*s,mix(y1,ini[1],.46)-ux*3*s)
            b2=(mix(fin[0],x3,.57)-vy*6*s,mix(fin[1],y3,.57)+vx*6*s)
            if invert:
                return f'L{punto(x3,y3)} Q{punto(*b2)} {punto(*fin)} C{punto(*d)} {punto(*c)} {punto(*ini)} Q{punto(*a1)} {punto(x1,y1)}'
            return f'M{punto(x1,y1)} Q{punto(*a1)} {punto(*ini)} C{punto(*c)} {punto(*d)} {punto(*fin)} Q{punto(*b2)} {punto(x3,y3)}'
        if invert:
            return f'L{punto(x3,y3)} Q{punto(*b2)} {punto(*b1)} Q{punto(x2,y2)} {punto(*a2)} Q{punto(*a1)} {punto(x1,y1)}'
        return f'M{punto(x1,y1)} Q{punto(*a1)} {punto(*a2)} Q{punto(x2,y2)} {punto(*b1)} Q{punto(*b2)} {punto(x3,y3)}'
    d=trazo(1)+trazo(-1,True)+f' A62 62 0 0 0 {punto(*borde(1)[0])}Z'
    out=path(d,'url(#tela)')
    out+=path(trazo(-1)+trazo(-.71,True)+f' Q{ax-ux*49+uy*45} {ay-uy*49-ux*45} {ax-ux*61} {ay-uy*61} Q{ax-ux*62+uy*62} {ay-uy*62-ux*62} {punto(*borde(-1)[0])}Z',NIGHT)
    out+=line(d,9.5)
    out+=group(path('M-5 -59 Q-32 -54 -43 -32 Q-39 -56 -5 -59Z','#925bfc'),ax,ay,degrees(atan2(uy,ux))-90)
    # Pliegue interior al superponerse las dos partes de la manga.
    pliegue=limit((.22-ux*vx-uy*vy)/.80)
    if pliegue>0:
        i,j,k=borde(1)
        x,y=(.0675*(i[n]+k[n])+.865*j[n] for n in (0,1))
        p=(x-19*vx*pliegue,y-19*vy*pliegue)
        q=(x-(40*vx-15*vy)*pliegue,y-(40*vy+15*vx)*pliegue)
        out+=line(f'M{punto(x,y)} Q{punto(*p)} {punto(*q)}',7*pliegue)
    ang=degrees(atan2(-vy,-vx))
    return out,ang
