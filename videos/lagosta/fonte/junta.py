import re
src=open('grava.py').read();exec(src[:src.index('meta=[]')])
import wave as W
meta=json.load(open(OUT+'dur.json'))
def frase(t,sp):
  x,r=koko.fala(t,44,sp);x=np.interp(np.arange(0,len(x)/r,1/R),np.arange(len(x))/r,x);k=np.where(abs(x)>.012)[0];x=x[max(0,k[0]-700):k[-1]+1800].copy();x*=.15/np.sqrt((x[abs(x)>.02]**2).mean());x[:300]*=np.linspace(0,1,300);x[-700:]*=np.linspace(1,0,700);return x
SOBE=[(.32,0),(.2,4),(.04,4.5)];LEVE=[(.3,-1),(.15,1.5),(.04,1)]
SEG={1:[("E tudo por causa de uma pergunta idiota:",None,.34),("Lagosta nada?",SOBE,.2),("Ou anda?",SOBE,0)],
4:[("Aí a França respondeu: não, não!",None,.24),("Ela dá uns pulinhos.",LEVE,.2),("Então ela é peixe!",None,0)],
6:[("Não!",None,.34),("A França mandou um navio de guerra.",None,0)],
10:[("No fim,",LEVE,.1),("ninguém deu um tiro,",LEVE,.14),("e o navio francês foi embora.",None,0)],
11:[("Então, quando você pedir uma lagosta,",LEVE,.16),("lembra:",[(.3,0),(.16,2.5),(.03,1.5)],0)]}
for i,ss in SEG.items():
  o=[];cuts=[]
  for t,c,g in ss:
    x=frase(t,1.02)
    if c:x=sobe(x,len(x)/R-.04,c)
    print('   ',i,round(len(x)/R,2),ouvir(x,R));o.append(x)
    if g:n=int(g*R);o.append(np.zeros(n));cuts.append(round((sum(map(len,o))-n*.3)/R,3))
  x=np.clip(np.concatenate(o),-.98,.98);w=W.open(f'{OUT}v{i}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
  meta[i]=dict(d=len(x)/R,c=cuts);print(i,round(len(x)/R,2),cuts,ouvir(x,R),flush=True)
json.dump(meta,open(OUT+'dur.json','w'));print('total',round(sum(m['d'] for m in meta),1))
