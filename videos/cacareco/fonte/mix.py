import numpy as np,json,wave,sys
SR=44100;m=json.load(open('meta.json'));N=int(m['TOT']*SR);rs=np.random.RandomState(4)
sfx=np.zeros(N+SR*3);mus=np.zeros(N+SR*3);vo=np.zeros(N+SR*3)
def add(b,t,x,g=1):
  i=int(max(t,0)*SR)
  if i<N:b[i:i+len(x)]+=x[:len(b)-i]*g
def T(d):return np.arange(int(d*SR))/SR
def tone(f,d,dec,h=(1,.3,.1)):t=T(d);return sum(a*np.sin(2*np.pi*f*(k+1)*t) for k,a in enumerate(h))*np.exp(-t*dec)*np.minimum(1,t*400)
def noise(d):return rs.randn(int(d*SR))
def lp(x,w):return np.convolve(x,np.ones(w)/w,'same')
def click():x=noise(.012)*np.exp(-T(.012)*500);y=np.zeros(int(.09*SR));y[:len(x)]+=x;o=int(.065*SR);y[o:o+len(x)]+=x*.6;return y
def whoosh():t=T(.32);n=lp(noise(.32),14)*2.4;return n*np.sin(np.pi*t/.32)**2
def ding():return tone(784,.7,6)*.5+tone(1175,.7,7)*.35
def sweep(a,b,d):t=T(d);f=a*(b/a)**(t/d);return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.3*np.minimum(1,(d-t)*20)
def glitch():x=rs.randn(40).repeat(int(.16*SR/40));return x*.35
for t,k in m['EV']:
  if k=='click':add(sfx,t,click(),.3)
  elif k=='whoosh':add(sfx,t,whoosh(),.16)
  elif k=='ding':add(sfx,t,ding(),.17)
  elif k=='open':add(sfx,t,tone(520,.1,30)+np.pad(tone(780,.06,30),(int(.1*SR)-int(.06*SR),0)),.18)
  elif k=='card':add(sfx,t,lp(noise(.04),3)*np.exp(-T(.04)*110),.09)
  elif k=='key':add(sfx,t,lp(noise(.03),4)*np.exp(-T(.03)*170),.1+.05*rs.rand())
  elif k=='glitch':add(sfx,t,glitch(),.12)
  elif k=='rise':add(sfx,t,sweep(220,880,1.1),.05)
  elif k=='trash':add(sfx,t+.2,lp(noise(.7),5)*np.sin(np.pi*T(.7)/.7)*(rs.rand(int(.7*SR))>.5),.2)
  elif k=='crash':add(sfx,t,sweep(300,50,.5),.2);add(sfx,t,tone(55,1,4),.5)
  elif k=='off':
    for i,f in enumerate([784,622,523,392]):add(sfx,t+i*.17,tone(f,1.3,3),.2)
  elif k.startswith('draw'):
    d=float(k[5:]);x=lp(noise(d),9)*(.5+.5*np.sin(2*np.pi*7*T(d)))**2;add(sfx,t,x,.13)
# beat 92 bpm
q=60/92;st=q/4;end=next(t for t,k in m['EV'] if k=='off');cr=[t for t,k in m['EV'] if k=='crash'][0]
def kick():t=T(.28);return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))/3))*np.exp(-t*13)
def sn():return lp(noise(.16),2)*np.exp(-T(.16)*26)*.6+tone(190,.16,28)*.5
def hat():x=noise(.04);return (x-lp(x,5))*np.exp(-T(.04)*110)
bass=[110,110,87.31,98];arp=[[220,261.6,329.6],[220,261.6,329.6],[174.6,220,261.6],[196,246.9,293.7]]
i=0
while i*st<end:
  t=i*st+(st*.16 if i%2 else 0);s=i%16;b=(i//16)%4
  mute=cr-.1<t<cr+1.9
  if not mute and t>.9:
    if s in(0,7,10):add(mus,t,kick(),.85)
    if s in(4,12):add(mus,t,sn(),.5)
    if s%2==0:add(mus,t,hat(),.16)
    if s in(0,7,10):add(mus,t,tone(bass[b]/2,.34,5,(1,.4,.2)),.45)
  if not mute and s in(0,3,6,8,11,14):add(mus,t,tone(arp[b][(i//3)%3]*2,.35,9,(1,0,.33,0,.2)),.11)
  i+=1
for i,s in enumerate(m['S']):
  w=wave.open(f'v{i}.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768;r=w.getframerate()
  x=np.interp(np.arange(0,len(x)/r,1/SR),np.arange(len(x))/r,x);add(vo,s,x)
env=np.convolve((abs(vo)>.01).astype(float),np.ones(13000)/13000,'same');env=np.clip(env*2.2,0,1)
def save(n,x):
  x=x[:N];x=np.tanh(x*1.1);x*=.89/abs(x).max();fa=int(.25*SR);x[-fa:]*=np.linspace(1,0,fa)
  w=wave.open(n,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
bed=sfx*(1-.5*env)+mus*.34*(1-.6*env);a=vo*2.2
save('a_voz.wav',a+bed);save('a_sem.wav',sfx+mus*.34)
v=env>.95;print('voz acima do fundo: %.1f dB'%(20*np.log10(a[v].std()/bed[v].std())))
