import re,json,base64,os,sys,wave,numpy as np,sherpa_onnx as s
from sherpa_onnx.lib._sherpa_onnx import GenerationConfig
ST=os.environ['ST'];M=ST+'/model';os.makedirs(M,exist_ok=True)
if not os.path.exists(M+'/voice.bin'):
  v=open(ST+'/multi/package/voice.js').read();v=json.loads(v[v.index('{'):v.rindex('}')+1])
  for f,d in v['files'].items():
    b=b''.join(base64.b64decode(re.search(r'"([A-Za-z0-9+/=]+)"',open(ST+'/'+p.split('voice-')[1].replace('@0.1.1/','/package/')).read()).group(1)) for p in d['parts'])
    assert len(b)==d['size'],f
    open(M+'/'+f,'wb').write(b)
c=s.OfflineTtsConfig();m=c.model.supertonic
for k,f in dict(duration_predictor='duration_predictor.onnx',text_encoder='text_encoder.onnx',vector_estimator='vector_estimator.onnx',vocoder='vocoder.onnx',tts_json='tts.json',unicode_indexer='unicode_indexer.bin',voice_style='voice.bin').items():setattr(m,k,M+'/'+f)
c.model.num_threads=4
tts=s.OfflineTts(c)
def say(t,sid,speed=1.05,steps=16):
  g=GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=steps;g.extra={'lang':'pt'}
  a=tts.generate(t,g);x=np.array(a.samples);r=a.sample_rate
  e=np.convolve(abs(x),np.ones(400)/400,'same');i=np.where(e>.006)[0];x=x[max(0,i[0]-int(.03*r)):i[-1]+int(.06*r)];return x/abs(x).max()*.92,r
def save(f,x,r):
  w=wave.open(f,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(r);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
T=["Em mil novecentos e cinquenta e nove, uma rinoceronte foi a mais votada pra vereador em São Paulo.","Sério!","O nome dela era Cacareco.","Ela era do zoológico do Rio, emprestada pro de São Paulo.","O povo tava de saco cheio dos políticos.","Aí surgiu a ideia: e se a gente votar nela?","O voto era no papel. E a cidade encheu a urna de Cacareco.","Foram uns cem mil votos! Mais que qualquer candidato humano.","A Justiça anulou tudo.","Mas um eleitor resumiu bem:","Melhor eleger um rinoceronte do que um asno."]
