from asr import *
T=pickle.load(open(D+'/../lag/takes.pkl','rb'))[0]
for i in range(12):print(i,'ROTEIRO:',T[i],'\n   ATUAL :',ouvir(*ler(f'{D}/../lag/v{i}.wav')))
for n in['faber','cadu','jeff']:
  m=piper(n);print('==',n)
  for i in(1,3,4,9):
    a=m.generate(T[i],0,1.0);x=np.array(a.samples);print(i,round(len(x)/a.sample_rate,2),ouvir(x,a.sample_rate))
