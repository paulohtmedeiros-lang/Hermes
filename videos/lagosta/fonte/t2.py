from asr import *
from piper import PiperVoice,SynthesisConfig
import re,difflib,parselmouth
T=pickle.load(open(D+'/../lag/takes.pkl','rb'))[0]
nz=lambda s:re.sub(r'[^\w ]','',s.lower().replace('sessenta','60')).split()
for n in['faber','cadu','jeff']:
  v=PiperVoice.load(f'{D}/vits-piper-pt_BR-{n}-medium/pt_BR-{n}-medium.onnx');err=0;tot=0
  for i,t in enumerate(T):
    x=np.concatenate([c.audio_float_array for c in v.synthesize(t,SynthesisConfig(length_scale=1.0))]);r=v.config.sample_rate;h=ouvir(x,r)
    a,b=nz(t),nz(h);e=sum(max(q[2]-q[1],q[4]-q[3]) for q in difflib.SequenceMatcher(None,a,b).get_opcodes() if q[0]!='equal');err+=e;tot+=len(a)
    f=parselmouth.Sound(x.astype(np.float64),r).to_pitch_ac(0.01,70,pitch_ceiling=380).selected_array['frequency'];f=f[f>0];md=np.median(f)
    if e or i in(1,5):print(n,i,'erros',e,'|',h,'| fim %+.1f'%(12*np.log2(np.median(f[-8:])/md)))
  print('==',n,'erros',err,'de',tot,'tom',round(md),'var %.1f'%np.std(12*np.log2(f/md)))
