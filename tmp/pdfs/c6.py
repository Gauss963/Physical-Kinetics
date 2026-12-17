from config import *
s=(root/'chapter6.tex').read_text()
def page(n,fn):
 global s
 m=re.search(r'% Source PDF '+str(n)+r'\n.*?(?=% Source PDF |\Z)',s,re.S)
 if m:s=s[:m.start()]+fn(m[0])+s[m.end():]
 else:print('NO PAGE',n)
def edit(i,*pairs):
 def replace(t):
  for x,y in pairs:
   if x not in t:print(i,'missing',x[:55])
   t=t.replace(x,y)
  return t
 page(i,replace)
def line(n,v):
 global s
 raw=(root/'chapter6.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
edit(278,(r'\int_{x+\ii \omega t}^{x+\ii \omega t}',r'\int_{-\infty+\ii\sigma}^{\infty+\ii\sigma}'),(r' e^{\ii kx}',r' \e^{\ii kx}'),(r' \quad ((2.3))',r'\tag{62.3}'))
edit(277,('SOI OTTON. ',r'\solution '))
Path('chapter6.tex').write_text(final(s))
