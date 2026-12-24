"""One Little Star · Intervenciones en 24 fps.

El último fotograma de cada frase incluye el margen para soltar la voz.
Los archivos de referencia se conservan completos, con silencio desde F001.
"""
H, P = 'hermana', 'protagonista'
TIMBRES_PROVISIONALES = {H: 'af_heart', P: 'am_puck'}

# Entrada, salida, personaje y texto.
REPLICAS = (
    (150, 176, H, "Can you hear me?"),
    (181, 217, H, "I can't see the pier!"),
    (533, 554, P, "Everybody!"),
    (557, 581, P, "Clap with me!"),
    (889, 918, H, "I see you!"),
)
