"""Bocas para las tomas de biblioteca.historia.guion, a 24 fps. F1 empieza en la muestra 0.

Alineación a oído con los WAV de cada personaje y por bandas de energía de
1000 muestras a 24 kHz. Las consonantes sordas y los cierres tienen claves
propias. Una vocal no crece por el ruido de una ese. Al sustituir una toma
se ajusta su fila en FRASES sin tocar los dibujos.
"""
from biblioteca.identidad.dibujo import EYE, cut, line, oval, path

# Semiancho, apertura de mandíbula, redondez, incisivos y altura de la lengua.
POSES = {
    "M":  (29, .00, .00, .00, .00),   # también /b/
    "S":  (34, .24, .12, .95, .00),
    "T":  (30, .19, .14, .61, .08),   # contacto de lengua, labios separados
    "TH": (31, .34, .13, .52, .78),
    "L":  (30, .40, .27, .33, .85),
    "N":  (30, .23, .21, .37, .30),
    "K":  (29, .26, .21, .17, .15),
    "A":  (38, .98, .36, .20, .37),
    "E":  (39, .75, .19, .39, .30),
    "I":  (38, .43, .12, .52, .13),
    "O":  (25, .89, .93, .00, .24),
    "U":  (17, .56, .98, .00, .08),
    "R":  (24, .51, .67, .10, .22),
}

# Fotograma, pose y, en sílabas débiles, intensidad. El último par de
# números de cada frase controla la tensión de las comisuras de inicio a fin.
FRASES = [
    # Hey
    ([(266,"E",.30), (268,"E"), (269,"E"), (272,"I"), (274,"I",.72),
      (276,"M")], -.83,-.90),
    # That's / not / your / bag
    ([(280,"TH",.69), (282,"A"), (283,"E"), (285,"S"), (286,"S"),
      (287,"N"), (289,"A",.91), (291,"T"), (292,"R"), (293,"R",.68),
      (294,"M"), (296,"E"), (298,"E",.92), (300,"E",.63), (302,"K"),
      (303,"K",.79), (305,"M")], -.89,-.88),
    # I / know
    ([(314,"A",.51), (315,"E",.89), (317,"N"), (319,"O",.89),
      (320,"O"), (323,"U",.87), (325,"U",.50), (327,"M")], -.58,-.40),
    # I'm / trying / to re-turn / it
    ([(333,"A",.35), (334,"A",.77), (335,"I",.78), (336,"M"), (337,"M"),
      (338,"T"), (339,"R"), (340,"A"), (341,"E"), (343,"I"), (344,"N"),
      (346,"R",.91), (348,"T"), (349,"T"), (351,"R",1.20), (352,"R",1.16),
      (354,"N"), (356,"I"), (358,"I",.77), (360,"T"), (362,"M")], -.45,-.58),
    # Then / why / did / you / take / it
    ([(380,"TH",.87), (381,"E",.86), (383,"N"), (385,"U",.77),
      (386,"O",.82), (388,"A"), (390,"I"), (391,"T"), (392,"I",.80),
      (394,"T"), (396,"U",.79), (398,"T"), (400,"E",.90), (401,"I"),
      (403,"K"), (405,"I",1.07), (407,"T"), (409,"T",.90), (411,"M")], -.81,-.79),
    # Watch / this
    ([(421,"U",.62), (422,"U"), (424,"A",.9), (425,"A"), (427,"T"),
      (428,"S"), (430,"TH",.9), (432,"I"), (434,"I",.82), (435,"S"),
      (437,"S",.5), (439,"M")], .0,.28),
    # It / works / with / an-y-thing
    ([(442,"I",.64), (443,"I"), (444,"T"), (445,"U"), (447,"R",1.29),
      (449,"S"), (450,"S"), (451,"U",.74), (453,"TH"), (454,"E",.90),
      (455,"N",1.24), (456,"I"), (458,"TH"), (460,"I",1.21), (462,"I",.81),
      (464,"N"), (467,"M")], .29,.52),
    # Did / you / just / steal / my / bell
    ([(635,"T",.69), (637,"I"), (638,"T"), (640,"U",.87), (641,"T"),
      (643,"A",.76), (645,"S"), (648,"S"), (649,"T"), (651,"I",1.18),
      (653,"L"), (654,"M"), (655,"M"), (656,"A",.45), (657,"E",.95), (658,"I",.90),
      (659,"M"), (660,"M"), (662,"E",1.18), (664,"E"), (666,"L",1.16),
      (668,"L",.75), (670,"M")], -.25,-.84),
]


def pose(clave):
    ancho, a, r, d, l = POSES[clave[1]]
    intensidad = clave[2] if len(clave) > 2 else 1
    return ancho*(.83+.17*intensidad), min(1,a*intensidad), r, d, l


def dibujar(ident, ancho, a, r, d, l, gesto):
    """Centro local (0,0), radio facial 220. El montaje aporta el giro y la posición."""
    w = ancho
    # El labio superior se retrae y el inferior recorre algo más de la mitad.
    y = -6.8*gesto*(1-r)*(1-.29*a)
    izq, der = y+gesto, y-gesto
    if a < .045:
        trazo = line(f'M{-w} {izq} Q0 {-y} {w} {der}', 8.7, EYE)
    else:
        arriba, abajo = -16*a, 21*a
        # Dos mitades con tangentes compartidas. Gesto anguloso en /i/ y
        # tangente casi vertical en /u/ para redondear las comisuras.
        x1 = w*(.45+.10*r)
        x2 = w*(.61+.39*r)
        alto = arriba*(.82-.27*r)+y*(.18+.27*r)
        bajo = abajo*(.88-.33*r)+y*(.12+.33*r)
        forma = (f'M{-w} {izq} C{-x2} {alto} {-x1} {arriba} 0 {arriba} '
                 f'C{x1} {arriba} {x2} {alto} {w} {der} '
                 f'C{w} {bajo} {x1} {abajo} 0 {abajo} '
                 f'C{-x1} {abajo} {-w} {bajo} {-w} {izq}Z')
        dentro = ''
        if l > .02:
            dentro += oval(2, abajo+10-30*a*l, w*.64, 10, '#f68999')
        if d > .02:
            borde = arriba+min(9.8, 37*a*d)
            dentro += path(f'M-48 -26H48V{borde-4} Q0 {borde+4} -48 {borde-4}Z','#fffef7')
        trazo = path(forma,EYE)
        if dentro:
            trazo += cut(ident, path(forma), dentro)
        trazo += line(forma, 4.2 + 4.5*max(0,1-a/.23), EYE)
    return f'<g data-apertura="{a:.3f}">{trazo}</g>'


def boca(f):
    """SVG de quien habla. Durante el relato y las pausas manda el gesto de escucha."""
    for claves, inicio, fin in FRASES:
        desde, hasta = claves[0][0], claves[-1][0]
        if desde <= f <= hasta:
            gesto = inicio+(fin-inicio)*(f-desde)/(hasta-desde)
            for uno, dos in zip(claves, claves[1:]):
                if uno[0] <= f <= dos[0]:
                    u = (f-uno[0])/(dos[0]-uno[0])
                    u = .35*u+.65*u*u*(3-2*u)
                    p = [a+(b-a)*u for a,b in zip(pose(uno), pose(dos))]
                    return dibujar(f'vozF{f}', *p, gesto)
    return ''
