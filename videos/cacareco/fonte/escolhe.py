import pickle,numpy as np,parselmouth,wave
from parselmouth.praat import call
T,G,out=pickle.load(open('takes.pkl','rb'));PICK=[6,5,0,6,3,6];R=44100
def contour(x,pts):  # pts: (segundos antes do fim, semitons sobre a mediana)
  s=parselmouth.Sound(x.astype(np.float64),R);m=call(s,'To Manipulation',.01,70,380);pt=call(m,'Extract pitch tier')
  f=s.to_pitch_ac(0.01,70,pitch_ceiling=380).selected_array['frequency'];md=np.median(f[f>0]);L=len(x)/R
  call(pt,'Remove points between',L-pts[0][0]-.02,L)
  for a,b in pts:call(pt,'Add point',L-a,md*2**(b/12))
  call([pt,m],'Replace pitch tier');y=call(m,'Get resynthesis (overlap-add)').values[0]
  g=parselmouth.Sound(y,R).to_pitch_ac(0.01,70,pitch_ceiling=450);h=g.selected_array['frequency'];print('mediana',round(md),'final em semitons',[round(12*np.log2(v/md),1) if v else None for v in h[-45::4]]);return y
i=0
for g,k in zip(G,PICK):
  for x in out[G.index(g),k][0]:
    if i==5:x=contour(x,[(.44,0),(.34,1),(.2,7.5),(.1,7),(0.02,5)])
    if i==9:x=contour(x,[(.42,0),(.25,2.5),(.05,1)])
    n=int(.012*R);x=np.array(x);x[:n]*=np.linspace(0,1,n);x[-n*2:]*=np.linspace(1,0,n*2)
    x=np.clip(x/.13*.15,-.98,.98);w=wave.open(f'v{i}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype(np.int16).tobytes());w.close();print(i,round(len(x)/R,2),'rms',round(np.sqrt((x[abs(x)>.02]**2).mean()),3));i+=1
