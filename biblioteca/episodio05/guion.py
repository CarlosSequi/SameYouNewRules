"""One Little Star • Guion de grabación. Entradas y salidas a 24 fps desde F001."""
from biblioteca.personajes05.guion import REPLICAS, TIMBRES_PROVISIONALES

N = 'narrador'
VOCES_PROVISIONALES = {**TIMBRES_PROVISIONALES, N: 'bm_george'}
TOMAS = sorted((
    (5, 60, N, "Every time you clap, you make a star."),
    (70, 111, N, "It only lasts a second."),
    (223, 251, N, "That's your sister."),
    (255, 305, N, "And the lighthouse just went out."),
    (316, 370, N, "She's heading straight for the rocks."),
    (446, 510, N, "She can't see one little star from way out there."),
    *REPLICAS,
))

PLANOS = {
    1: 'La regla', 132: 'El piloto de la radio', 160: 'La llamada', 221: 'La carrera',
    310: 'El arrecife', 374: 'Tres intentos', 448: 'La distancia', 511: 'La idea',
    582: 'Aplaudid', 620: 'Respuesta', 672: 'Un faro', 765: 'Por la proa',
    818: 'El volante', 850: 'La maniobra', 889: 'Os veo', 926: 'Vuelta a casa',
    996: 'La última estrella',
}
TOTAL = 1056
