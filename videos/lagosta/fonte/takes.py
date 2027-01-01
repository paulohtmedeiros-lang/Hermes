from voz import *
import parselmouth,pickle
T=["Essa lagosta quase causou uma guerra!","E tudo por causa de uma pergunta idiota: lagosta nada, ou anda?","Anos sessenta. Barcos franceses vêm pegar lagosta no Nordeste.","E o Brasil falou: opa! Ela anda no nosso chão. Então ela é nossa!","Aí a França respondeu: não, não. Ela dá uns pulinhos. Então ela é peixe!","Aí alguém parou com essa palhaçada?","Não! A França mandou um navio de guerra.","E o Brasil mandou os dele! Canhão de verdade, por causa de lagosta.","Até que um oficial da Marinha brasileira soltou essa:","Se lagosta é peixe porque pula, então canguru é ave!","No fim, ninguém deu um tiro, e o navio francês foi embora.","Então, quando você pedir uma lagosta, lembra:"]
G=[[0,1],[2,3],[4],[5,6],[7],[8,9],[10,11]]
def sil(x,r):
  w=int(.01*r);e=np.array([np.sqrt((x[i:i+w]**2).mean()) for i in range(0,len(x)-w,w)]);q=e<.012;o=[];i=0
  while i<len(q):
    if q[i]:
      j=i
      while j<len(q) and q[j]:j+=1
      if j-i>=12:o.append((i*w,j*w))
      i=j
    else:i+=1
  return o
out={}
for gi,g in enumerate(G):
  for k in range(4):
    x,r=say(' '.join(T[i] for i in g),5,1.13,14);x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.13;parts=[x]
    if len(g)==2:
      ex=len(x)*len(T[g[0]])/(len(T[g[0]])+len(T[g[1]]));c=sil(x,r)
      if not c:continue
      s_=min(c,key=lambda s_:abs((s_[0]+s_[1])/2-ex)-.6*(s_[1]-s_[0]));parts=[x[:s_[0]+int(.04*r)],x[max(0,s_[1]-int(.03*r)):]]
    info=[]
    for p in parts:
      f=parselmouth.Sound(p.astype(np.float64),r).to_pitch_ac(0.01,70,pitch_ceiling=380).selected_array['frequency'];v=f[f>0];md=np.median(v);info.append((round(len(p)/r,2),round(md),'ult %+.1f'%(12*np.log2(np.median(v[-6:])/md)),'var %.1f'%np.std(12*np.log2(v/md)),[round((b-a)/r,2) for a,b in sil(p,r)]))
    out[gi,k]=(parts,r);print(gi,k,info)
pickle.dump((T,G,out),open('takes.pkl','wb'))
