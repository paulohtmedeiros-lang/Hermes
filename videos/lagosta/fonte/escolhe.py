import pickle,json,numpy as np,parselmouth,wave
from parselmouth.praat import call
T,G,out=pickle.load(open('takes.pkl','rb'));PICK=[1,3,3,1,1,1,1];R=44100
def sil(x):
  w=441;e=np.array([np.sqrt((x[i:i+w]**2).mean()) for i in range(0,len(x)-w,w)]);q=e<.012;o=[];i=0
  while i<len(q):
    if q[i]:
      j=i
      while j<len(q) and q[j]:j+=1
      if j-i>=10 and i>0 and j<len(q):o.append((i*w,j*w))
      i=j
    else:i+=1
  return o
def sobe(x,end,pts):
  s=parselmouth.Sound(x.astype(np.float64),R);m=call(s,'To Manipulation',.01,70,380);pt=call(m,'Extract pitch tier')
  f=s.to_pitch_ac(0.01,70,pitch_ceiling=380).selected_array['frequency'];md=np.median(f[f>0])
  call(pt,'Remove points between',end-pts[0][0]-.02,end+.02)
  for a,b in pts:call(pt,'Add point',end-a,md*2**(b/12))
  call([pt,m],'Replace pitch tier');return call(m,'Get resynthesis (overlap-add)').values[0]
NP=[0,2,1,2,2,0,1,1,0,1,2,1] # pausas que dividem a legenda
i=0;meta=[]
for g,k in zip(G,PICK):
  for x in out[G.index(g),k][0]:
    x=np.array(x)
    if i==1:
      s=sorted(sorted(sil(x),key=lambda a:a[0]-a[1])[:2]);print('pausas',[(a/R,b/R) for a,b in s])
      x=sobe(x,s[1][0]/R,[(.34,0),(.2,4.5),(.05,6.5)]);x=sobe(x,len(x)/R,[(.36,1),(.24,4.5),(.1,4),(.02,3)])
    if i==11:x=sobe(x,len(x)/R,[(.36,0),(.2,3),(.03,2)])
    o=[];p=0;cuts=[]
    main=sorted(sorted(sil(x),key=lambda a:a[0]-a[1])[:NP[i]])
    M=int((.3 if i in(1,5,6) else .2)*R)
    for a,b in sil(x):
      keep=min(b-a,M);h=keep//2;o.append(x[p:a+h]);n=sum(map(len,o))
      if (a,b) in main:cuts.append(round((n+h)/R,3))
      p=b-(keep-h)
    o.append(x[p:]);x=np.concatenate(o);n=500;x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
    x=np.clip(x/.13*.15,-.98,.98);w=wave.open(f'v{i}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
    meta.append(dict(d=len(x)/R,c=cuts));print(i,round(len(x)/R,2),cuts);i+=1
json.dump(meta,open('dur.json','w'));print('total fala',sum(m['d'] for m in meta))
