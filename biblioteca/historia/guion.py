"""Locución de trabajo local. Kokoro-ONNX 0.4.9, modelo y banco v1.0.
https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0
Las tomas y el texto de este guion sirven para ensayar el ritmo.
"""
import numpy as np
import wave
from pathlib import Path
VOCES={'narrador':'bm_george','encargada':'af_heart','protagonista':'am_puck'}
# Entrada, salida máxima, papel, frase, velocidad
N,E,P=VOCES
texto=[
 (5,68,N,"Whatever you drop comes back to your hand.",1.1),
 (72,114,N,"Exactly three seconds later.",1.06),
 (121,164,N,"Lost and Found. Just leave the bag.",1.09),
 (183,220,N,"There. Problem solved.",1.0),
 (266,276,E,"Hey!",.96), (280,306,E,"That's not your bag!",.94),
 (314,327,P,"I know!",.88), (333,372,P,"I'm trying to return it!",.91),
 (380,415,E,"Then why did you take it?",.98),
 (421,439,P,"Watch this!",1.02), (442,475,P,"It works with anything.",.92),
 (635,685,E,"Did you just steal my bell?",.84),
]
def save(p,x):
 with wave.open(str(p),'wb') as w:
  w.setparams((1,2,24000,0,'NONE','NONE'))
  w.writeframes((x*32767).clip(-32760,32760).astype('<i2').tobytes())
if __name__=='__main__':
 from kokoro_onnx import Kokoro
 destino=Path('cache/04/tomas')
 destino.mkdir(exist_ok=True,parents=True)
 k=Kokoro('cache/kokoro-v1.0.onnx','cache/voices-v1.0.bin')
 pistas={papel:np.zeros(31*24000) for papel in VOCES}
 for a,b,papel,frase,v in texto:
  for i in range(3):
   x,r=k.create(frase,voice=VOCES[papel],speed=v,lang='en-gb' if papel==N else 'en-us')
   assert r==24000
   ids=np.flatnonzero(abs(x)>.008)
   x=x[max(0,ids[0]-600):ids[-1]+900]
   largo=len(x)/1000
   if largo<=b+1-a or i==2:break
   v*=min(1.16,largo/(b-a))**.81
  x*=.105/np.sqrt(np.mean(x*x))
  x=np.tanh(x*1.15)*.88
  x[:170]*=np.linspace(0,1,170);x[-350:]*=np.linspace(1,0,350)
  print(a,round(a+largo,2),round(v,3),frase,flush=True)
  pistas[papel][(a-1)*1000:(a-1)*1000+len(x)]=x
 for nombre,x in pistas.items():save(destino/(nombre+'.wav'),x)
 save(destino/'voces.wav',sum(pistas.values()))
