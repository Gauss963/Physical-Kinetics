from config import *
s=(root/'chapter12.tex').read_text()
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
 raw=(root/'chapter12.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
edit(437,('R_{mn}',r'R_{\min}'))
edit(439,(r'\sqrt{(\alpha/T)B(a_{cr})f_0(a_{cr})}',r'\sqrt{\alpha/T}\,B(a_{cr})f_0(a_{cr})'),(r'\Sigma \delta',r'\sum \delta'))
edit(440,(r'D\Delta c',r'D\nabla^2 c'),(r'\partial c(r)}{\partial r}',r'\partial c(r)}{\partial t}'),('_{macro}',r'_{\mathrm{macro}}'))
edit(441,('Dv^2',r"D{v'}^2"))
edit(442,('c_{0x}',r'c_{0\infty}'))
edit(444,(r'\frac{2\gamma}',r'\frac{27}'),(r'u - \frac{1}{2}',r'u - \frac{3}{2}'))
edit(446,(r'\frac{u^3 \exp',r'\frac{u^2 \exp'),(r'(\frac{1}{2}-u)^{1/3}',r'(\frac{3}{2}-u)^{11/3}'),('^{3.2}','^{3/2}'),(r'\bar{u} = a_',r'\bar{a} = a_'))
edit(447,(r'u < \frac{1}{2}',r'u < \frac{3}{2}'),('D_{ot}',r'D\sigma t'))
edit(449,(r'\dot{2}','2'),(r'\Delta',r'\nabla^2 '))
edit(450,('= T[2g','= T/[2g'))
edit(451,('z_y',r'z\nu'))
edit(452,(r'|^\gamma',r'|^{-\gamma}'),(r'^{-2\nu}',r'^{-z\nu}'),(r'\gamma |\nu|',r'\gamma/\nu z'))
edit(453,(r'\sqrt{n_0 \e^{i\Phi}}',r'\sqrt{n_0}\,\e^{\ii\Phi}'),(r'\rho_n) \approx',r'\rho_n)} \approx'),(r'\rho_p)}}',r'\rho)}'),('$v_s',r'$\mathbf v_s'),(r'\right)_s',r'\right)_S'))
edit(454,(r'i\kappa',r'\ii\kappa'),('k^2 f','k^z f'))
edit(456,(r'\nu_z',r'\nu z'))
s=s.replace('_{cr}',r'_{\mathrm{cr}}')
s=re.sub(r'^(A CONSIDERABLE|A WIDE|THE|THIS|ACCORDING|FORMULAF) ',lambda m:r'\lead{'+m[1].replace('FORMULAF','FORMULAE').capitalize()+'} ',s,count=1,flags=re.M)
for a,b in [('resenblance','resemblance'),('coilscrew','corkscrew'),('derivedfrom','derived from'),('vanhshing','vanishing'),('caucels','cancels'),('pheromena','phenomena'),('sum over (g)',r'sum over $(g)$')]:
 s=s.replace(a,b)
s=re.sub(r'(?<![\\a-zA-Z_])e\^(?!\{\\prime|[0-9])',r'\\e^',s)
s=re.sub(r'(?<![\\a-zA-Z_])i(?=\\(?:delta|nu|sigma|epsilon|hbar|gamma|Omega|nabla|tau)\b)',r'\\ii',s)
s=s.replace('_{min}',r'_{\min}')

Path('chapter12.tex').write_text(final(s))
