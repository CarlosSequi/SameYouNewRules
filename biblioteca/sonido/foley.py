"""04 · Dos pistas independientes de 31 s. Ejecutar con Python 3 + NumPy.

Sonidos y música originales, sintetizados aquí a partir de osciladores y ruido.
Sin muestras, grabaciones, bibliotecas de audio ni voces. Posiciones en fotogramas
de montaje a 24 fps. F1 es la primera muestra del WAV, F25 empieza en 1,000 s.
"""
from pathlib import Path
import wave
import numpy as np

SALIDA = Path("cache/04")
HZ, FPS, DURACION = 48_000, 24, 31
N = HZ * DURACION
AMBIENTE = -43.0   # dBFS RMS
MUSICA = -30.8     # dBFS RMS durante el primer motivo
GOLPE = -10.8      # dBFS de pico antes de panoramizar
RETORNOS = [(169, False, -.32), (481, False, -.24), (529, True, -.05)]
TAU = np.pi * 2


def tiempo(seg):
    return np.arange(round(seg * HZ)) / HZ


def nivel(db):
    return 10 ** (db / 20)


def rms(x):
    return np.sqrt(np.mean(x*x))


def nota(midi):
    return 440 * 2 ** ((midi-69)/12)


def banda(t, minimo, maximo):
    """Ruido coloreado con caídas suaves a ambos lados."""
    f = np.fft.rfftfreq(len(t), 1 / HZ)
    filtro = np.exp(-(f/maximo)**4 - (minimo/(f+1))**4)
    ruido = np.fft.irfft(filtro * np.fft.rfft(azar.standard_normal(len(t))), n=len(t))
    return ruido / rms(ruido)


def onda(hz):
    return np.sin((TAU/HZ) * np.cumsum(hz))


def campana(t, centro, radio):
    return np.exp(-((t-centro)/radio)**2)


def modos(t, base, parciales):
    # Cada modo tiene frecuencia relativa, amplitud y tiempo de amortiguación.
    return sum(a*np.sin(TAU*f*base*t) * np.exp(-t/d) for f,a,d in parciales)


def colocar(pista, frame, forma, pico, pan=0):
    inicio = round((frame-1) * HZ / FPS)
    n = len(forma)
    assert inicio >= 0 and inicio+n <= N, (frame, n)
    borde = np.ones(n)
    borde[:30] = np.linspace(0, 1, 30)
    borde[-240:] = np.linspace(1, 0, 240)
    y = borde * forma
    y *= nivel(pico) / np.max(np.abs(y))
    # Panorámica suave. Los dos canales conservan la misma polaridad en mono.
    ang = (1 + np.asarray(pan)) * np.pi/4
    pista[inicio:inicio+n, 0] += y*np.cos(ang)
    pista[inicio:inicio+n, 1] += y*np.sin(ang)


def sala(pista):
    # Reflexiones desiguales del vestíbulo. Conservar el ataque de cada apoyo.
    y = pista.copy()
    for ms, izq, der in [(14,.12,.02),(19,.03,.13),(28,-.06,.08),(36,.09,-.03),
                         (52,.04,.07),(71,.05,.01),(87,-.02,.04),(115,.024,-.02),
                         (152,.011,.02),(191,.016,.01),(247,.01,-.01)]:
        k = ms * 48
        y[k:] += pista[:-k, ::-1] * (izq, der)
    return y


def estacion():
    t = tiempo(DURACION)
    # Tránsito grave detrás de un cristal y aire distante. Dejar sitio al final.
    fondo = .48*banda(t, 68, 280) + .27*banda(t, 270, 950) + .09*banda(t, 780, 3000)
    paso = .87*campana(t, 3.5, 2.4) + .59*campana(t, 14.8, 3.1)
    rodar = .67*banda(t, 55, 144) + .22*banda(t, 340, 620)
    motor = onda(155 - 11*np.tanh(t-3.5) + 1.8*np.sin(2*t))
    fondo += paso * (rodar + .29*motor + .07*onda(498-15*np.tanh(t-3.5)))
    lado = .31*banda(t, 116, 500) + .17*banda(t, 480, 1860)
    aire = np.column_stack((fondo + lado, fondo - lado))
    exp = np.interp(t, [0,.16,18.9,22.9,26.4,28.5,29.3,30.6,31],[0,1,1,.64,.92,.92,.46,.46,0])
    return aire * exp[:,None] * (nivel(AMBIENTE) / rms(aire))


def frotar(f, dur, db, pan, tela=1):
    t = tiempo(dur / FPS)
    s = .29*banda(t, 660*tela, 3200*tela) + banda(t, 155*tela, 720*tela)
    poner(f, s * (campana(t, .44*t[-1], .23*t[-1]) + .24*campana(t, .72*t[-1], .13*t[-1])), db, pan)


def pie(f, db, pan, tono):
    t = tiempo(.18)
    suela = onda(tono*(101+85*np.exp(-t/.016))) * np.exp(-t/.042)
    taco = banda(t, 265, 1090) * np.exp(-t/.019)
    roce = banda(t, 1300, 4900) * (campana(t,.056,.02) + .65*np.exp(-t/.012))
    poner(f, suela + .57*taco + .147*roce, db, pan)
    frotar(f-2.7, 4, db-11, pan, 1.2)


def carrera():
    for i, f in enumerate([5,12,19,26,33,40,47,54,62]):
        pie(f, -22+i*.83, -.46+.053*i, [1.01,1.14][i%2] * azar.uniform(.96,1.04))
    # Frenada elástica, con una interrupción al cambiar el peso de pie.
    t = tiempo(.28)
    tono = 725+280*np.sin(11*t) + 17*np.sin(178*t)
    goma = onda(tono) + .26*onda(tono*2.013) + .18*banda(t,900,3200)
    poner(62, goma*(campana(t,.07,.040)+.56*campana(t,.173,.027)), -23.6, -.09)
    frotar(62, 7, -21, -.11, 1.58)
    frotar(105, 13, -27, -.16)
    frotar(122, 22, -25, -.04, .81)
    frotar(147, 11, -25, .1)
    frotar(182, 8, -29, -.17, 1.4)
    frotar(195, 10, -26, -.21)
    for i, f in enumerate([199, 210, 221]):
        pie(f, -18-i*1.6, -.18-i*.09, 1.01+.13*(i%2))
    for f, db, pan, tono in [(335,-26,-.38,.98),(352,-24,-.26,1.09),(373,-22,-.16,.94)]:
        pie(f, db, pan, tono)
    frotar(449, 19, -25, -.13, .86)
    frotar(484, 10, -27, .08, 1.25)
    frotar(510, 11, -30, .1)


def maletin(f, pan, mano=False):
    t = tiempo(.36)
    masa = modos(t, 117 if mano else 99, [(1,.94,.085),(1.6,.6,.047),(2.7,.67,.042),(4.78,.31,.028)])
    seco = banda(t, 290, 2000 if mano else 3100) * np.exp(-t/.014)
    poner(f, masa + .62*seco, GOLPE + (0 if mano else -2), pan)
    # El cierre vibra un instante después de recibir la carga.
    for demora, db in [(.64,-23), (1.72,-28)]:
        metal = modos(t, 925+37*demora, [(1,1,.022),(2.4,.62,.016),(3.1,.38,.032)])
        poner(f+demora, metal+.68*banda(t, 1350, 5600)*np.exp(-t/.009), db, pan)


def cristal(f, midi, db, pan, dur=.49):
    t = tiempo(dur)
    x = modos(t, nota(midi), [(1,1,.133),(1.003,.49,.11),(2.013,.29,.052),(3.07,.15,.035)])
    poner(f, x*(1-np.exp(-t/.003)), db, pan)


def timbre(f, db, pan, libre=False):
    t = tiempo(1.59 if libre else .33)
    # Badajo, modos inarmónicos y ligero batimiento del metal al quedar libre.
    bronce = modos(t, nota(86), [(1,1,.51),(1.0027,.31,.55),(1.82,.33,.28),
                               (2.78,.18,.15),(3.98,.14,.08),(5.27,.05,.055)])
    poner(f, bronce*(1-np.exp(-t/.0015)) * (1 if libre else np.exp(-t/.063)), db, pan)
    poner(f, modos(t, 313, [(1,1,.022),(2.4,.76,.019)]) +
          .58*banda(t, 720, 3400)*np.exp(-t/.012), db-2 if libre else db+3, pan)


def retorno(suelta, es_timbre, destino):
    # Tres marcas a segundos exactos. F529 comparte dos notas distintas.
    fin = suelta + 3*FPS
    origen = .32 if es_timbre else .1
    for i, midi in enumerate([86,89,93] if es_timbre else [77,81,84]):
        cristal(suelta+i*FPS, midi, -28 + i*1.35 - es_timbre, origen)
    t = tiempo(11/FPS)
    x = t / (11/FPS)
    a = (1.36 if es_timbre else 1)
    tono = a*(248+729*x**2+60*np.sin(np.pi*x))
    soplo = banda(t, 155, 630)*(1-x) + .66*banda(t, 570, 2600)*x
    brillo = .72*onda(tono) + .31*onda(tono*2.01)
    succion = (brillo + soplo)*x**1.7 * np.minimum(1, (1-x)*15)
    poner(fin-11, succion, -16.7, origen+(destino-origen)*x)
    if es_timbre:
        timbre(fin, -17.8, destino)
    else:
        maletin(fin, destino, mano=True)
    for i, midi in enumerate([89,93,98] if es_timbre else [81,84,89]):
        cristal(fin+.94+i*1.09, midi, -19.7-i*1.8, destino+.07*i)


def poner(*args):
    colocar(fx, *args)


def musica():
    m = np.zeros_like(fx)
    # Dos gestos de pizzicato sobre los apoyos. La respuesta se corta antes del vuelo.
    def pizz(f, midi, db, pan, largo):
        t = tiempo(.69)
        hz = nota(midi)
        pitch = hz*(1+.024*np.exp(-t/.023))
        cuerda = sum(np.sin(np.pi*k*.29)/k**.79 * onda(pitch*k*(1+.00017*k*k)) *
                     np.exp(-t*(1+.25*k)/largo) for k in range(1,9))
        dedo = .09*banda(t, 720, 3900)*np.exp(-t/.012)
        colocar(m, f, (cuerda+dedo)*(1-np.exp(-t/.0026)), db, pan)

    for f, bajo in [(5,41),(19,48),(33,45),(47,50),(54,48),(62,41),(182,41),(199,45),(211,48)]:
        pizz(f, bajo, -17, -.08, .206)
    for f, acorde in [(12,[57,64,67]), (26,[60,64,69]), (40,[60,65,69]), (51,[62,65,70]),
                      (62,[57,60,67]), (191,[57,62,65]), (204,[60,64,67]), (216,[57,64,69])]:
        for i, midi in enumerate(acorde):
            pizz(f+i*.17, midi, -23.5+i*.62, (i-1)*.23, .113)
    for f, midi in [(5,69),(15,72),(19,74),(30,72),(33,77),(47,76),(54,74),(62,72),
                    (182,65),(189,69),(199,72),(211,74),(216,76)]:
        pizz(f, midi, -20.5, .15, .175)
    m = sala(m)
    return m * (nivel(MUSICA)/rms(m[:3*HZ]))


def grabar(nombre, pista):
    pista[-2400:] *= np.linspace(1,0,2400)[:,None]
    pico = np.max(np.abs(pista))
    assert pico < 1 and pista.shape == (N,2)
    print(f"{nombre} · {20*np.log10(pico):.1f} dBFS pico · {20*np.log10(rms(pista)):.1f} dBFS RMS")
    with wave.open(str(SALIDA / (nombre+".wav")), "wb") as w:
        w.setparams((2,2,HZ,N,"NONE",""))
        w.writeframes(np.rint(pista * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    SALIDA.mkdir(exist_ok=True)
    SALIDA.mkdir(exist_ok=True, parents=True)
    azar = np.random.default_rng(403)
    fx = np.zeros((N,2))
    carrera()
    for frame in [157,471]:
        maletin(frame,.10)
    timbre(493,-25,.32)
    timbre(523,-22,.32)
    for evento in RETORNOS:
        retorno(*evento)
    timbre(706,-15,-.05, libre=True)
    grabar("efectos", estacion()+sala(fx))
    grabar("musica", musica())
