"""Interior de la caseta. F001–159 en coordenadas de episodio a 24 fps."""
from .dibujos import BASE,TOMAS,CACHE as PREVIAS
from math import sin,cos,tau,pi,atan2
from random import Random
import time,sys
from biblioteca.personajes05.figuras import heroe,g,ac
from biblioteca.identidad.dibujo import render
CASA=BASE/'cabina'
CEL=CASA/'celdas'
CACHE=PREVIAS/'cabina'
RANGO=range(1,160)
U=1.67/1118.
X=-.308
def imprimir():
    CEL.mkdir(parents=True,exist_ok=True)
    for f in RANGO:
        d=heroe(f)[0]
        (CEL/f'SYNR_{f:04d}.png').write_bytes(render(g(d,0,-818),(-384,-1210,768,1320),2.02))
if __name__=='__main__' and 'celdas' in sys.argv:
    imprimir()
    sys.exit(0)
from biblioteca.muelle.arte import *
from biblioteca.muelle.actores import material_celda,paso,claves
from biblioteca.muelle.noche import foco
from biblioteca.muelle.pueblo import _faro
from biblioteca.muelle.toma import grupo
from biblioteca.muelle.luz import estrella,key

VIVO='#ffa64d'

def paleta():
    global roble,laton,hierro,crema,azul,verde,rubi,oscuro,led,teca,negro,ambar,fuelle,oro
    roble=mat('Armario • nogal','#995342')
    teca=mat('Barniz • teca','#d68b55',0,.02,.36)
    laton=mat('Guardacanto • latón viejo','#e9a458',.06,.54,.31)
    oro=mat('Herrajes • cobre claro','#ffc977',.095,.43,.27)
    oscuro=mat('Calafateado','#422441')
    hierro=mat('Hierro al pavón','#283450',0,.23,.35)
    crema=mat('Esmalte marfil','#ffeac6',.08,0,.32)
    azul=mat('Cerezo pintado • azul noche','#18546b')
    verde=mat('Agua de la estación','#24878b',.025,.06,.37)
    rubi=mat('Lacado de la estación','#c73542',.06,.12,.27)
    negro=mat('Caucho','#201c31',0,.12,.35)
    led=mat('Luz de dial','#6deadf',1.8)
    ambar=mat('Luz de lectura','#ffcf7e',3.65)
    fuelle=mat('Radioteléfono • baquelita','#184662',.08,.14,.29)

def panel():
    # Ventanal con jambas, umbral y paneles pintados.
    caja('Exterior del zócalo',(0,.829,.403),(7,.19,.81),azul)
    for i in range(-12,13):
        caja('Machiembrado',(i*.204,.72,.42),(.201,.165,.81),verde if i%4 else azul,.009)
        for z,h in [(2.22,.655),(.811,.104)]:
            caja('Machiembrado',(i*.204,.72,z),(.201,.165,h),verde,.009)
    for signo in (-1,1):
        for i in range(8):
            caja('Costado',(signo*2.15,.737,.71+.184*i),(1.49,.18,.181),roble if i%2 else teca,.014)
    for x in (-1.409,-.943,.271,1.399):
        w=.088 if abs(x)>1 else .043
        caja('Jamba',(x,.72,1.4),(w+.042,.167,1.114),hierro,.019)
        caja('Junquillo',(x,.624,1.4),(w,.068,1.117),teca,.012)
        caja('Perfil',(x,.591,1.4),(.017,.017,1.08),laton,.005)
    for z in (.845,1.952):
        caja('Dintel',(0,.666,z),(3.10,.202,.125),hierro,.012)
        caja('Guarnición',(0,.54,z),(3.15,.082,.08),roble,.017)
        caja('Pletina',(0,.495,z+.02),(3.11,.02,.012),oro,.004)
        for i in range(-8,9):
            bola('Tachuela',(i*.183,.493,z-.007),(.013,.007,.013),laton)
    caja('Alféizar',(0,.51,.899),(3.18,.297,.044),teca,.015)
    # Tablero y gavetas de la estación.
    caja('Arcón náutico',(0,-.685,.23),(3.82,.572,.544),azul,.034)
    for i in range(-3,4):
        x=i*.51
        caja('Gaveta',(x,-.968,.374),(.501,.057,.238),roble,.017)
        caja('Frente de gaveta',(x,-1.002,.374),(.465,.023,.20),teca,.015)
        caja('Tirador',(x,-1.043,.416),(.227,.09,.062),laton,.019)
    caja('Canto de teca',(0,-.677,.507),(3.91,.713,.067),roble,.016)
    caja('Ribete del escritorio',(0,-1.035,.518),(3.875,.01,.014),laton,.003)
    for i in range(4):
        caja('Encimera',(0,-.945+i*.181,.552),(3.93,.18,.037),teca,.006)
    r=Random(81)
    for i in range(84):
        x=r.uniform(-1.3,1.3)
        y=r.uniform(-.998,-.352)
        bola('Veta',(x,y,.57052),(r.uniform(.015,.178),.00084,.00011),roble,7)

def lampara():
    x,y,z=-1.071,.202,1.496
    def cuerpo(r1,r2,z0,z1,ma):
        cilindro('Suspensión',(x,y,z+z0),(x,y,z+z1),r1,ma,40,r2)
    cuerpo(.012,.012,.16,.795,negro)
    cuerpo(.062,.045,.093,.198,laton)
    cuerpo(.17,.067,.012,.124,verde)
    cuerpo(.17,.17,0,.014,laton)
    cuerpo(.15,.16,-.007,.001,ambar)
    cuerpo(.074,.076,-.155,.054,ambar)
    bola('Bombilla',(x,y,z-.143),(.074,.074,.057),ambar,32)
    for dz,ra in [(.15,.056),(.112,.075),(.036,.16),(-.012,.17),(-.153,.097),(-.211,.064)]:
        aro('Borde',(x,y,z+dz),ra,.008,laton if dz>-.01 else hierro)
    for j in range(8):
        a=tau*j/8
        tubo('Protector',[(x+r*cos(a),y+r*sin(a),z+h) for r,h in [(.12,0),(.096,-.153),(.064,-.208),(.004,-.211)]],.0048,hierro)
    foco('Luz miel',(x,y,z-.147),'#ffb354',33,.176).data.use_shadow=False
    foco('Luz de lectura',(x,y-.16,1.249),'#ffab56',12,.21)
    # Esmalte, carta y taza del operador.
    x,y=-.826,-.624
    for j,(z,t,m) in enumerate(((.575,.107,crema),(.681,.022,rubi),(.702,.036,crema))):
        cilindro('Taza',(x,y,z),(x,y,z+t),.078+j*.0024,m,44,.080+j*.0024)
    aro('Asa',(x-.08,y,.657),.057,.011,crema,(pi/2,0,0))
    aro('Filete',(x,y,.742),.083,.005,hierro,n=48)
    cilindro('Café',(x,y,.738),(x,y,.743),.078,oscuro,48)
    # Cuaderno de bitácora junto al borde.
    for z,w,h,ma in [(.577,.305,.009,rubi),(.593,.291,.027,crema),(.611,.309,.01,verde)]:
        caja('Bitácora',(-.663,-.837,z),(w,.198,h),ma,.004,(0,0,.156))
    caja('Lomo',(-.806,-.858,.594),(.02,.197,.046),verde,.006,(0,0,.156))
    caja('Cinta',(-.552,-.82,.62),(.013,.198,.005),oro,.002,(0,0,.156))

def radiotel():
    # Receptor y micrófono unidos por un cable helicoidal.
    x,y,z=.543,-.594,.716
    def cajaR(n,dx,dy,dz,w,l,h,m,b=.003):
        return caja(n,(x+dx,y+dy,z+dz),(w,l,h),m,b)
    def boton(n,dx,dz,dy,ra,ancho,m):
        return cilindro(n,(x+dx,y-dy,z+dz),(x+dx,y-dy-ancho,z+dz),ra,m,40)
    for i in (-1,1):
        cajaR('Silentbloc',.201*i,0,-.135,.059,.172,.022,negro,.006)
    cajaR('Receptor • cuerpo',0,0,0,.527,.239,.252,verde,.038)
    cajaR('Filete',0,-.099,0,.511,.054,.235,laton,.018)
    cajaR('Receptor • panel',0,-.116,0,.494,.036,.217,fuelle,.015)
    for i in (-1,1):
        cajaR('Asa del receptor',.125*i,.025,.166,.019,.027,.093,laton,.008)
        cajaR('Pata del asa',.125*i,.025,.128,.041,.046,.017,laton)
        for k in (-1,1):
            boton('Tornillo',i*.223,.084*k,.133,.006,.003,oro)
    cajaR('Empuñadura',0,.025,.207,.269,.031,.027,negro,.011)
    cajaR('Puntero',.116,-.143,.047,.162,.024,.059,hierro,.01)
    cajaR('Dial de sintonía',.116,-.156,.047,.149,.01,.041,led)
    for i in range(23):
        cajaR('Escala',.048+.0062*i,-.162,.054,.00153,.001,.017 if i%5==1 else .009,azul,0)
    cajaR('Aguja',.119,-.164,.047,.004,.002,.033,rubi)
    for dx,r in ((.054,.031),(.164,.041)):
        for dy,w,prof,m in [(.134,r+.006,.009,laton),(.143,r,.028,hierro),(.171,r*.82,.006,crema)]:
            boton('Mando',dx,-.045,dy,w,prof,m)
        cajaR('Muesca',dx,-.178,-.045+r*.51,.003,.003,r*.68,roble,0)
    cajaR('Guarnición de altavoz',-.072,-.135,.002,.111,.008,.155,azul,.004)
    for i in range(8):
        cajaR('Lama de rejilla',-.072,-.14,-.061+i*.018,.101,.012,.0095,negro,.004)
    for dx,r in ((.054,.031),(.164,.041)):
        for i in range(20):
            q=tau*i/20
            cilindro('Estrías',(x+dx+r*cos(q),y-.143,z-.045+r*sin(q)),
                     (x+dx+r*cos(q),y-.17,z-.045+r*sin(q)),.0016,fuelle,6)
        for i in range(17):
            q=.685*pi*(i-8)/8
            r0=r+.010
            r1=r0+(.006 if i%4==0 else .003)
            cilindro('Graduación',(x+dx+r0*sin(q),y-.1346,z-.045+r0*cos(q)),
                     (x+dx+r1*sin(q),y-.1346,z-.045+r1*cos(q)),.00088,oro,6)
        aro('Bisel del mando',(x+dx,y-.176,z-.045),r*.81,.00168,oro,(pi/2,0,0),48)
    # Micrófono y cable.
    for dz,dy,w,h,m in [(0,.143,.091,.156,laton),(0,.171,.103,.179,negro),(.026,.191,.098,.098,fuelle)]:
        cajaR('Micrófono',-.186,-dy,dz,w,.047,h,m,.019)
    for i in range(5):cajaR('Rejilla de voz',-.186,-.215,.005+i*.011,.068,.005,.004,negro,.002)
    cajaR('Hablar',-.24,-.18,.024,.01,.028,.043,rubi)
    boton('Insignia',-.186,-.045,.196,.025,.004,laton)
    boton('Fondo de insignia',-.186,-.045,.199,.0218,.004,azul)
    for j in range(3):
        q=(-.49,0,.49)[j]
        cilindro('Icono de la emisora',(x-.186+.0064*sin(q),y-.205,z-.052),
                 (x-.186+(.014 if j==1 else .018)*sin(q),y-.205,z-.052+(.020 if j==1 else .014)*cos(q)),.0017,crema,8)
    boton('Conector',-.186,-.077,.158,.016,.034,negro)
    boton('Boca',-.076,-.09,.136,.013,.028,oro)
    cable=[]
    for i in range(352):
        t=i/351
        h=sin(t*pi)
        q=t*tau*19
        cable.append((x-.186+.11*t+.014*cos(q)*h,y-.18-.107*h+.015*t,z-.084-.046*h+.014*sin(q)*h))
    tubo('Cable de voz',cable,.0054,negro)
    cilindro('Base de antena',(x+.212,y+.042,z+.119),(x+.212,y+.042,z+.162),.019,laton,24)
    cilindro('Antena',(x+.212,y+.042,z+.157),(x+.284,y+.042,z+.408),.006,hierro,16,.0036)
    bola('Antena',(x+.284,y+.042,z+.408),.009,laton)
    testigo=mat('Testigo de señal','#ff4719',0)
    boton('Portapiloto',.007,.054,.132,.022,.009,oro)
    boton('Piloto',.007,.054,.141,.017,.007,testigo)
    luz=foco('Pulso de señal',(x+.008,y-.173,z+.054),'#ff5124',0,.052)
    luz.data.use_shadow=False
    p=testigo.node_tree.nodes['Principled BSDF']
    p.inputs['Emission Color'].default_value=(*rgb('#ff5f15'),1.)
    for f in [1,*range(125,160)]:
        v=paso(f,125,130)*(.013+.987*(.5+.5*cos((f-132)*.72))**2)
        if f>=150:v=.47+.419*sin(f*.97)
        p.inputs['Emission Strength'].default_value=10*v
        p.inputs['Emission Strength'].keyframe_insert(data_path='default_value',frame=f)
        luz.data.energy=.285*v;luz.data.keyframe_insert(data_path='energy',frame=f)

def lluvia():
    # Lámina de agua fuera de la ventana con trazas animadas a dos distancias.
    rnd=Random(76)
    for k,color in enumerate(['#4e8fb3','#3d819e']):
        linea=mat('Gotas '+str(k),color,.57)
        v=[];caras=[]
        for i in range(63):
            x=rnd.uniform(-2,3);z=rnd.uniform(0,2.4);y=rnd.uniform(.92+k,1.8+1.6*k)
            longitud=rnd.uniform(.017,.072)
            for j in range(2):
                centro=Vector((x+.48*j,y,z+2.4*j))
                u=Vector((.002,0,0));w=Vector((0,.002,0))
                a=len(v)
                v.extend([centro+p for p in (u,w,-u,-w,Vector((.2*longitud,0,longitud)))])
                caras.extend((a+j,a+(j+1)%4,a+4) for j in range(4))
        agua=obj('Lluvia fina',malla('Gotas',v,caras,linea))
        for f in RANGO:
            fase=(f/(28-6*k))%1
            agua.location=(-.48*fase,0,-2.4*fase)
            agua.keyframe_insert(data_path='location',frame=f)

def exterior(s):
    mundo=bpy.data.worlds.new('Hora azul')
    s.world=mundo;mundo.use_nodes=True
    nd=mundo.node_tree.nodes;con=mundo.node_tree.links.new
    fondo=nd.get('Background')
    textura=nd.new('ShaderNodeTexCoord');xyz=nd.new('ShaderNodeSeparateXYZ')
    rampa=nd.new('ShaderNodeValToRGB')
    m=nd.new('ShaderNodeMath');m.operation='MULTIPLY';m.inputs[1].default_value=-4.1
    grad=rampa.color_ramp
    grad.elements.remove(grad.elements[1])
    grad.elements[0].color=(*rgb('#4898ce'),1)
    for k,color in [(.2,'#4395c5'),(.44,'#1b57a9'),(.66,'#202e7a'),(.96,'#141744')]:
        grad.elements.new(k).color=(*rgb(color),1.)
    con(textura.outputs['Normal'],xyz.inputs[0]);con(xyz.outputs['Z'],m.inputs[0]);con(m.outputs[0],rampa.inputs[0])
    con(rampa.outputs[0],fondo.inputs[0]);fondo.inputs[1].default_value=.465
    rng=Random(421)
    rocas=[mat('Orilla '+str(i),c,.29) for i,c in enumerate(['#254c79','#283768','#155986'])]
    # Mismo faro y mismas proporciones que en el puerto, con vista desde el edificio.
    x,y,z=2.83,10.48,-.574
    k=.289
    conjunto=obj('Islote de madrugada',None,(x+10*k,y-15*k,z))
    conjunto.scale=(k,)*3
    _faro(rng,rocas)
    for o in bpy.context.collection.objects:
        if o!=conjunto:o.parent=conjunto
    foco('Luz de la bahía',(-4,-2,7),'#aacbff',1.67,.17,(1,8,2),'SUN')
    foco('Rebote del mar',(4,7,3),'#739cfe',109,4,(x,y,1.3),'AREA')
    foco('Luna en la torre',(1.,12,4),'#bcdeff',120,2,(x,y,1),'AREA')
    vidrio=bpy.data.materials['Faro • linterna apagada']
    p=vidrio.node_tree.nodes['Principled BSDF']
    p.inputs['Emission Color'].default_value=(*rgb('#ffed90'),1.)
    zf=z+7.035*k
    luz=foco('Baliza',(x,y-.24,zf),'#ffd373',25,.24)
    luz.data.use_shadow=False
    # El haz se extingue en el horizonte al rotar el reflector del faro.
    haz=mat('Luz en la bruma','#fff59d',1.7)
    n=haz.node_tree.nodes;link=haz.node_tree.links.new;n.clear()
    haz.surface_render_method='BLENDED'
    geo=n.new('ShaderNodeTexCoord');xyz=n.new('ShaderNodeSeparateXYZ')
    mix=n.new('ShaderNodeMixShader')
    color=n.new('ShaderNodeEmission');color.inputs[0].default_value=(*rgb('#ffe48c'),1.)
    trans=n.new('ShaderNodeBsdfTransparent')
    link(geo.outputs['Generated'],xyz.inputs[0]);link(xyz.outputs['Z'],mix.inputs[0])
    link(trans.outputs[0],mix.inputs[1]);link(color.outputs[0],mix.inputs[2])
    link(mix.outputs[0],n.new('ShaderNodeOutputMaterial').inputs[0])
    rayo=cilindro('Haz del faro',(x-3.61,y,zf),(x,y,zf),.472,haz,32,.07)
    for f in RANGO:
        a=(1-paso(f,106,109))+.82*ac(f,111,2)
        b=.6+.37*cos(.065*f)
        v=Vector((-3.75*cos((f-36)*.034),-3.75*sin((f-36)*.034),.079))
        rayo.location=Vector((x,y,zf))-v/2
        rayo.rotation_euler=v.to_track_quat('Z','Y').to_euler()
        rayo.scale=(1,1,v.length) if a>0 else (.001,.001,.001)
        for k in ('rotation_euler','location','scale'):rayo.keyframe_insert(data_path=k,frame=f)
        color.inputs[1].default_value=.55*a*(.45+b)
        color.inputs[1].keyframe_insert(data_path='default_value',frame=f)
        p.inputs['Emission Strength'].default_value=5.1*a*(.45+b)
        p.inputs['Emission Strength'].keyframe_insert(data_path='default_value',frame=f)
        luz.data.energy=9*a*(.41+b)
        luz.data.keyframe_insert(data_path='energy',frame=f)
    agua=mat('Noche en la bahía','#105987',.27,.23,.47)
    caja('Agua de la bahía',(0,14,-.663),(58,50,.09),agua)
    for j in range(180):
        x1=rng.uniform(-6.,7.5);y1=rng.uniform(3.,16.)
        bola('Olas',(x1,y1,-.616),(rng.uniform(.053,.42),.016,.005),rng.choice([led,rocas[0],rocas[1]]),8)
    for j in range(23):
        x1=-14+j*1.038
        bola('Cabo',(x1,22,-.38),(1.975,1.774,rng.uniform(.49,1.3)),rocas[1],11)
        if abs(x1-5.)<1.6:continue
        for i in range(5):
            bola('Luces de costa',(x1+.185*i,19,.061+.08*sin(j*3.1)+.09*(i%2)),rng.uniform(.013,.029),ambar,8)
    lluvia()
    atardecer=foco('Baliza • rebote',(.832,.364,1.479),'#ffb949',12,.348)
    atardecer.data.use_shadow=False
    for f in range(1,114):
        atardecer.data.energy=12*(1-paso(f,106,109)+.84*ac(f,111,2))*(.55+.45*cos(f*.062))
        atardecer.data.keyframe_insert(data_path='energy',frame=f)
    foco('Rebote de madera',(.36,-2.15,2.276),'#ffbd87',27,2.03,(0,.63,.94),'AREA')
    foco('Contraluz celeste',(.58,.42,1.376),'#88baff',8,1.1,(1,-.842,.717),'AREA')
    foco('Luz frontal de cobre',(-.89,-1.29,1.916),'#ff9952',9,1.24,(0,-.616,.541),'AREA')

def actor():
    mat=material_celda('Protagonista',CEL/'SYNR_0001.png')
    for n in mat.node_tree.nodes:
        if n.type=='TEX_IMAGE':
            # La secuencia de la cabina arranca en F001. El muelle empieza en F090.
            n.image_user.frame_start=RANGO.start
            n.image_user.frame_duration=len(RANGO)
            n.image_user.frame_offset=0
    vertices=[(ix*U,0,iz*U) for ix,iz in [(-384,-110),(384,-110),(384,1210),(-384,1210)]]
    lamina=malla('Lámina',vertices,[(0,1,2,3)],mat)
    uv=lamina.uv_layers.new()
    for i,k in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=k
    personaje=obj('SYNR',lamina,(X,0,.0067))
    return personaje

def destello():
    astro=obj('Un segundo de luz',estrella())
    brizna=malla('Destello',[(.4,0,0),(0,.39,0),(-.4,0,0),(0,-.39,0),(0,0,1.1),(0,0,-1.1)],
              [(i,(i+1)%4,4) for i in range(4)]+[((i+1)%4,i,5) for i in range(4)],mat('Chispa brillante','#ffd171',4.6))
    cola=[obj('Chispa',brizna) for j in range(19)]
    luz=foco('Palma',(X,-.21,.77),'#ffba33',0,.23)
    luz.data.use_shadow=False
    for f in range(41,67):
        t=f-42
        v=paso(t,-1,3)*(1-paso(t,16,24))
        a=paso(t,0,10);b=paso(t,0,23)
        x=X+.418*a+.23*b
        z=.767+.084*a+.546*b
        astro.rotation_euler=(.112*cos(t*.16),.243*sin(t*.23),.53*sin(t*.25))
        key(astro,max(.00001,(.125+.029*ac(t,5,4))*v),(x,-.124-.109*b,z),f)
        for i,o in enumerate(cola):
            q=tau*i/12+t*.041
            if i<12:
                d=.069+.187*paso(t,0,8)
                r=(.031+.009*sin(9*i))*paso(t,-1,1)*(1-paso(t,2,9))
                pos=(X+d*cos(q),-.154,.801+d*sin(q))
            else:
                d=.148+.028*cos(t*.218+7*i)
                r=(.028+.01*cos(t*.343+i))*v
                pos=(x+d*cos(q*12/7),-.196,z+d*sin(q*12/7)-.034)
            o.rotation_euler=(0,q+pi/2 if i<12 else .28*sin(i+t*.24),0)
            key(o,max(.00001,r),pos,f)
        luz.location=(x,-.275,z+.02)
        luz.keyframe_insert(data_path='location',frame=f)
        luz.data.energy=24.*paso(t,-1,0)*(1-paso(t,1,6))+6*v
        luz.data.keyframe_insert(data_path='energy',frame=f)

def camaras(s,prota):
    cam=obj('Lente • caseta',bpy.data.cameras.new('Óptica • puerta 36 mm'))
    s.camera=cam
    d=cam.data;d.clip_end=160;d.sensor_width=36;d.dof.use_dof=True
    d.dof.aperture_blades=7
    for f in RANGO:
        if f<132:
            inicio=claves(f,
               (1,-.239,-3.45,1.311,.008,0,1.065,46,3.8),
               (43,-.102,-2.97,1.209,-.136,0,1.112,47,3.25),
               (95,.041,-3.03,1.172,-.055,0,1.102,46,3.85))
            final=claves(f,
               (95,.11,-3.115,1.254,.088,0,1.152,45,5.7),
               (112,.169,-2.929,1.19,.137,0,1.153,46,7.2),
               (132,.219,-2.743,1.126,.165,0,1.129,46,6.7))
            # Una curva continua recoge la mirada y descubre el faro sin salto de óptica.
            k=paso(f,76,108)
            cx,cy,cz,x,y,z,lente,dia=(a+(b-a)*k for a,b in zip(inicio,final))
        else:
            cx,cy,cz,x,y,z,lente,dia=claves(f,
               (132,.126,-1.944,1.08,.56,-.695,.735,50,3.2),
               (160,.189,-1.842,.928,.532,-.715,.733,51,3.85))
        cam.location=(cx,cy,cz)
        v=Vector((x,y,z))-cam.location
        cam.rotation_euler=v.to_track_quat('-Z','Y').to_euler()
        d.lens=lente;d.dof.aperture_fstop=dia
        d.dof.focus_distance=v.length
        prota.rotation_euler.z=atan2(cx-X,-cy)
        for o,k in [(cam,'location'),(cam,'rotation_euler'),(d,'lens'),(d.dof,'focus_distance'),(d.dof,'aperture_fstop'),(prota,'rotation_euler')]:
            o.keyframe_insert(data_path=k,frame=f)
    for f,n in [(1,'La regla'),(42,'Aplauso'),(66,'Extinción'),(95,'Faro'),(109,'Apagón'),(132,'Radio')]:
        s.timeline_markers.new(n,frame=f)

def crear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    s.name='One Little Star • La llamada'
    s.render.engine='BLENDER_EEVEE_NEXT'
    s.eevee.shadow_pool_size='1024'
    s.eevee.taa_render_samples=10
    s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
    s.render.fps=24;s.frame_start=1;s.frame_end=159;s.render.use_persistent_data=True
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
    s.render.image_settings.compression=11
    s.view_settings.view_transform='Standard'
    paleta()
    grupo(s,'01 • Ventanal y madera',panel)
    grupo(s,'02 • Lámpara y taza',lampara)
    grupo(s,'03 • Emisora',radiotel)
    grupo(s,'04 • Estrecho',lambda:exterior(s))
    figura=grupo(s,'05 • Personaje',actor)
    grupo(s,'06 • Primer aplauso',destello)
    grupo(s,'07 • Encuadre',lambda:camaras(s,figura))
    s.use_nodes=True
    nd=s.node_tree.nodes;nd.clear();link=s.node_tree.links.new
    render=nd.new('CompositorNodeRLayers')
    fog=nd.new('CompositorNodeGlare')
    fog.glare_type='FOG_GLOW';fog.quality='MEDIUM'
    for name,value in [('Threshold',1.18),('Size',.70),('Strength',.71),('Smoothness',.15)]:
        if fog.inputs.get(name):fog.inputs[name].default_value=value
    fin=nd.new('CompositorNodeComposite')
    link(render.outputs[0],fog.inputs[0]);link(fog.outputs[0],fin.inputs[0])
    render.location=(-600,0);fog.location=(-270,0);fin.location=(60,0)
    s.render.compositor_device='GPU'
    s.frame_set(1)
    return s

def guardar(s):
    for screen in bpy.data.screens:
        for a in screen.areas:
            if a.type=='VIEW_3D':
                a.spaces.active.region_3d.view_perspective='CAMERA'
                a.spaces.active.overlay.show_overlays=False
                a.spaces.active.shading.color_type='TEXTURE'
    bpy.context.preferences.filepaths.save_version=0
    s.render.filepath=str(TOMAS)+'/'
    destino=CASA/'Cabina.blend'
    bpy.ops.wm.save_as_mainfile(filepath=str(destino),compress=True,relative_remap=True)
    s.render.filepath='//../tomas/'
    bpy.ops.file.make_paths_relative()
    bpy.ops.wm.save_as_mainfile(filepath=str(destino),compress=True,relative_remap=False)

if __name__=='__main__':
    inicio=time.time()
    print('Inicio',inicio)
    for p in (CASA,TOMAS,CACHE):p.mkdir(exist_ok=True,parents=True)
    if not all((CEL/f'SYNR_{f:04d}.png').is_file() for f in RANGO):imprimir()
    s=crear()
    previa='--previa' in sys.argv
    cuadros=[int(n) for n in sys.argv[1:] if n!='--previa'] or RANGO
    if previa:
        s.render.resolution_percentage=45;s.eevee.taa_render_samples=6
    else:guardar(s)
    print('Rodaje',time.time(),time.time()-inicio)
    for f in cuadros:
        assert f in RANGO
        s.frame_set(f)
        s.render.filepath=str((CACHE if previa else TOMAS)/f'{f:04d}.png')
        bpy.ops.render.render(write_still=True)
    print('Entrega',time.time(),time.time()-inicio)
