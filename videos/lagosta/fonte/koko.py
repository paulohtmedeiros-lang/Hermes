import numpy as np,onnxruntime as ort,os
import espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path())
os.environ["ESPEAK_DATA_PATH"]=espeakng_loader.get_data_path()
try:EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
except AttributeError:pass
from misaki import espeak
EspeakWrapper.set_library(espeakng_loader.get_library_path())
D=os.path.dirname(os.path.abspath(__file__))+'/kokoro-multi-lang-v1_0'
g2p=espeak.EspeakG2P(language='pt-br')
tok={}
for l in open(D+'/tokens.txt',encoding='utf8'):
  a=l.rstrip('\n').rsplit(' ',1);tok[a[0]]=int(a[1])
se=ort.InferenceSession(D+'/model.onnx',providers=['CPUExecutionProvider']);IN=[(i.name,i.type,i.shape) for i in se.get_inputs()]
V=np.fromfile(D+'/voices.bin',dtype=np.float32).reshape(54,-1,1,256)
def fala(t,sid=43,speed=1.0,ph=None):
  ph=ph or g2p(t);ids=[tok[c] for c in ph if c in tok]
  st=V[sid][min(len(ids),V.shape[1]-1)] if np.ndim(sid)==0 else sum(w*V[i][len(ids)] for i,w in sid)
  f={IN[0][0]:np.array([[0]+ids+[0]],dtype=np.int64),IN[1][0]:st,IN[2][0]:np.array([speed],dtype=np.float32)}
  return se.run(None,f)[0].reshape(-1).astype(np.float64),24000
