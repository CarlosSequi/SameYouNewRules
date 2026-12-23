"""La raíz, los apoyos y el maletín comparten metros y fotogramas del plató."""
from pathlib import Path
from biblioteca.movimiento.acciones import *
from biblioteca.contacto.maletin import A, B, carga, preparar_mano

RAIZ=Path(__file__).resolve().parents[3]
PLATO=RAIZ/'laboratorio'/'Mostrador.blend'
CACHE=RAIZ/'cache'/'02'

def pose(f,altura=.320):
    k=lambda *keys:llave(f,keys)
    r=raiz(f)
    r[0]-=k((60,0),(68,.038),(77,.082),(86,.105),(103,.13),(112,.052),(122,.042),(130,.04),(139,.034),(149,.057),(160,.134),(168,.10),(174,.05),(182,0))
    yaw=rumbo(f); a=radians(yaw)
    frente=V(sin(a),-cos(a),0);lado=V(cos(a),sin(a),0)
    ritmo=(f-1)*pi/7
    carrera=1-paso(f,55,68)
    giro=sin(pi*paso(f,28,47))
    # El pie alcanza su máximo avance antes de plantar. El puño opuesto
    # culmina el impulso justo después, sin retrasarlo hasta el despegue.
    fase_brazos=ritmo+1.72
    balance=cos(fase_brazos)
    incl=k((1,10),(14,2),(28,1),(36,14),(44,13),(54,12),(60,-6),(63,-13),
           (69,4),(76,-1),(88,4),(96,2),(103,6),(113,-6),(119,-3),(127,-.5),
           (133,-5),(138,-2),(144,-4),(151,-3),(160,4),(166,3),(177,-4),(187,-1))
    incl+=carrera*(1.9*sin(2*ritmo)+4*giro)
    b=radians(incl)
    alto=.664-.048*cos(2*ritmo)-.048*giro
    alto=alto*carrera+(1-carrera)*k((55,.652),(60,.64),(64,.542),(69,.691),(75,.638),
            (81,.666),(95,.654),(103,.569),(113,.695),(119,.658),(127,.615),(132,.667),
            (137,.624),(143,.659),(150,.657),(154,.643),(161,.581),(167,.632),
            (177,.684),(183,.645),(192,.654))
    P={'raiz':r,'giro':yaw,'incl':incl,'carrera':carrera,'fase':ritmo}
    for l,s in [('D',-1),('I',1)]:
        pie,rot,ik,orient=planta(f,l)
        tob=pie+V(-.035*sin(radians(rot)),0,.077)
        P['pie'+l]=tob;P['ikpie'+l]=ik;P['suela'+l]=pie;P['rotpie'+l]=rot;P['orient'+l]=orient
        hip=r+.114*s*lado
        alto=min(alto,.077+pie[2]+sqrt(max(.12,.636**2-norm((hip-tob)[:2])**2)))
    pelvis=r+V(0,0,alto)
    P['pelvis']=pelvis
    # El torso toma la carga varios fotogramas antes que la maleta.
    esfuerzo=k((67,0),(90,.53),(97,.48),(104,1),(114,.89),(125,.76),(140,.85),(159,.95),(176,0))
    alcance=paso(f,69,87)*(1-paso(f,170,182))
    pecho=pelvis+V(.376*sin(b),0,.376*cos(b))
    P['torso']=pecho
    tz=.85-.019*carrera*(.5+.5*cos(ritmo*2))-.03*esfuerzo
    P['cabeza']=pelvis+V(tz*sin(b)-.101*alcance,-.022,tz*cos(b))
    P['ang']=incl*.66+carrera*3*sin(ritmo+.65)+k((1,0),(26,0),(35,6),(47,0),(61,-7),(68,6),(77,3),(92,9),(103,13),(113,-4),(123,4),(142,3),(160,12),(166,6),(176,-8),(184,-2),(192,-3))
    caja,asa=carga(f,altura)
    P['maletin']=caja;P['asa']=asa
    P['dedos']=k((86,0),(90,.15),(95,1),(164,1),(171,0))
    P['esfuerzo']=esfuerzo
    for l,s in [('D',-1),('I',1)]:
        pos=pelvis+.114*s*lado
        P['cadera'+l]=pos
        P['rodilla'+l]=articulacion(pos,P['pie'+l],frente+.22*s*lado,.32,.322)
        # Los hombros no siguen la cabeza. Se elevan bajo la carga.
        off=(.226-.108*sin(a)**3)*s
        sh=pecho+V(off*cos(b),s*.17*sin(a),-off*sin(b))
        sh+=V((.083-.043*k((75,0),(90,1),(107,1),(116,0),(148,0),(158,1),(168,1),(175,0)))*alcance if s==1 else 0,.11*alcance*s,(.035*alcance+.045*esfuerzo) if s==1 else -.028*esfuerzo)
        sh[2]+=s*.022*carrera*sin(ritmo)
        if l=='I':
            sh[1]-=.139*paso(f,60,65)*(1-paso(f,76,83))+.065*paso(f,170,177)*(1-paso(f,181,190))
        P['hombro'+l]=sh
        # Balance natural, seguido de una contraposición al frenar.
        rot=(s*balance)*52+7
        rot=rot*carrera+(1-carrera)*(k((55,0),(63,62),(68,-29),(76,-12),(91,-25),(103,-45),(114,-61),(121,-41),(131,-58),(140,-45),(150,-54),(161,-30),(170,-27),(181,2),(188,-14),(192,-8)) if s==-1 else k((56,0),(64,56),(70,13),(76,19),(83,32),(173,40),(182,-9),(189,13),(192,9)))
        flex=(79+6*s*balance)*carrera+(1-carrera)*k((57,43),(65,26),(76,9),(103,13),(113,35),(127,19),(145,27),(158,10),(179,16),(192,10))
        if l=='D' and f>68: flex*=1-2*paso(f,68,81)*(1-paso(f,167,179))
        plane=normal(frente*(.42+.58*carrera)+s*lado*(.65-.38*carrera))
        if l=='I':
            plane=normal(plane*(1-paso(f,60,64))+V(.98,-.19,0)*paso(f,60,64))
        if f>=68 and l=='D':
            plane=normal(plane*(1-paso(f,68,78))+V(1,-.26,0)*paso(f,68,78))
        def vec(deg):return plane*sin(radians(deg))-V(0,0,cos(radians(deg)))
        e=sh+vec(rot-flex*.5)*.198
        w=e+vec(rot+flex*.5)*.223
        if f<41:e,w=carrera_frontal(f,sh,e,w,s,fase_brazos)
        P['ikmano'+l]=0.
        if l=='I':
            if 83<=f<=174:
                w=asa+V(-.080-.155*(1-paso(f,81,89))-.133*paso(f,166,178),-.40*(1-paso(f,81,90))-.442*paso(f,168,177),.010+.114*(1-paso(f,83,94))+.113*paso(f,164,174))
                e=articulacion(sh,w,V(-1.04,-.94,-1),.198,.223)
            e,w=preparar_mano(f,sh,e,w)
            P['ikmanoI']=float(84<=f<=175)
        P['mano'+l]=w;P['codo'+l]=e
    return {n:(p.tolist() if isinstance(p,np.ndarray) else float(p)) for n,p in P.items()}
def poses(altura=.320):return [pose(f,altura) for f in range(1,N+1)]
