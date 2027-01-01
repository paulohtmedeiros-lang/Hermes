import espeakng_loader as L,ctypes,wave,sys,json
lib=ctypes.CDLL(L.get_library_path())
rate=lib.espeak_Initialize(1,500,L.get_data_path().encode(),0)
buf=bytearray()
CB=ctypes.CFUNCTYPE(ctypes.c_int,ctypes.POINTER(ctypes.c_short),ctypes.c_int,ctypes.c_void_p)
def cb(w,n,e):
  if w and n>0: buf.extend(ctypes.string_at(w,n*2))
  return 0
c=CB(cb);lib.espeak_SetSynthCallback(c)
print('voice',lib.espeak_SetVoiceByName(b'pt-br'),rate)
lib.espeak_SetParameter(1,182,0);lib.espeak_SetParameter(3,38,0)
T=["Em 1959, uma rinoceronte foi a mais votada pra vereador em São Paulo.","Sério.","O nome dela era Cacareco.","Ela era do zoológico do Rio, emprestada pro de São Paulo.","O povo tava de saco cheio dos políticos.","Aí surgiu a ideia: e se a gente votar nela?","O voto era no papel. E a cidade encheu a urna de Cacareco.","Foram uns cem mil votos. Mais que qualquer candidato humano.","A justiça anulou tudo.","Mas um eleitor resumiu bem:","Melhor eleger um rinoceronte do que um asno."]
for i,t in enumerate(T):
  buf.clear();b=t.encode()
  lib.espeak_Synth(b,len(b)+1,0,1,0,1,None,None);lib.espeak_Synchronize()
  w=wave.open(f'v{i}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate);w.writeframes(bytes(buf));w.close()
  print(i,round(len(buf)/2/rate,2),t)
