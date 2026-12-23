"""Guante izquierdo de la prueba 02, en milímetros respecto a Agarre_asa."""
from biblioteca.identidad.dibujo import interp, line, path, limit, cut


def mano_carrera(abrir,canto=0):
    """Guante relajado. Se estiran los dedos durante la frenada."""
    def forma(cerrada,abierta):return interp(cerrada,abierta,abrir)
    palma=forma(
        'M-29 -14 Q-48 -2 -47 26 C-56 49 -41 70 -19 68 Q-12 68 -7 64 C4 76 24 72 29 60 C46 59 56 41 52 24 L46 10 Q39 -14 27 -17Z',
        'M-29 -14 Q-44 6 -41 39 C-49 57 -50 84 -34 86 Q-21 88 -18 76 C-18 101 12 111 12 79 C13 98 43 94 40 72 L40 35 Q47 12 27 -9Z')
    pulgar=forma(
        'M39 2 L30 -8 C14 -25 -5 -21 -16 -18 Q-39 -14 -49 5 C-63 30 -47 50 -29 44 Q-17 42 -10 28',
        'M42 35 L40 24 C46 -23 1 -31 -15 -25 Q-25 -22 -28 -15 C-57 -21 -78 32 -64 42 Q-46 59 -36 32')
    pliegue=forma('M-7 64 Q-13 57 -12 47 M29 60 Q19 55 18 42',
                  'M-18 76 Q-18 58 -10 42 M12 79 Q12 60 17 42')
    if canto:
        # El pulgar se esconde al girar la palma hacia el asa.
        palma=interp(palma,'M-31 -14 Q-45 18 -38 48 C-35 77 -23 111 -4 105 Q9 102 4 85 C16 105 40 95 30 71 C42 83 63 72 52 49 L41 26 Q43 12 27 -9Z',canto)
        pulgar=interp(pulgar,'M42 29 L40 24 C46 -23 1 -31 -15 -25 Q-25 -22 -28 -15 C-38 -8 -46 13 -38 37 Q-35 46 -30 47',canto)
        pliegue=interp(pliegue,'M4 85 Q-3 72 -5 54 M30 71 Q19 57 19 39',canto)
    return (path(palma,'url(#guante)',4.6)+line(pliegue,3.8)
            +path(pulgar,'url(#guante)',4.6)
            +line(forma('M-10 28 Q-6 22 4 22','M-28 -1 Q-26 7 -17 10'),3,'#c7c0e8'))


def agarre(cierre):
    """Devuelve las dos capas que rodean el asa. La muñeca queda en (-80, -10)."""
    t = limit(cierre)
    def curva(a, b, peso=t):
        return interp(a, b, peso)

    # La parte de la palma que queda al otro lado de la barra.
    fondo = curva('M-89 -27 Q-34 -64 24 -57 C50 -47 65 -38 42 -26 Q19 -33 -14 -18 Q-36 -6 -64 10 L-86 7Z',
                  'M-89 -27 Q-34 -64 19 -52 C46 -45 48 10 31 16 Q8 24 -26 17 Q-46 11 -64 10 L-86 7Z')
    detras = path(fondo,'#d7cdef',7.4)

    # Los tres dedos giran por delante de la barra, con un único borde exterior.
    dedos = curva(
        'M-136 -24 Q-84 -45 -65 -56 C-13 -87 69 -68 98 -35 '
        'C111 -16 88 4 72 -14 Q62 -24 47 -30 '
        'Q61 -22 67 -8 C77 14 48 27 36 8 '
        'Q29 -2 14 -11 Q24 -3 26 3 C34 23 6 36 -7 18 '
        'Q-23 -1 -54 -11 Q-68 12 -90 26 L-104 32Z',
        'M-136 -24 Q-84 -45 -65 -56 C-18 -81 57 -68 54 2 '
        'C53 24 28 31 21 10 Q20 6 19 3 '
        'Q20 9 18 15 C11 39 -16 39 -19 15 '
        'Q-19 9 -20 7 Q-19 15 -24 21 C-39 33 -58 20 -56 6 '
        'Q-54 -4 -54 -14 Q-68 12 -90 26 L-104 32Z')
    sombra = curva(
        'M-17 1 Q12 24 26 1 Q26 -3 24 -10 Q52 11 66 -10 Q90 1 104 -31 L111 36 H-34Z',
        'M-61 -2 Q-39 17 -20 5 Q6 21 20 -1 Q36 10 54 -5 Q58 -11 60 -27 L76 52 H-68Z')
    frente = path(dedos,'url(#guante)')+cut('puntaDedos',path(dedos),path(sombra,'#ded6f5'))+line(dedos,7.4)
    frente += line(curva('M47 -30 Q40 -34 33 -36 M14 -11 Q1 -20 -6 -21',
                         'M19 3 Q18 -12 12 -22 M-20 7 Q-20 -7 -28 -18'),6.6)

    # Pulgar opuesto, apoyado por delante del índice al terminar de apretar.
    retraso = t - .42*t*(1-t)
    pulgar = curva('M-103 31 Q-70 12 -58 38 C-44 66 -13 52 -21 28 Q-28 4 -54 -11',
                   'M-103 31 Q-73 16 -40 7 C-15 -4 -26 -35 -49 -32 Q-61 -30 -72 -24',retraso)
    base = pulgar+' L-123 -9Z'
    frente += path(base,'#fffefe')
    frente += cut('sombraPulgar',path(base),path(curva(
        'M-99 18 Q-64 0 -47 26 Q-34 46 -17 22 L-10 65 H-101Z',
        'M-100 16 Q-73 5 -42 -6 Q-25 -14 -31 -27 L-14 40 H-101Z',retraso),'#ddd4f4'))
    frente += line(pulgar,7.4)
    return detras, frente
