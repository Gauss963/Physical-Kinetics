from config import *
s=(root/'chapter9.tex').read_text()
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
 raw=(root/'chapter9.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
line(926,lambda t:t.replace(r'\right\} \end{aligned}',r'\end{aligned}\right\}'))
line(148,lambda t:t.replace(r'\[',r'\[\begin{aligned} {}&').replace(r' \{(',r'\\&\quad\times\bigl\{(').replace(r'\}',r'\bigr\}').replace(r'\tag',r'\end{aligned}\tag'))
Path('chapter9.tex').write_text(final(s))
