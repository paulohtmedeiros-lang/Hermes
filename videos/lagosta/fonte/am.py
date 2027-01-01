import sys,os;from asr import *
sys.path.insert(0,D+'/../lag');import koko,voz
T=pickle.load(open(D+'/../lag/takes.pkl','rb'))[0]
def k(sid):return lambda t:koko.fala(t,sid,1.05)
def st(t):return voz.say(t,8,1.0,16)
o=[]
for n,f in(('Voz um.',k(43)),('Voz dois.',k(44)),('Voz três.',k(42)),('Voz quatro.',st)):
  for t in(n,T[0],T[1],T[5],T[9]):
    x,r=f(t);x=np.interp(np.arange(0,len(x)/r,1/44100),np.arange(len(x))/r,x);i=np.where(abs(x)>.01)[0];x=x[max(0,i[0]-800):i[-1]+2500];x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.12
    o+=[np.clip(x,-.98,.98),np.zeros(13000)]
  o.append(np.zeros(25000))
voz.save('am.wav',np.concatenate(o),44100)
