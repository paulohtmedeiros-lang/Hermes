import sherpa_onnx as s,numpy as np,wave,sys,pickle,os
D=os.path.dirname(os.path.abspath(__file__));W=D+'/sherpa-onnx-whisper-small/small-'
rec=s.OfflineRecognizer.from_whisper(W+'encoder.int8.onnx',W+'decoder.int8.onnx',W+'tokens.txt',language='pt',num_threads=4)
def ler(f):
  w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768,w.getframerate()
def ouvir(x,r):
  st=rec.create_stream();st.accept_waveform(r,np.concatenate([np.zeros(r//4),x,np.zeros(r//2)]).astype(np.float32));rec.decode_stream(st);return st.result.text.strip()
def piper(n):
  d=f'{D}/vits-piper-pt_BR-{n}-medium';v=s.OfflineTtsVitsModelConfig(model=f'{d}/pt_BR-{n}-medium.onnx',tokens=d+'/tokens.txt',data_dir=d+'/espeak-ng-data')
  return s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(vits=v,num_threads=4)))
