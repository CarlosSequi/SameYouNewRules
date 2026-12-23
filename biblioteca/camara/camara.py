"""Reencuadres sobre un mismo eje. Todos los cortes conservan el número de fotograma."""
from biblioteca.movimiento.acciones import paso

FPS=24
N=264
# Ventanas en el dibujo de control de 2304 × 1296. Una cámara óptica nueva
# requeriría resolver otra vez las caras, la profundidad del asa y las oclusiones.
def dirigida(f):
    if f<78:
        # Dar aire a la carrera por la derecha y adelantar el cuadro en la frenada.
        x=-64+510*paso(f,29,70)
        y=40+18*paso(f,27,69)
        w=1712
    elif f<194:
        # La mirada baja a la mano. Seguimos el peso y luego dejamos ver a quien observa.
        q=paso(f,106,155)
        t=paso(f,156,188)
        w=988-44*paso(f,78,109)+180*t
        x=777+58*q+175*t
        y=127+12*paso(f,78,103)-16*q-101*t
    elif f<208:
        # La encargada mira el timbre. El mismo dedo entra y sale por arriba.
        x,y,w=1553,410,391
    else:
        # Dejar los dos rostros y la mano abierta juntos para el remate.
        q=paso(f,218,258)
        x,y,w=1014+18*q,20+10*q,1160-58*q
    return (x,y,w,w*9/16)
