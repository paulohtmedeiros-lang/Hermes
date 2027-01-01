import numpy as np,json,wave
SR=44100;m=json.load(open('meta.json'));TOT=m['TOT'];N=round(round(TOT*30)/30*SR);rs=np.random.RandomState(7)
sfx=np.zeros(N);mus=np.zeros(N);vo=np.zeros(N)
def add(b,t,x,g=1):b[(int(t*SR)+np.arange(len(x)))%N]+=x*g   # circular: loop sem corte
def T(d):return np.arange(int(d*SR))/SR
def sq(f,d,dec,duty=.5):
  t=T(d);x=sum(np.sin(2*np.pi*f*k*t)*np.sin(np.pi*k*duty)/k for k in range(1,10) if f*k<9000);return x*np.exp(-t*dec)*np.minimum(1,t*300)*np.minimum(1,(d-t)*80)
def nz(d,dec,w=1):x=rs.randn(int(d*SR));x=np.convolve(x,np.ones(w)/w,'same')*w**.5;return x*np.exp(-T(d)*dec)
def sw(a,b,d,dec=0):t=T(d);f=a*(b/a)**(t/d);x=np.sin(2*np.pi*np.cumsum(f)/SR);return np.tanh(x*2)*.6*np.exp(-t*dec)*np.minimum(1,t*200)*np.minimum(1,(d-t)*60)
def horn(f):t=T(.9);return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,7))*np.minimum(1,t*12)*np.minimum(1,(.9-t)*6)*.5
A={'stamp':lambda:np.pad(nz(.09,60,10),(0,2000))+np.pad(sw(160,55,.13,12),(0,2000))[:int(.09*SR)+2000] if False else sw(170,50,.16,10)+nz(.16,45,8)*.6,
'zoom':lambda:sw(600,300,.15,8)*.4,'click':lambda:nz(.02,300,2),'plim':lambda:sq(988,.2,14)*.5,'step':lambda:nz(.025,200,6)*.5,'boing':lambda:sw(170,520,.26,5),
'swish':lambda:nz(.12,18,12)*.4,'horn':lambda:horn(110),'horn2':lambda:horn(147),'tense':lambda:np.zeros(10),'key':lambda:nz(.02,230,4)*.4,'pop':lambda:sw(300,700,.08,10),
'tada':lambda:sum(np.pad(sq(f,.5,5),(int(i*.07*SR),int((3-i)*.07*SR)+8))[:int(.5*SR)+int(.21*SR)] for i,f in enumerate([523,659,784,1047]))*.5,
'over':lambda:np.concatenate([sq(f,.13,6) for f in(523,494,440,392)])*.6}
G={'stamp':.3,'click':.22,'plim':.11,'step':.12,'boing':.15,'swish':.13,'horn':.1,'horn2':.1,'key':.1,'pop':.1,'tada':.13,'over':.11,'zoom':.08}
for t,k in m['EV']:add(sfx,t,A[k](),G.get(k,.1))
b=TOT/m['BARS']/4;e=b/2
ch=[(110,(220,261.6,329.6)),(110,(220,261.6,329.6)),(146.8,(220,293.7,349.2)),(164.8,(207.7,246.9,329.6))]
mel=[440,0,523.3,440,659.3,0,523.3,0, 440,0,415.3,440,493.9,0,329.6,0, 587.3,0,523.3,493.9,440,0,349.2,0, 415.3,0,493.9,415.3,329.6,0,0,0]
S=m['S'];mudo=(S[8]-.1,S[9]-.05)
for i in range(m['BARS']*8):
  t=i*e;bar=i//8;s=i%8;root,tri=ch[bar%4]
  if mudo[0]<t<mudo[1]:
    if s%2==0:add(mus,t,sw(70,45,.12,14),.5)
    continue
  if s%4==0:add(mus,t,sq(root if s==0 else root*1.5*.5,e*1.5,7,.5),.34)
  if s%4==2:
    for f in tri:add(mus,t,sq(f*2,e*.6,16,.25),.07)
  if mel[i%32] and bar%8>=2:add(mus,t,sq(mel[i%32]*2 if 0 else mel[i%32],e*.8,9,.25),.13)
  if s in(0,4):add(mus,t,sw(120,45,.11,16),.4)
  if s in(2,6,7) or(bar%4==3 and s==5):add(mus,t,nz(.07,55,2),.1)
for i,s in enumerate(S):
  w=wave.open(f'v{i}.wav');add(vo,s,np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768)
k=12000;p=np.concatenate([vo[-k:],vo,vo[:k]]);env=np.clip(np.convolve((abs(p)>.01).astype(float),np.ones(k)/k,'same')[k:-k]*2.2,0,1)
bed=sfx*(1-.3*env)+mus*.36*(1-.5*env);a=vo*2.2+bed
v=env>.95;print('voz acima do fundo %.1f dB'%(20*np.log10((vo*2.2)[v].std()/bed[v].std())))
a=np.tanh(a*1.05);a*=.84/abs(a).max();print('emenda do loop',abs(a[0]-a[-1]))
w=wave.open('a.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((a*32767).astype(np.int16).tobytes())
