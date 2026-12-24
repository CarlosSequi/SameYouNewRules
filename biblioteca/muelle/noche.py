"""Luz de noche y mar. El cielo se calcula a partir de la dirección de cada rayo."""
from .arte import *
from random import Random
from math import exp
def foco(nombre,pos,tono,energia,radio,dirigir=None,clase='POINT'):
    l=bpy.data.lights.new(nombre,clase)
    l.color=rgb(tono);l.energy=energia
    if clase=='AREA':l.shape='DISK';l.size=radio
    elif clase=='SUN':l.angle=radio
    else:l.shadow_soft_size=radio
    ob=obj(nombre,l,pos)
    if dirigir is not None:ob.rotation_euler=(Vector(dirigir)-ob.location).to_track_quat('-Z','Y').to_euler()
    return ob

def paisaje(s):
    mundo=bpy.data.worlds.new('Hora azul')
    s.world=mundo;mundo.use_nodes=True
    nd=mundo.node_tree.nodes;con=mundo.node_tree.links.new
    def conectar(a,sa,b,sb):con(a.outputs[sa],b.inputs[sb])
    fondo=nd.get('Background')
    textura=nd.new('ShaderNodeTexCoord')
    xyz=nd.new('ShaderNodeSeparateXYZ')
    rampa=nd.new('ShaderNodeValToRGB')
    m=nd.new('ShaderNodeMath');m.operation='MULTIPLY';m.inputs[1].default_value=-1.38
    grad=rampa.color_ramp
    grad.elements.remove(grad.elements[1])
    grad.elements[0].color=(*rgb('#75dee9'),1)
    for k,color in [(.22,'#4196d2'),(.46,'#2952a3'),(.7,'#191c65'),(.98,'#0e1035')]:
        grad.elements.new(k).color=(*rgb(color),1.)
    conectar(textura,'Normal',xyz,0);conectar(xyz,'Z',m,0);conectar(m,0,rampa,0)
    conectar(rampa,0,fondo,0)
    fondo.inputs[1].default_value=.235
    rng=Random(1391)
    luna=mat('Nácar lunar','#fffbcd',2.4)
    bola('Luna llena',(23,63,20),(4.1,)*3,luna,56)
    puntos=[mat('Firmamento '+str(i),c,brillo) for i,(c,brillo) in enumerate([('#c5dbff',1.8),('#68d8f8',.85),('#fff0d5',3)])]
    for i in range(310):
        bola('Estrella polar' if i==0 else 'Cielo', (rng.uniform(-89,89),rng.uniform(75,109),rng.uniform(18,57)),(rng.uniform(.018,.11),)*3,rng.choice(puntos),6)
    # Agua real con malla de olas breves y reflejos locales de los ventanales.
    oceano=mat('Agua de la bahía','#075173',.08,.42,.25)
    aristas=mat('Ola • luz perdida','#51bdda',.49,.12,.43)
    reflejos=mat('Ola • oro','#ffbc65',1.25)
    def ola(x,y):return -.82+.024*sin(y*5.2+x*1.29)+.041*sin(y*2.35-x*.45)+.012*cos(x*2.99-y*11)
    u=170;v=208
    vertices=[(x/2-42.5,y*.2-17,ola(x/2-42.5,y*.2-17)) for y in range(v) for x in range(u)]
    caras=[(j,j+1,j+1+u,j+u) for j in range((v-1)*u) if j%u!=u-1]
    obj('Agua ondulada',malla('Mar',vertices,caras,oceano,True))
    for j in range(560):
        x=rng.uniform(-22,22);y=rng.uniform(-4,20)
        if abs(x)<2.78 and y<13:continue
        color=reflejos if (y>7 and abs(sin(x*1.6))<.42) else aristas
        r=rng.uniform(.09,.48)
        bola('Reflejo de agua',(x,y,ola(x,y)+.016),(r,.026,.008),color,6)
    # Clave azul y fuentes cálidas situadas en las carcasas.
    foco('Luz de luna',(-7,-3,9),'#84a8ff',1.18,.19,(0,1.3,1),'SUN')
    foco('Rebote del mar',(4,-4,6),'#7e94ff',135,6,(0,3,1),'AREA')
    foco('Contraluz',(0,8,7),'#79c6ff',266,4,(0,1,1),'AREA')
    foco('Interior de la radio',(0,13.13,1.98),'#ffb05b',127,.7)
    foco('Umbral',(0,11.38,2.52),'#ffb070',52,.38)
    for i in (-1,1):
        for y in (1.35,6.25,11.15):
            foco('Farol',(2.18*i,y,1.34),'#ffad46',30,.31)
            foco('Rebote del farol',(2.25*i,y-.05,.55),'#ff8743',11,.37).data.use_shadow=False
    # Los fondos lejanos reciben la misma neblina fría.
    for ma in bpy.data.materials:
        if ma.use_nodes and ma.node_tree.nodes.get('Principled BSDF'):
            pr=ma.node_tree.nodes['Principled BSDF']
            if 'Estación' in ma.name:pr.inputs['Emission Strength'].default_value*=.48
            if 'luz' in ma.name:pr.inputs['Emission Strength'].default_value*=.65
            if not ('Estación' in ma.name or 'Muelle' in ma.name or 'Nácar' in ma.name or 'Firmamento' in ma.name):
                pr.inputs['Emission Strength'].default_value*=.55
        if ma.name.startswith(('Costa','Aldea','Puerto','Faro')):
            pr=ma.node_tree.nodes.get('Principled BSDF') if ma.use_nodes else None
            if pr and pr.inputs['Emission Strength'].default_value==0:
                pr.inputs['Emission Color'].default_value=(.013,.029,.108,1)
                pr.inputs['Emission Strength'].default_value=.7
