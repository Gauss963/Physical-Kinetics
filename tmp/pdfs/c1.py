from config import *
s=(root/'chapter1.tex').read_text()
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
 raw=(root/'chapter1.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
edit(10,('In Polyatomic','In polyatomic'))
edit(11,('$M$',r'$\mathbf{M}$'),(r'M_\xi^2/2I_3',r'M_\zeta^2/2I_3'),(r'$, $M_\xi$ are',r'$, $M_\zeta$ are'),(r'angular velocity $\Omega$',r'angular velocity $\bm{\Omega}$'))
page(12,lambda t:movenote(t,r'of the vector $\mathbf{M}$.','This expression').replace(r'\[f(t,',r'\[\int f(t,'))
edit(13,(r"other in a range $\dd \Gamma'_1",r'other in a range $\dd \Gamma_1'),(r"with $\Gamma$ and $\Gamma'_1",r"with $\Gamma$ and $\Gamma_1"))
edit(14,(r"f_{01}' \dd \Gamma'^T",r"f_{01}' \dd \Gamma^T"),(r'\times e^',r'\times \e^'))
edit(15,('$V$',r'$\mathbf{V}$'),(r"$\Gamma'$ or $\Gamma''$",r"$\Gamma^T$ or $\Gamma^{TP}$"),(r'$M \cdot n$',r'$\mathbf M \cdot \mathbf n$'),('$n$',r'$\mathbf n$'))
page(16,lambda t:movenote(t.replace(r'n, \dagger$',r'n$,'),r'i \rightarrow n$,','For large values').rstrip()+'\n')
edit(17,(r"w(\Gamma';",r"w(\Gamma', \Gamma'_1;"))
edit(19,(r"\mathbf{p}'; \mathbf{p}, \mathbf{p}_0",r"\mathbf{p}'_1; \mathbf{p}, \mathbf{p}_1"))
edit(20,(r'\log(e/f)',r'\log(\e/f)'),(r'\frac{e}{f}',r'\frac{\e}{f}'))
edit(21,(r'\log f / e',r'\log f / \e'),(")_w f",")w' f"),("_w("," w("))
edit(22,("f' f' ","f' f'_1 "),(r'\emph{H theorem}',r'\emph{$H$ theorem}'))
edit(23,(r'\nabla\cdot \rho \mathbf{V}',r'\nabla\cdot(\rho \mathbf{V})'))
edit(10,('THIS chapter',r'\lead{This} chapter'))
edit(24,(r'\overline{N\epsilon} \mathbf{v}',r'N\overline{\epsilon\mathbf{v}}'),(r"\overline{\mathbf{v}'^2}",r"\overline{v'^2}"))
edit(25,(r"v'(V \cdot v')",r"\mathbf v'(\mathbf V \cdot \mathbf v')"),(r'\overline{N\epsilon',r'N\overline{\epsilon'),(r'\[q = V(',r'\[\mathbf q = \mathbf V('),('$M$',r'$\mathbf M$'),(r'\mathcal{W}',r'\mathfrak{M}'))
edit(26,(r'\mathcal{W}',r'\mathfrak{M}'))
edit(27,(r"\chi' + \chi' -",r"\chi' + \chi'_1 -"))
edit(29,('$V =',r'$\mathbf{V} ='),(r'\partial V /',r'\partial \mathbf{V} /'),(r'\cdot V',r'\cdot \mathbf{V}'),(r'V \cdot \nabla s',r'\mathbf{V} \cdot \nabla s'),(r' v \cdot \nabla',r' \mathbf{v} \cdot \nabla'))
edit(31,("$q",r"$\mathbf q"),("$v$",r"$\mathbf v$"),("$g$",r"$\mathbf g$"),("$M$",r"$\mathbf M$"),(r"g \cdot",r"\mathbf g \cdot"),(r"$g(\Gamma)",r"$\mathbf g(\Gamma)"),(' q &=',r' \mathbf q &='),(r'\[q =',r'\[\mathbf q ='),(r'\int v ',r'\int \mathbf v '),(r'\epsilon v ',r'\epsilon \mathbf v '),(r'\cdot g ',r'\cdot \mathbf g '),(r'\[g = (v/v)',r'\[\mathbf g = (\mathbf v/v)'))
line(398,r'\[\mathbf g = \mathbf v g_1 + \mathbf M(\mathbf v\cdot\mathbf M)g_2 + (\mathbf v\times\mathbf M)g_3,\tag{7.9}\]')
edit(32,('(v, M)',r'(\mathbf v\cdot\mathbf M)'),('$M$',r'$\mathbf M$'),('$v$',r'$\mathbf v$'),('$g$ may',r'$\mathbf g$ may'),('$g_4M$',r'$g_4\mathbf M$'),(r'l \sim l/N',r'l \sim 1/N'))
edit(33,('$V$',r'$\mathbf V$'),(r'\nabla\cdot V',r'\nabla\cdot\mathbf V'),('c_t]', 'c_v]'))
edit(34,(r'\nabla\cdot V',r'\nabla\cdot\mathbf V'),('$M$',r'$\mathbf M$'),('$v$',r'$\mathbf v$'),(r'\sqrt{(mT)/\sigma}',r'\sqrt{mT}/\sigma'))
edit(35,('c_i = 3','c_v = 3'),(r'\rho_\beta',r'p_\beta'),(r'\mathbf{V}_',r'V_'),('c_r','c_v'),(r'\frac{1}{3}v_\beta',r'\frac{1}{3}vp'))
edit(36,(r'{a\beta',r'{\alpha\beta'),(r'\beta a}',r'\beta\alpha}'),(r'\delta a\beta',r'\delta\alpha\beta'),(r"q'_a",r"q'_\alpha"),('x_a$; cf.',r'x_\alpha$; cf.'))
edit(37,('v_a',r'v_\alpha'),(r'g_a p \dd',r'g_a \mathbf{p} \dd'),(r"w(\varphi' + \varphi_1)",r"w(\varphi' + \varphi'_1)"))
edit(39,(r'\[-v ',r'\[-\mathbf v '),('I(g),',r'I(\mathbf g),'))
line(572,r"\[I(\mathbf g) = \iint v_{\mathrm{rel}} f_{01}(\mathbf g' + \mathbf g'_1 - \mathbf g - \mathbf g_1) \dd^3p_1 \dd \sigma,\tag{10.2}\]")
line(581,r"\[\int_0^\infty \e^{-x} x^r S_r^s(x) S_r^{s'}(x) \dd x = \Gamma(r+s+1) \delta_{ss'}/s!.\tag{10.6}\]")
edit(40,('operator $I(g)',r'operator $I(\mathbf g)'),(r')e^{-\beta k',r')\e^{-\beta v'),('L_{r+s}^s','L_{r+s}^r'),(' e^x',r' \e^x'),('(e^{-x}',r'(\e^{-x}'),('{d^s}',r'{\dd^s}'),('f_0(v) S_{3/2}^1','f_0(v) S_{3/2}^l'))
edit(41,('sum_{i=1}','sum_{s=1}'),('a_i A_s','a_{ls} A_s'),('delta_{11}','delta_{l1}'),(r'+ F(\mathbf{v}_1)',r"+ F(\mathbf{v}'_1)"),('f_0 S_{3/2}^l','f_0 S_{3/2}^1'),('B_s S_{3/2}','B_s S_{5/2}'),('f_0(v) S_{3/2}', 'f_0(v) S_{5/2}'),('delta_{00}', 'delta_{l0}'),(r'\delta_{\alpha\beta}) S_{3/2}',r'\delta_{\alpha\beta}) S_{5/2}'))
edit(43,('\n||Formulae (1)--(6) are due to Chapman and Enskog.}', '}'),('PROBLEMS ||',r'\problems\fn{Formulae (1)--(6) are due to Chapman and Enskog.}'),("$v$, $v_1$, $v'$, $v_1$",r"$\mathbf v$, $\mathbf v_1$, $\mathbf v'$, $\mathbf v'_1$"))
line(646,r"""\[\begin{aligned}
\mathbf V &= \tfrac12(\mathbf v+\mathbf v_1)=\tfrac12(\mathbf v'+\mathbf v'_1),\\
\mathbf v_{\mathrm{rel}} &= \mathbf v-\mathbf v_1,\quad \mathbf v'_{\mathrm{rel}}=\mathbf v'-\mathbf v'_1,\\
v^2+v_1^2 &= 2V^2+\tfrac12 v_{\mathrm{rel}}^2,\\
\dd^3p\,\dd^3p_1 &= m^6\dd^3V\,\dd^3v_{\mathrm{rel}}.
\end{aligned}\]""")
line(650,r"\[\Delta(\mathbf v S_{3/2}^1)=\Delta(\beta v^2\mathbf v)=\beta[(\mathbf V\cdot\mathbf v'_{\mathrm{rel}})\mathbf v'_{\mathrm{rel}}-(\mathbf V\cdot\mathbf v_{\mathrm{rel}})\mathbf v_{\mathrm{rel}}].\]")
line(652,r"\[\tfrac23\beta^2[v_{\mathrm{rel}}^4-(\mathbf v_{\mathrm{rel}}\cdot\mathbf v'_{\mathrm{rel}})^2]V^2=\tfrac23\beta^2v_{\mathrm{rel}}^4V^2\sin^2\theta.\]")
line(662,r"\[\Delta(v_\alpha v_\beta-\tfrac13 v^2\delta_{\alpha\beta})=\tfrac12(v_{\mathrm{rel},\alpha}v_{\mathrm{rel},\beta}-v'_{\mathrm{rel},\alpha}v'_{\mathrm{rel},\beta}).\]")
edit(44,('directions of V,',r'directions of $\mathbf V$,'),('directions of $v_{rel}',r'directions of $\mathbf v_{rel}'),('_{rel}',r'_{\mathrm{rel}}'),(r'\int_0^x',r'\int_0^\infty'),('|s| = s','l = s'),(r'\sqrt{\pi \dd^2}',r'\sqrt{\pi}\,d^2'),(r'{\dd^2}',r'{d^2}'),('3.04T(m\\alpha)^{1/2}',r'3.04T(m\alpha)^{-1/2}'))
edit(45,('$f(p, x)',r'$f(\mathbf p, x)'),('$p = m_1v',r'$\mathbf p = m_1\mathbf v'),('momentum $p$',r'momentum $\mathbf p$'),("$p' = mv'$",r"$\mathbf p' = m\mathbf v'$"),("vectors $p$ and $p'$",r"vectors $\mathbf p$ and $\mathbf p'$"),(r'f(p, \theta, x) \dd p',r'f(p, \theta, x)p^2 \dd p'))
edit(46,(r'p v \cdot \nabla',r'p \mathbf v \cdot \nabla'),('direction of $p$',r'direction of $\mathbf p$'))
edit(47,(r'\sigma_1',r'\sigma_t'),(r'\sigma t(',r'\sigma_t('),('momentum $p',r'momentum $\mathbf p'),('$i$',r'$\mathbf i$'),(r'\[i = \int f v',r'\[\mathbf i = \int f \mathbf v'))
edit(48,(r'\sigma_i',r'\sigma_t'),('T/m_i','T/m_1'),(r'\[i = -ND',r'\[\mathbf i = -ND'),('diffusion flux $i =','diffusion flux $\\mathbf i ='))
edit(49,(r'\sim l/N',r'\sim 1/N'),('of gas $l$', 'of gas 1'),('$V$',r'$\mathbf V$'),(r'\[V =',r'\[\mathbf V ='),(r'resistance $\mathbf{f}$,',r'resistance $\mathbf{f}_r$'))
edit(50,(r'\mathbf{v} \mathbf{v} \sigma_t',r'\mathbf{v} v \sigma_t'))
edit(51,(r'\sigma_1 v^3',r'\sigma_t v^3'),(r'$\mu$',r'$\bm\mu$'),('$B$',r'$\mathbf B$'),('$H$',r'$\mathbf H$'))
edit(52,('momentum $M$ of',r'momentum $\mathbf M$ of'),(r'\mu = \gamma M',r'\bm\mu = \gamma\mathbf M'),('$B$',r'$\mathbf B$'),(r'\mu \times B',r'\bm\mu \times\mathbf B'),('vector $M$',r'vector $\mathbf M$'),(r'\dd M/',r'\dd\mathbf M/'),(r'\gamma B',r'\gamma\mathbf B'),(r'\times M;',r'\times\mathbf M;'),(r'\partial M',r'\partial\mathbf M'),(r'\dot{M}',r'\dot{\mathbf M}'),(r'\gamma M \times B',r'\gamma\mathbf M \times\mathbf B'))
edit(53,(r'\Omega',r'\bm{\Omega}'),(r'g \cdot \nabla T',r'\mathbf g \cdot \nabla T'),(r'$g(\Gamma)',r'$\mathbf g(\Gamma)'),(r'\Gamma \gamma_r',r'\Gamma,'),(r'e_{\alpha\beta} \gamma_\gamma',r'e_{\alpha\beta\gamma} b_\gamma'),(r'$e_{\alpha\beta}$',r'$e_{\alpha\beta\gamma}$'))
edit(54,(r'\kappa_1 \mathbf{b} \cdot \nabla T',r'\kappa_1 \mathbf{b}(\mathbf{b} \cdot \nabla T)'),('m v_a ',r'm v_\alpha '))
edit(55,(r'\quad (13.18) \end{aligned}',r'\end{aligned}\tag{13.18}'),('$q^',r'$\mathbf q^'))
edit(56,(r'b_ab_',r'b_\alpha b_'),(r'b_a\delta',r'b_\alpha\delta'),(r'b_\alpha,b_\beta + b_\beta,b_\alpha',r'b_{\alpha\gamma}b_\beta + b_{\beta\gamma}b_\alpha'),(r'\kappa_\gamma',r'\kappa_2'))
edit(57,('$q',r'$\mathbf q'),(r"w' f_0 [\chi^{(1)} \chi^{(1)} - \chi^{(1)} \chi^{(1)}]",r"w' f_{01} [\chi^{(1)\prime}\chi_1^{(1)\prime} - \chi^{(1)}\chi_1^{(1)}]"))
edit(58,('V_a',r'V_\alpha'),(r'{a\beta}',r'{\alpha\beta}'),('x_a',r'x_\alpha'))
edit(59,(r'\mathbf{x}_',r'x_'),(r'\nabla\cdot \mathbf{V} \cdot \nabla T',r'(\nabla\cdot \mathbf V)\cdot\nabla T'),('xv/V',r'x\nu/V'),(r'\rho v \partial V_x',r'\rho\nu \partial V_x'))
edit(61,('V_l','V_t'))
edit(62,(r'\sim l/N',r'\sim 1/N'),(r'T^{\frac{1}{2}}','T^2'))
line(1060,r'\[\mathbf v = -a\frac{\mathbf A+\mathbf n(\mathbf A\cdot\mathbf n)}{r}+b\frac{3\mathbf n(\mathbf A\cdot\mathbf n)-\mathbf A}{r^3},\]')
edit(64,('{R^2 - 1}','{R^2} - 1'),('$F$',r'$\mathbf F$'),('T = A$',r'T = \mathbf A$'),('$A$',r'$\mathbf A$'),('$n = r/r$',r'$\mathbf n=\mathbf r/r$'),('in $v$',r'in $\mathbf v$'),('$v = 0$',r'$\mathbf v = 0$'))
Path('chapter1.tex').write_text(final(s))
