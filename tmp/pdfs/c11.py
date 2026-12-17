from config import *
s=(root/'chapter11.tex').read_text()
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
 raw=(root/'chapter11.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
edit(422,(r'\mathbf{j}_','j_'),(r'\mathbf{A}_','A_'))
edit(423,(r'\frac{\Delta}{2m}',r'\frac{\nabla^2}{2m}'),(r'\mathbf{k}, (',r'\mathbf{k}\cdot ('))
edit(424,(r'\frac{I}',r'\frac{1}'))
edit(425,(r'\[j(',r'\[\mathbf j('),(r'\int p g',r'\int\mathbf p g'),(' A(',r' \mathbf A('),('$Ap^2',r'$\mathbf A p^2'),(r'\bar{\mathcal{G}}',r'\bar{\mathcal{F}}'),(r'\int_s ',r'\int '))
edit(427,(r'\bar{S}',r'\bar{\mathcal F}'),("i0'}","i0},"),(r']G^A(',r']G_-^A('),(r'- G^A(\omega'+"'",r'- G_-^A(\omega'+"'"))
s=s.replace(r'\xi_s',r'\zeta_s')
s=re.sub(r'(?<![\\a-zA-Z])i(?=[0({\\ |}])',r'\\ii ',s).replace(r'{ie}',r'{\ii e}').replace('iz)',r'\ii z)')
edit(428,(r'\epsilon_\ii',r'\epsilon_t'),(r'\mathbf{Q}','Q'))
edit(429,(r'\ii 0(2\pi\hbar)^3',r'\ii 0'),(r'e^{\dd T}',r'\e^{\epsilon/T}'),(r'\omega, k)',r'\omega, \mathbf k)'),(r'k \cdot v',r'\mathbf k \cdot\mathbf v'),(r'\[v =',r'\[\mathbf v ='),(r'\partial p = \eta p',r'\partial\mathbf p = \eta\mathbf p'),(r'c^2 k^3',r'c\hbar^3 k'))
edit(430,('{N, e','{N_s e'),(r'\frac{3}{4\pi}',r'\tfrac34\pi'))
edit(431,(r'\xi(\omega)',r'\zeta(\omega)'),('p F^2','p_F^2'),(r'\dd \eta, \dd \eta/',r'\dd \eta_+ \dd \eta_-/'))
edit(432,(r'\int_0^{-1}',r'\int_0^{\sim 1}'))
edit(433,(r'\epsilon T}',r'\epsilon/T}'))
edit(434,(r'v \cdot',r'\mathbf v \cdot'),(r'\sigma_l',r'\sigma_t'),(r'\[q =',r'\[\mathbf q ='),(r'\epsilon v \delta',r'\epsilon\mathbf v \delta'),('= -el/m',r'= -e\mathbf i/m'),('$i$',r'$\mathbf i$'),('back-ground','background'),(r'2.4\pi',r'2\cdot4\pi'))
page(434,lambda t:re.sub(r'(?<![\\a-zA-Z])(j|v_s|p(?=\\? *\\(?:cdot|delta)|\$))(?=[_;$ /,=])',r'\\mathbf \1',t))
s=re.sub(r'^(A CONSIDERABLE|A WIDE|THE|THIS|ACCORDING|FORMULAF) ',lambda m:r'\lead{'+m[1].replace('FORMULAF','FORMULAE').capitalize()+'} ',s,count=1,flags=re.M)
for a,b in [('resenblance','resemblance'),('coilscrew','corkscrew'),('derivedfrom','derived from'),('vanhshing','vanishing'),('caucels','cancels'),('pheromena','phenomena'),('sum over (g)',r'sum over $(g)$')]:
 s=s.replace(a,b)
s=re.sub(r'(?<![\\a-zA-Z_])e\^(?!\{\\prime|[0-9])',r'\\e^',s)
s=re.sub(r'(?<![\\a-zA-Z_])i(?=\\(?:delta|nu|sigma|epsilon|hbar|gamma|Omega|nabla|tau)\b)',r'\\ii',s)

Path('chapter11.tex').write_text(final(s))
