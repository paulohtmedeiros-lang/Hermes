src=open('junta.py').read();exec(src[:src.index('SEG={')])
def tudo(i,cands,np_,conts,M):
  best=None
  for t in cands:
    for sp in(1.0,1.03):
      x=frase(t,sp);ss=sorted(sorted(sil(x),key=lambda a:a[0]-a[1])[:np_])
      if len(ss)<np_:continue
      ends=[a for a,_ in ss]+[len(x)-int(.04*R)]
      for e,c in zip(ends,conts):
        if c:x=sobe(x,e/R,c)
      h=ouvir(x,R);k=erros(T[i],h);print('  ',k,sp,h,[(round(a/R,2),round(b/R,2)) for a,b in ss],flush=True)
      if best is None or k<best[0]:best=(k,x,ss)
  _,x,ss=best;o=[];p=0;cuts=[]
  for a,b in ss:
    ke=b-a;ex=max(0,int(M*R)-ke);o+=[x[p:a+ke//2],np.zeros(ex)];cuts.append(round((sum(map(len,o))+ke//2)/R,3));p=a+ke//2
  o.append(x[p:]);x=np.clip(np.concatenate(o),-.98,.98);w=W.open(f'{OUT}v{i}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
  meta[i]=dict(d=len(x)/R,c=cuts);print(i,round(len(x)/R,2),cuts,ouvir(x,R))
tudo(1,["E tudo por causa de uma pergunta idiota! Lagosta nada... Ou anda?"],2,[None,SOBE,[(.3,0),(.18,3),(.03,3)]],.3)
tudo(11,["Então, quando você pedir uma lagosta. Lembra.","Então, quando você pedir uma lagosta... Lembra!"],1,[LEVE,[(.3,0),(.16,1.5),(.03,.5)]],.22)
json.dump(meta,open(OUT+'dur.json','w'));[print(i,round(m['d'],2),m['c'],ouvir(*ler(f'{OUT}v{i}.wav'))) for i,m in enumerate(meta)]
