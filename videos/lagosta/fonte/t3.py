from ava import *
import koko
print(koko.IN);[print(koko.g2p(T[i])) for i in(1,2,9)]
print('faltam',{c for t in T for c in koko.g2p(t) if c not in koko.tok})
for n,sid in(('pf_dora',42),('pm_alex',43),('pm_santa',44)):avalia(n,lambda t:koko.fala(t,sid))
