# uso: ST=<pasta com os pacotes npm @3sln/donki-lle-voice-multi*> python tts.py [voz 0-9]
from voz import *
sid=int(sys.argv[1]) if len(sys.argv)>1 else 5
for i,t in enumerate(T):
  x,r=say(t,sid,1.0 if i==1 else 1.18,24);save(f'v{i}.wav',x,r);print(i,round(len(x)/r,2),t)
