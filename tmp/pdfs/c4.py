from config import *
s=(root/'chapter4.tex').read_text()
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
 raw=(root/'chapter4.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
line(806,lambda t:t.replace(r'\[B',r'\[\begin{aligned} {}&B').replace(r' \times',r'\\&\quad\times').replace(r' + \frac{\gamma^2',r'\right.\\&\qquad\left. + \frac{\gamma^2').replace(r'\tag',r'\end{aligned}\tag').replace(r"\gamma''",r"\gamma'^2").replace(r"v\cdot v'",r"\mathbf v\cdot\mathbf v'"))
line(337,lambda t:t+'\n'+r'\[\vcenter{\hbox{\input{figures/eq46-2}}}\tag{46.2}\]')
edit(194,(r'q_a',r'q_\alpha'),(r'\epsilon_{n\beta}',r'\epsilon_{\alpha\beta}'),(r'\epsilon_i$ and $\epsilon_i',r'\epsilon_t$ and $\epsilon_l'),(r'\epsilon_i q',r'\epsilon_l q'),(r' ||\epsilon',r'/|\epsilon'),('||^2','|^2'),('_{Ru}',r'_{\mathrm{Ru}}'),('$q$',r'$\mathbf q$'),(r'q \cdot V',r'\mathbf q \cdot \mathbf V'),('$V$',r'$\mathbf V$'),('$v$',r'$\mathbf v$'),("$v'$",r"$\mathbf v'$"),("v - v'",r"\mathbf v - \mathbf v'"),("f(p + q)f'(p' - q) - f(p)f'(p')",r"f(\mathbf p + \mathbf q)f'(\mathbf p' - \mathbf q) - f(\mathbf p)f'(\mathbf p')"))
Path('chapter4.tex').write_text(final(s))
