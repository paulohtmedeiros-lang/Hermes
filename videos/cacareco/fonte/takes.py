from voz import *
import parselmouth,pickle
T=["Em mil novecentos e cinquenta e nove, uma rinoceronte foi a mais votada pra vereador em São Paulo.","Sério!","O nome dela era Cacareco.","Ela era do zoológico do Rio, mas tava emprestada pro de São Paulo.","Só que o povo tava de saco cheio dos políticos.","Aí alguém teve uma ideia: e se a gente votar nela?","O voto era no papel, e a cidade encheu a urna de Cacareco.","Foram uns cem mil votos! Mais do que qualquer candidato humano.","Aí a Justiça foi lá e anulou tudo.","Mas um eleitor da época resumiu bem:","Melhor eleger um rinoceronte, do que um asno!"]
G=[[0,1],[2,3],[4,5],[6,7],[8],[9,10]]
def st(x,r,a,b):
  p=parselmouth.Sound(x.astype(np.float64),r).to_pitch_ac(0.01,70,pitch_ceiling=380);f=p.selected_array['frequency'];t=p.xs();return t,f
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
  for k in range(8):
    x,r=say(' '.join(T[i] for i in g),5,1.06,20);x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.13
    parts=[x]
    if len(g)==2:
      ex=len(x)*(len(T[g[0]]))/(len(T[g[0]])+len(T[g[1]])+ (0));c=[s_ for s_ in sil(x,r)]
      if g==[0,1]:c=c[-1:]  # Sério fica por ultimo
      if not c:continue
      s_=min(c,key=lambda s_:abs((s_[0]+s_[1])/2-ex)-.6*(s_[1]-s_[0]));parts=[x[:s_[0]+int(.04*r)],x[max(0,s_[1]-int(.03*r)):]]
    info=[]
    for p in parts:
      t,f=st(p,r,0,0);v=f>0;md=np.median(f[v]);end=f[v][-35:];info.append((round(len(p)/r,2),round(md),'fim max %+.1f ult %+.1f'%(12*np.log2(end.max()/md),12*np.log2(np.median(end[-6:])/md)),'var %.1f'%np.std(12*np.log2(f[v]/md))))
    out[gi,k]=(parts,r);print(gi,k,info)
pickle.dump((T,G,out),open('takes.pkl','wb'))
