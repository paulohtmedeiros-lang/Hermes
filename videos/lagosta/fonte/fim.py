from asr import *
m=json.load(open(D+'/../lag/meta.json')) if 0 else __import__('json').load(open(D+'/../lag/meta.json'))
x,r=ler('mix.wav');[print(i,ouvir(x[int((a-.1)*r):int((b+.1)*r)],r)) for i,(a,b) in enumerate(zip(m['S'],m['E']))]
