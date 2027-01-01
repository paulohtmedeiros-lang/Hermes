from asr import *
import re,difflib
import contextlib
T=pickle.load(open(D+'/../lag/takes.pkl','rb'))[0]
nz=lambda s:re.sub(r'[^\w ]','',s.lower().replace('sessenta','60')).split()
def erros(t,h):
  return sum(max(q[2]-q[1],q[4]-q[3]) for q in difflib.SequenceMatcher(None,nz(t),nz(h)).get_opcodes() if q[0]!='equal')
def avalia(nome,f,TT=T):
  e=0;o=[]
  for i,t in enumerate(TT):
    x,r=f(t);h=ouvir(x,r);k=erros(t,h);e+=k
    if k or '?' in t:o.append(f'  {i} [{k}] {h}')
  print('==',nome,'erros',e);print('\n'.join(o),flush=True)
