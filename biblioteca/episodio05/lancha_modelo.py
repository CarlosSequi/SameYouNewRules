"""Casco, accesorios y contacto sobre el único sistema local de la lancha."""
import bpy
from math import sin,cos,pi,tau,radians,atan2
from biblioteca.muelle.arte import malla,mat,obj,caja,tubo,aro,cilindro,bola
from biblioteca.muelle.actores import material_celda
from biblioteca.muelle.noche import foco
from .lancha import ESC, EJE, RADIO, PAPELES, INICIO, FIN, DEST, TOMAS, giro, pose, serie, mix

def acabados():
    # Una pequeña fracción autoiluminada conserva los colores de la pintura en sombra.
    colores={
        'azul':('#152746',.23,.17,.29), 'goma':('#141733',.27,.1,.61),
        'verde':('#0c9caf',.41,.2,.29), 'aguamarina':('#34dcca',.34,.15,.22),
        'oro':('#ffae28',.69,.43,.24), 'cobre':('#a65740',.33,.4,.32),
        'crema':('#fff0d0',.38,.13,.31), 'cielo':('#beefff',.38,.55,.18),
        'brillo':('#8affff',1.04,.15,.23), 'cabo':('#e9c191',.34,.05,.62),
        'rojo':('#ff502a',.58,.08,.28), 'cuero':('#79425e',.47,.05,.4),
        'lampara':('#ffd57c',4.9,.1,.2), 'latido':('#67ffcc',2.45,.1,.22),
        'acero':('#587daa',.38,.54,.32), 'madera':('#a9644f',.17,.08,.48),
        'naranja':('#f67d29',1.45,.19,.3)}
    return {k:mat('Lancha • '+k,*v) for k,v in colores.items()}

def borde(u):
    # Manga y arrufo sobre secciones de proa a popa.
    return -2.12+3.89*u,.029+.70*(1-(1-u)**3.48)*(1-.14*u**5),.385+.285*(1-u)**4+.041*u**4

def casco(c):
    n=48
    # Recorrido de la sección desde la cara interior del cintón hasta el fondo.
    perfil=[(-.058,-.227,'azul'),(-.058,-.024,'aguamarina'),(-.024,.012,'aguamarina'),
            (.009,.008,'azul'),(.009,-.016,'crema'),(.001,-.097,'oro'),
            (0,-.106,'verde'),(-.009,-.162,'verde'),(-.040,-.242,'oro'),
            (-.058,-.289,'azul'),(-.150,-.46,'azul'),(-.294,-.635,'azul'),(-.695,-.815,'azul')]
    def punto(u,i,j):
        x,w,z=borde(u)
        dw,dz,_=perfil[j]
        # El fondo se recoge hacia el centro y la roda curva hacia popa.
        h=max(0,-dz)
        return x+h*(.525*(1-u)**4-.16*u**4), i*max(.001,w*(1+dw/.71)), z+dz*(1+.47*(1-u)**5)
    for i in (-1,1):
        ps=[punto(j/n,i,h) for j in range(n+1) for h in range(len(perfil))]
        m=len(perfil)
        caras=[];tonos=[]
        for j in range(n):
            for h in range(m-1):
                k=j*m+h
                cara=(k,k+1,k+1+m,k+m)
                caras.append(cara if i<0 else cara[::-1])
                tonos.append(perfil[h][-1])
        casco=malla('Costado de fibra',ps,caras,None,True)
        for k in c:casco.materials.append(c[k])
        claves=list(c)
        for f,tono in zip(casco.polygons,tonos):f.material_index=claves.index(tono)
        obj('Babor' if i<0 else 'Estribor',casco)
        for cinta,h,r,k in [('Cintón',3,.034,'azul'),('Filete de borda',4,.009,'cielo'),('Flotación',8,.009,'oro')]:
            tubo(cinta,[punto(j/n,i,h) for j in range(n+1)],r,c[k])
        tubo('Remate superior',[(x,i*(y+.017),z+.025) for x,y,z in (borde(j/n) for j in range(n+1))],.012,c['brillo'])
    for u in (0,1):
        ps=[punto(u,i,h) for h in range(len(perfil)) for i in (-1,1)]
        m=malla('Cierre',ps,[(j,j+1,j+3,j+2) for j in range(0,len(ps)-2,2)],c['azul'])
        obj('Roda' if u==0 else 'Espejo de popa',m)
        tubo('Borda',[punto(u,i,3) for i in (-1,1)],.034,c['azul'])
    # Cubierta llena de proa y piso de teca.
    ps=[punto(j/n,i,1) for j in range(15) for i in (-1,1)]
    obj('Cubierta de proa',malla('Tapa',ps,[(j,j+2,j+3,j+1) for j in range(0,len(ps)-2,2)],c['aguamarina'],True))
    for j in range(8):
        ps=[]
        for k in range(11,47):
            # Cada traca respeta la sección de su cuaderna en la línea del piso.
            x,w,z=punto(k/n,1,9)
            for borde_tabla in (j+.02,j+.98):
                ps.append((x,w*.91*(borde_tabla/4-1),.18))
        obj('Teca',malla('Traca',ps,[(q,q+2,q+3,q+1) for q in range(0,len(ps)-2,2)],c['madera']))
    for j in range(3):
        u=.236+j*.076
        x,w,z=borde(u)
        z-=.178
        rot=atan2(.7*3.48*(1-u)**2.48,3.89)
        for radio,relieve,ma in [(.086,.004,'azul'),(.074,.022,'oro'),(.061,.030,'azul'),(.053,.038,'naranja')]:
            b=bola('Ojo de buey',(x,-w-relieve,z),(radio,.023,radio*.95),c[ma],32)
            b.rotation_euler.z=-rot
        bola('Reflejo de la lente',(x-.025,-w-.052,z+.019),(.018,.008,.013),c['lampara'])
    for k in [0,1]:
        tubo('Filete agua',[(x,-w-.009,z-.154-k*.045) for x,w,z in
            (borde(.479+.031*k+.017*j) for j in range(10-4*k))],.008,c['brillo'])
    # Pasamanos curvados del asiento posterior.
    for i in (-1,1):
        tubo('Asidero de popa',[(x,i*.558,z) for x,z in [(1.025,.333),(1.025,.489),(1.04,.538),(1.073,.554),(1.47,.554),(1.5,.543),(1.527,.509),(1.527,.33)]],.018,c['cielo'])
    caja('Cofre de popa',(1.225,0,.248),(.754,1.074,.211),c['azul'],.05)
    caja('Asiento',(1.225,0,.386),(.738,1.096,.088),c['crema'],.044)
    # Motor fueraborda.
    caja('Brazo del motor',(1.821,0,.129),(.15,.43,.617),c['azul'],.045,(0,.164,0))
    caja('Cola',(1.968,0,.049),(.222,.234,.69),c['acero'],.067,(0,.129,0))
    caja('Fueraborda',(1.94,0,.441),(.46,.521,.401),c['azul'],.103)
    caja('Capó del motor',(1.944,0,.534),(.466,.526,.266),c['verde'],.082)
    caja('Moldura',(1.94,0,.453),(.478,.536,.071),c['aguamarina'],.032)
    for j in range(3):caja('Ventilación',(2.001+j*.036,-.268,.547),(.017,.016,.079),c['azul'],.007,(0,.21,0))
    for u in (.091,.913):
        x,w,z=borde(u)
        y=-w+.092
        cilindro('Fanal • pie',(x,y,z-.047),(x,y,z+.064),.058,c['azul'],24)
        cilindro('Fanal • borde',(x,y,z+.045),(x,y,z+.063),.067,c['oro'],24)
        cilindro('Fanal • cristal',(x,y,z+.064),(x,y,z+.117),.048,c['naranja'],24)
        bola('Fanal • cúpula',(x,y,z+.116),(.048,.048,.045),c['lampara'],24)
        foco('Lancha • posición',(x,y-.068,z+.14),'#ffb448',2.8,.12).data.use_shadow=False

def boya(c):
    x,y,z=1.061,-.765,.287
    a=pi*.14
    for lado in (-1,1):
        tubo('Lazada de babor',[(x+lado*.312,-.598,.343),(x+lado*.29,-.72,.46),(x+lado*.164,y+.024,z+.146)],.012,c['cabo'])
    aro('Salvavidas',(x,y,z),.204,.068,c['rojo'],(pi/2,0,0),64)
    for i in range(4):
        t=a+i*pi/2
        tubo('Banda reflectante',[(x+.204*cos(t+.05*j),y,z+.204*sin(t+.05*j)) for j in range(-4,5)],.071,c['crema'],14)
    tubo('Cabo de rescate',[(x+(.29-.024*cos(4*(t-a)))*cos(t),y-.018,z+(.29-.024*cos(4*(t-a)))*sin(t)) for t in (tau*j/72 for j in range(73))],.009,c['cabo'])

def parabrisas(c):
    # Dos semimarcos de acero, cristal con corte inclinado y tapa de consola.
    caja('Consola',(-.897,0,.378),(.677,.737,.511),c['verde'],.128)
    caja('Cofia de fibra',(-.962,0,.61),(.706,.878,.157),c['aguamarina'],.067)
    caja('Línea de flotación de consola',(-.958,0,.545),(.705,.884,.023),c['azul'],.011)
    for i in range(3):
        caja('Toma de aire',(-1.165+i*.082,-.44,.619),(.042,.014,.081),c['azul'],.007,(0,.27,0))
    cristal=mat('Lancha • cristal laminado','#45cced',.41,.14,.13)
    cristal.surface_render_method='BLENDED'
    cristal.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.48
    panel=[[(-1.285,y,.664),(-1.088,y,.979),(-1.033,y,1.015),(-.83,y,.986),(-.862,y,.666)] for y in (-.413,.413)]
    for lado in panel:
        tubo('Marco del parabrisas',lado,.018,c['cielo'])
        obj('Mampara',malla('Vidrio curvo',lado,[tuple(range(5))],cristal))
    for j in (0,1,2):
        obj('Cristal de viento',malla('Frontal',[panel[0][j],panel[0][j+1],panel[1][j+1],panel[1][j]],[(0,1,2,3)],cristal))
    tubo('Arco del parabrisas',[panel[0][2],panel[1][2]],.015,c['cielo'])
    tubo('Brillo lateral',[(-1.197,-.42,.701),(-1.052,-.42,.97)],.011,c['brillo'])
    tubo('Brillo lateral',[(-1.128,-.42,.70),(-1.019,-.42,.917)],.005,c['brillo'])
    caja('Base de radio',(-.627,-.127,.534),(.168,.104,.223),c['azul'],.035)
    caja('Soporte de radio',(-.627,-.152,.49),(.191,.126,.101),c['acero'],.028)
    # Columna del timón en la cara delantera del papel de la piloto.
    caja('Pedestal',(-.309,-.131,.401),(.223,.07,.533),c['azul'],.032,(0,.261,0))
    cilindro('Eje del timón',(-.234,-.107,EJE[2]),(-.234,-.179,EJE[2]),.081,c['acero'],24)

def volante(c):
    eje=obj('Timón',None,EJE)
    eje.empty_display_size=.073
    def monta(o):
        o.parent=eje
        return o
    R=RADIO*ESC
    monta(aro('Aro de nogal',(0,0,0),R,.031,c['cuero'],(pi/2,0,0),80))
    monta(aro('Nervio exterior',(0,-.013,0),R+.026,.0076,c['cobre'],(pi/2,0,0),80))
    monta(aro('Nervio interior',(0,-.004,0),R-.029,.006,c['azul'],(pi/2,0,0),80))
    for i in range(3):
        t=i*tau/3
        u,v=sin(t),cos(t)
        monta(caja('Radio de bronce',(u*R*.5,-.001,v*R*.5),(.048,.038,R),c['oro'],.012,(0,t,0)))
        monta(caja('Incrustación',(u*R*.58,-.021,v*R*.58),(.014,.007,.084),c['cobre'],.003,(0,t,0)))
        monta(bola('Remache',(u*R*.765,-.024,v*R*.765),.008,c['crema']))
        monta(caja('Abrazadera',(u*R,0,v*R),(.07,.066,.071),c['rojo' if i==0 else 'oro'],.019,(0,t,0)))
        monta(caja('Marca',(u*R,-.034,v*R),(.036,.005,.012),c['crema'],.002,(0,t,0)))
    for r,y,k in [(.073,.021,'azul'),(.056,.026,'oro'),(.043,.029,'cobre'),(.039,.032,'oro')]:
        monta(cilindro('Núcleo',(0,.014,0),(0,-y,0),r,c[k],48))
    for a,b in TOMAS:
        for f in range(a,b+1):
            eje.rotation_euler.y=radians(giro(f))
            eje.keyframe_insert(data_path='rotation_euler',frame=f)

def radio(c):
    mic=obj('Comunicador',None)
    mic.empty_display_size=.057
    def monta(o):
        o.parent=mic
        return o
    monta(caja('VHF de mano',(0,0,.0375),(.132,.066,.349),c['azul'],.031))
    monta(caja('Altavoz',(0,-.027,.149),(.113,.025,.113),c['acero'],.011))
    for j in range(3):
        monta(caja('Ranura acústica',(.001,-.04,.121+.019*j),(.073,.009,.009),c['goma'],.004))
    monta(bola('Recepción',(-.03,-.041,.181),(.011,.005,.011),c['latido']))
    monta(caja('Botón de llamada',(.064,0,.093),(.018,.04,.055),c['rojo'],.008))
    monta(cilindro('Rosca',(-.027,0,.187),(-.027,0,.23),.019,c['goma']))
    monta(cilindro('Antena',(-.027,0,.227),(-.027,0,.32),.012,c['azul'],16,.009))
    monta(bola('Tope',(-.027,0,.32),.009,c['azul']))
    cable=tubo('Cable de radio',[(0,0,0)]*28,.009,c['goma'])
    puntos=cable.data.splines[0].points
    for f in range(INICIO,234):
        x,y,_=pose(f)
        sol=serie(f,(217,0),(233,1))
        tx=(mix(x-144,-193,sol)-17*sin(sol*pi))*ESC
        tz=-mix(y+91,-173,sol)*ESC
        a=radians(-6+6*sol)
        mic.location=(tx,-.157,tz)
        mic.rotation_euler.y=a
        for dato in ('location','rotation_euler'):mic.keyframe_insert(data_path=dato,frame=f)
        # La punta de la manguera acompaña al conector de la radio.
        for j,p in enumerate(puntos):
            k=j/(len(puntos)-1)
            u=1-k
            px=-.831*u**3-3*.931*u*u*k+3*(tx-.06)*k*k*u+(tx-.129*sin(a))*k**3
            pz=.569*u**3+3*.245*u*u*k+3*(tz-.31)*k*k*u+(tz-.129*cos(a))*k**3
            p.co=(px,-.157-.136*sin(pi*k),pz,1)
            p.keyframe_insert(data_path='co',frame=f)

def piloto():
    # El aro y el VHF quedan entre las mangas y las falanges.
    for nombre,(x,y,w,h),zoom,prof in PAPELES:
        m=material_celda('Piloto • '+nombre,DEST/f'{nombre}_0001.png')
        for nodo in m.node_tree.nodes:
            if nodo.type=='TEX_IMAGE':
                n=nodo.image_user
                n.frame_start=INICIO;n.frame_duration=FIN-INICIO+1
        verts=[(ix*ESC,prof,-iy*ESC) for ix,iy in ((x,y+h),(x+w,y+h),(x+w,y),(x,y))]
        me=malla('Celda • '+nombre,verts,[(0,1,2,3)],m)
        uv=me.uv_layers.new()
        for i,k in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=k
        obj('Hermana • '+nombre,me)

def modelo():
    padre=obj('Estrella de mar • Lancha',None)
    padre.empty_display_size=.46
    presentes=set(bpy.data.objects)
    c=acabados()
    casco(c)
    boya(c)
    parabrisas(c)
    volante(c)
    radio(c)
    piloto()
    for o in set(bpy.data.objects)-presentes:
        if o.parent is None:o.parent=padre
    return padre
