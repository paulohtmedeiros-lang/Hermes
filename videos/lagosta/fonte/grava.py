import sys,json;from ava import *
import koko,parselmouth
from parselmouth.praat import call
R=44100;OUT=D+'/../lag/';NP=[0,2,1,2,2,0,1,1,0,1,2,1]
VAR={1:["E tudo por causa de uma pergunta idiota. Lagosta nada? Ou anda?","E tudo por causa de uma pergunta idiota! Lagosta nada... Ou anda?"],4:["Aí a França respondeu: não, não! Ela dá uns pulinhos. Então ela é peixe!","Aí a França respondeu, não não. Ela dá uns pulinhos. Então ela é peixe!"],6:["Não. A França mandou um navio de guerra!","Não!... A França mandou um navio de guerra."],7:["E o Brasil mandou os dele! Canhão de verdade, por causa de lagosta.","E o Brasil mandou os dele. Canhão de verdade... por causa de lagosta!"],9:["Se lagosta é peixe porque pula... então canguru é ave!","Se lagosta é peixe porque pula. Então canguru é ave!"],10:["No fim... ninguém deu um tiro. E o navio francês foi embora.","No fim. Ninguém deu um tiro. E o navio francês foi embora."],11:["Então, quando você pedir uma lagosta. Lembra.","Então, quando você pedir uma lagosta... Lembra!"]}
def sil(x,th=.012,mn=9):
  w=441;e=np.array([np.sqrt((x[i:i+w]**2).mean()) for i in range(0,len(x)-w,w)]);q=e<th;o=[];i=0
  while i<len(q):
    if q[i]:
      j=i
      while j<len(q) and q[j]:j+=1
      if j-i>=mn and i>0 and j<len(q):o.append((i*w,j*w))
      i=j
    else:i+=1
  return o
def f0(x):
  f=parselmouth.Sound(x,R).to_pitch_ac(0.01,70,pitch_ceiling=420).selected_array['frequency'];return f
def sobe(x,end,pts):
  s=parselmouth.Sound(x,R);m=call(s,'To Manipulation',.01,70,420);pt=call(m,'Extract pitch tier');f=f0(x);md=np.median(f[f>0])
  call(pt,'Remove points between',end-pts[0][0]-.02,end+.02)
  for a,b in pts:call(pt,'Add point',end-a,md*2**(b/12))
  call([pt,m],'Replace pitch tier');return call(m,'Get resynthesis (overlap-add)').values[0]
meta=[]
for i,t in enumerate(T):
  c=[]
  for tx in VAR.get(i,[t]):
    for sp in(1.0,1.04,1.08):
      x,r=koko.fala(tx,44,sp);x=np.interp(np.arange(0,len(x)/r,1/R),np.arange(len(x))/r,x)
      k=np.where(abs(x)>.012)[0];x=x[max(0,k[0]-900):k[-1]+2600].copy();x*=.13/np.sqrt((x[abs(x)>.02]**2).mean())
      h=ouvir(x,R);n=len(sil(x));c.append((erros(t,h)+5*max(0,NP[i]-n),sp,x,h,n))
  _,sp,x,h,n=min(c,key=lambda a:a[0])
  f=f0(x);v=f[f>0];fim=12*np.log2(np.median(v[-6:])/np.median(v))
  main=sorted(sorted(sil(x),key=lambda a:a[0]-a[1])[:NP[i]])
  if i==1:
    if len(main)==2:x=sobe(x,main[1][0]/R,[(.3,0),(.18,3),(.04,5)])
    x=sobe(x,len(x)/R-.06,[(.34,0),(.22,4),(.02,3)])
  if i==11:x=sobe(x,len(x)/R-.06,[(.34,0),(.2,2.5),(.02,1.5)])
  print('   pausas',len(main),'/',NP[i])
  if i==5 and fim<2:x=sobe(x,len(x)/R-.06,[(.42,0),(.3,2),(.16,6),(.02,4)])
  o=[];p=0;cuts=[];M=int((.3 if i in(1,5,6) else .22)*R)
  for a,b in sil(x):
    ke=min(b-a,M);hh=ke//2;o.append(x[p:a+hh])
    if (a,b) in main:cuts.append(round((sum(map(len,o))+hh)/R,3))
    p=b-(ke-hh)
  o.append(x[p:]);x=np.concatenate(o);x[:400]*=np.linspace(0,1,400);x[-900:]*=np.linspace(1,0,900)
  x=np.clip(x/.13*.15,-.98,.98)
  import wave as W;w=W.open(f'{OUT}v{i}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
  f=f0(x);v=f[f>0];meta.append(dict(d=len(x)/R,c=cuts));print(i,sp,round(len(x)/R,2),cuts,'fim %+.1f>%+.1f'%(fim,12*np.log2(np.median(v[-8:])/np.median(v))),'|',ouvir(x,R),flush=True)
json.dump(meta,open(OUT+'dur.json','w'));print('total',round(sum(m['d'] for m in meta),1))
