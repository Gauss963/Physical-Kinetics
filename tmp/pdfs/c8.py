from config import *
s=(root/'chapter8.tex').read_text()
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
 raw=(root/'chapter8.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
edit(322,(r'\partial r$',r'\partial\mathbf r$'),(r"\dd^3 p'_1",r"\dd^3 p'"))
edit(324,(r'\nabla\cdot q',r'\nabla\cdot\mathbf q'),(r'\[q = \langle \epsilon v',r'\[\mathbf q = \langle \epsilon\mathbf v'),('$i$',r'$\mathbf i$'),('$q$',r'$\mathbf q$'),(' i &=',r' \mathbf i &='),(' q &=',r' \mathbf q &='))
edit(325,(r'\bar{n}',r'\tilde{n}'),(r'\[i =',r'\[\mathbf i ='),(r'\partial p|',r'\partial\mathbf p|'))
edit(326,('$q$',r'$\mathbf q$'),(r'\[q =',r'\[\mathbf q ='),('epsilon_F i',r'epsilon_F\mathbf i'),(r'\int_{n_0 i}',r'n_{01}'),(r"(1 - n'_1)",r"(1 - n'_{01})"),(r'\bar{n}',r'\tilde{n}'))
edit(327,(r'\bar{n}',r'\tilde{n}'))
edit(328,(r'\partial r',r'\partial\mathbf r'),(r'v \cdot',r'\mathbf v \cdot'),(r'\epsilon_f',r'\epsilon_F'),(r'\int v ',r'\int\mathbf v '))
edit(329,(r'\int_x',r'\int_{-\infty}'),('$q =',r'$\mathbf q ='))
edit(330,(r'i\alpha',r'\ii\alpha'))
line(195,lambda t:t.replace('p_',r'\mathbf p_'))
edit(331,(r'\hbar)^2.',r'\hbar)^{12}.'),(r"\delta(p_1' + p_2' - p_1 - p_2",r"\delta(\mathbf p_1' + \mathbf p_2' - \mathbf p_1 - \mathbf p_2"),(r'\epsilon-\mu)T',r'\epsilon-\mu)/T'))
edit(332,('^{-x_1}',"^{-x'_1}"),('^{-x_2}',"^{-x'_2}"))
edit(333,('$v_s',r'$\mathbf v_s'),('$v_n',r'$\mathbf v_n'))
edit(334,(r'M \mathbf{v}_s^2','M v_s^2'))
edit(335,(r'\sum \rho_',r'\sum p_'),(r'\dot{\mathbf{i}}_',r'i_'),(r'\dot{\mathbf{i}}',r'\mathbf i'),(r'\partial p/\partial t',r'\partial\rho/\partial t'),(r'x_{\alpha}} \left\langle p_',r'x_{\beta}} \left\langle p_'))
for i in (333,335,336):page(i,lambda t:t.replace(r'\bar{\epsilon}',r'\tilde{\epsilon}'))
page(336,lambda t:re.sub(r'v_s(?!\^)',r'\\mathbf v_s',t.replace(r'$q$',r'$\mathbf q$').replace(r'\[q =',r'\[\mathbf q =').replace('v_n',r'\mathbf v_n').replace(r'\dd^3 \rho',r'\dd^3 p')))
edit(336,(r'\mathbf v_n$. Assuming',r'\mathbf v_s$. Assuming'),(r'\omega \mathbf v_n',r'\omega \mathbf v_s'),(r'\quad \mathbf v_n',r'\quad \mathbf v_s'),(r'\mathbf{v} \right)',r'\mathbf{v}_s \right)'),(r'\mathbf{v} \cdot \rho',r'\mathbf{v}_s \rho'),(r'u_0 \mathbf{k},',r'u_0 k,'))
edit(337,(r'{\rho u_0}',r'{p u_0}'),('$p$ and $k$',r'$\mathbf p$ and $\mathbf k$'),('eliminating $v$,','eliminating $\\mathbf v_s$'),(' - i0',r' - \ii 0'))
s=re.sub(r'^(A CONSIDERABLE|A WIDE|THE|THIS|ACCORDING|FORMULAF) ',lambda m:r'\lead{'+m[1].replace('FORMULAF','FORMULAE').capitalize()+'} ',s,count=1,flags=re.M)
for a,b in [('resenblance','resemblance'),('coilscrew','corkscrew'),('derivedfrom','derived from'),('vanhshing','vanishing'),('caucels','cancels'),('pheromena','phenomena'),('sum over (g)',r'sum over $(g)$')]:
 s=s.replace(a,b)
s=re.sub(r'(?<![\\a-zA-Z_])e\^(?!\{\\prime|[0-9])',r'\\e^',s)
s=re.sub(r'(?<![\\a-zA-Z_])i(?=\\(?:delta|nu|sigma|epsilon|hbar|gamma|Omega|nabla|tau)\b)',r'\\ii',s)

Path('chapter8.tex').write_text(final(s))
