"""Apoyos, trayectoria y entrada y salida de la mano en el ejemplo del mostrador."""
from biblioteca.movimiento.acciones import V, curva, mezcla_fk, paso

A=V(1.283,.048,.88)
B=V(1.838,.048,.88)

def carga(f,altura=.320):
    # La carcasa descansa hasta que los dedos se cierran. Retardo en el arranque.
    x=curva(f,[(104,0),(111,-.024),(118,-.018),(126,.145),(136,.419),(141,.442),
             (150,.563),(155,.555),(159,.555)]) if 106<f<155 else (0 if f<=106 else .555)
    x*=paso(f,106,111) if f<111 else 1
    z=curva(f,[(106,0),(109,.027),(115,.159),(119,.14),(126,.113),(132,.149),(137,.117),
               (144,.146),(150,.137),(154,.109),(158,.027),(159,0)])
    # El apoyo inmóvil fija los extremos del traslado.
    p=A+V(x,0,z) if 106<f<159 else (A.copy() if f<=106 else B.copy())
    return p,p+V(0,0,altura)

def preparar_mano(f,sh,e,w):
    # Arcos libres entre la frenada y la extensión. Primero sale el antebrazo,
    # después el hombro acompaña. En la retirada la gravedad guía la mano.
    if 56<f<65:
        superior=curva(f,[(56,V(-58,-17,-188)),(58,V(-151,-32,-123)),(60,V(-99,3,-170)),
            (62,V(8,7,-197)),(65,V(108,-21,-165))])
        inferior=curva(f,[(56,V(185,55,-104)),(58,V(106,-167,-113)),(60,V(175,-87,-106)),
            (62,V(191,-32,-110)),(65,V(202,-39,-86))])
        peso=paso(f,56,58)*(1-paso(f,62,65))
    elif 66<f<88:
        superior=curva(f,[(66,V(70,-24,-180)),(70,V(26,-42,-194)),
            (74,V(9,-55,-190)),(77,V(-10,-98,-170)),(79,V(-6,-141,-138)),
            (81,V(46,-169,-91)),(83,V(85,-179,-9)),(86,V(144,-126,54))])
        inferior=curva(f,[(66,V(164,-30,-132)),(70,V(73,-34,-210)),
            (73,V(89,-63,-195)),(75,V(136,-115,-133)),(77,V(154,-161,-1)),
            (79,V(122,-129,133)),(81,V(98,-31,198)),(83,V(112,29,190)),(86,V(130,108,140))])
        peso=paso(f,66,70)*(1-paso(f,83,88))
    elif 171<f<188:
        superior=curva(f,[(171,V(152,-63,109)),(173,V(85,-167,62)),(174,V(46,-192,2)),
            (175,V(18,-182,-73)),(177,V(-7,-118,-160)),(179,V(10,-95,-175)),
            (183,V(13,-46,-190)),(188,V(7,-7,-198))])
        inferior=curva(f,[(171,V(116,148,120)),(173,V(92,105,174)),(174,V(82,60,198)),
            (175,V(75,12,209)),(176,V(92,-80,184)),(177,V(123,-137,121)),
            (178,V(157,-156,9)),(180,V(127,-80,-163)),
            (183,V(20,-19,-219)),(188,V(60,-10,-210))])
        peso=paso(f,171,173)*(1-paso(f,183,188))
    else:return e,w
    return mezcla_fk(sh,e,w,superior,inferior,peso)
