from config import *
s=(root/'chapter10.tex').read_text()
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
 raw=(root/'chapter10.tex').read_text().splitlines()[n-1]
 if raw not in s or s.count(raw)!=1:print('bad line',n,raw[:44]);return
 s=s.replace(raw,v(raw) if callable(v) else v)
line(159,r"""solve it by the Fourier method, and use the fact that $G^R(\omega,\mathbf p)$ cannot have a singularity in the upper half of the $\omega$-plane. This gives immediately
\[G^{(0)R}(\omega,\mathbf p)=[\omega-\epsilon(\mathbf p)+\mu+\ii 0]^{-1};\tag{92.22}\]
the function $G^{(0)A}(\omega,\mathbf p)$ is found from this, in accordance with (92.13), by simply taking the complex conjugate.

Lastly, (92.12) then gives
\[\begin{aligned}
 G^{(0)--}(\omega,\mathbf p)&=[\omega-\epsilon(\mathbf p)+\mu+\ii 0]^{-1}\pm 2\pi\ii n_p\delta(\omega-\epsilon+\mu)\\
 &=\mathrm P\,\frac{1}{\omega-\epsilon+\mu}+\ii\pi(\pm 2n_p-1)\delta(\omega-\epsilon+\mu).
\end{aligned}\tag{92.23}\]
Note that (92.22) is independent of the properties of the state (i.e.~of the distribution $n_p$) over which the averaging is carried out. This property of $G^{(0)R}$ (and of $G^{(0)A}$) is not in fact dependent on the homogeneity and stationarity of the state of the system, which were assumed in the derivation of (92.22): the function $G^{(0)R}(X_1,X_2)$ is necessarily dependent only on the difference $X_1-X_2$.

For an equilibrium system, $n_p$ in (92.21)--(92.23) is to be taken as the Fermi or Bose distribution function. The $G$ functions are then expressed in terms of $T$ and $\mu$; this achieves the change from averaging over a given stationary quantum state to averaging over the Gibbs distribution.
""")
def graph(k):
 return r'\[\vcenter{\hbox{\input{figures/eq'+k.replace('.','-')+r'}}}\tag{'+k+r'}\]'
for i,k in [(221,'93.4'),(223,'93.5'),(227,'93.6'),(231,'93.7'),(248,'93.12')]:line(i,graph(k))
for i,k in [(234,'93.8'),(238,'93.10'),(242,'93.11'),(249,'93.13'),(271,'94.1'),(291,'94.8 94.9'),(391,'95.12')]:line(i,lambda t:t+'\n'+'\n'.join(map(graph,k.split())))
edit(412,(r' $\gamma, \zeta$',''),('G^{++} has','G^{-+} has') if False else ('G^{++}$ has','G^{-+}$ has'))
edit(408,(r'\gamma',r'\vol'),(' i\\',' \\ii\\'),('i0','i0') if False else (r'\frac{i}',r'\frac{\ii}'))
line(117,lambda t:t.replace(r'\right\}',r'\right.').replace(r'\end{aligned}',r'\end{aligned}\right\}').replace('iG',r'\ii G'))
line(113,r'\[G_{12}^{--}=-G_{21}^{++*}.\tag{92.8}\]')
line(114,r'The functions $G^{-+}$ and $G^{+-}$ are themselves anti-Hermitian:')
line(115,r'\[G_{12}^{-+}=-G_{21}^{-+*},\quad G_{12}^{+-}=-G_{21}^{+-*}.\tag{92.9}\]')
line(360,r'\[n(t,\mathbf r,\mathbf p)=-\ii\int G^{-+}(X,P)\,\dd\omega/2\pi;\tag{95.8}\]')
edit(417,(r'L \rho_F',r'L p_F'),('the mixed','the mixed'))
edit(418,(r'\xi',r'\bm{\xi}'),(r'\mathbf{r}_1 - \mathbf{r}_2 =',r'\mathbf{r}_1 = \mathbf{r}_2 ='))
edit(419,(r'ip\Xi',r'\ii P\Xi'),(r'\xi_0, \xi)',r'\xi_0, \bm{\xi})'))
edit(409,(' SOLUTION. ','\n\n'+r'\solution '))
edit(417,(r'\rho(t, \mathbf{r}_1, \mathbf{r}_2)',r'\rho(t,\mathbf r_1,\mathbf r_2)'))
edit(417,(r'\rho(t,\mathbf r_1,\mathbf r_2)',r'\rho(t,\allowbreak\mathbf r_1,\mathbf r_2)'))
edit(400,(r'\dot{V}',r'\hat{V}'),('= i ',r'= \ii '))
edit(401,('i/T','1/T'),(r'\dot{V}',r'\hat{V}'),(r'\dot{x}',r'\hat{x}'),(r'\bar{x}_x',r'\bar{x}_s'),(r'-i\tau',r'-\ii\tau'),(r'-i\zeta',r'-\ii\zeta'))
edit(402,(r'\dot{H}T',r'\hat H/T'),(r'\dot{H}_0 T',r'\hat H_0/T'),('WT','1/T'),('int_0^T',r'int_0^\tau'),(r'\xi_s',r'\zeta_s'),(r'i\zeta_s',r'\ii\zeta_s'),(r'\langle T,',r'\langle T_\tau'),('operator $T$,',r'operator $T_\tau$'))
edit(403,('E_m/T','E_n/T'),('i0',r'\ii 0'),(r'i\zeta',r'\ii\zeta'),('i|',r'\ii|'),(r'\zeta_v',r'\zeta_s'),(r'e^{-\omega t}',r'\e^{-\ii\omega t}'))
line(84,r"""\[\begin{aligned}
\ii G_{\sigma_1\sigma_2}(X_1,X_2)
 &=\langle n|T\hat\Psi_{\sigma_1}(X_1)\hat\Psi^+_{\sigma_2}(X_2)|n\rangle\\
 &=\begin{cases}
 \langle n|\hat\Psi_{\sigma_1}(X_1)\hat\Psi^+_{\sigma_2}(X_2)|n\rangle,& t_1>t_2;\\
 \mp\langle n|\hat\Psi^+_{\sigma_2}(X_2)\hat\Psi_{\sigma_1}(X_1)|n\rangle,& t_1<t_2.
 \end{cases}
\end{aligned}\tag{92.1}\]""")
edit(405,(r'G^-$','G^{--}$'),(r'G_{12}^{\downarrow}',r'G_{12}^{+-}'),('G_{12}^- =','G_{12}^{-+} ='),('G_{12}^- &','G_{12}^{--} &'),('G_{12}^+ &','G_{12}^{++} &'),('iG',r'\ii G'),(r'\[i\{',r'\[\ii\{'))
page(405,lambda t:re.sub(r'\br(?=[,_])',r'\\mathbf r',t))
edit(406,(r'\[G^{-+} +',r'\[G^{--} +'),(r'G_{21}^R.',r'G_{21}^{R*}.'),('G^R &= G^{+-}', 'G^R &= G^{--}'),('G^A &= G^{--} - G^{++}', 'G^A &= G^{--} - G^{+-}'),('$G^+(',r'$G^{+-}('),('01}^{-+} G_{12}^{0--}', '01}^{-1} G_{12}^{(0)--}'))
edit(407,(r'\Delta',r'\nabla^2'),(r'\gamma',r'\vol'),('= i ',r'= \ii '),('-i ',r'-\ii '),(r'i\partial',r'\ii\partial'),('^{-1} *','^{-1*}'),(r'\{i[',r'\{\ii['))
page(409,lambda t:t[:t.index(r'\[')]+r"""\[\ii D^{+-}_{12}=\langle\hat\rho'_1\hat\rho'_2\rangle,\qquad
\ii D^{-+}_{12}=\langle\hat\rho'_2\hat\rho'_1\rangle,\tag{1}\]
where $\hat\rho'=\hat\rho'{}^+$ is the operator of the variable part of the density of the medium. Since this operator is self-conjugate, the functions (1) are related by
\[D^{+-}_{12}=D^{-+}_{21},\tag{2}\]
and they of course again have the property (92.9).

For a gas of non-interacting phonons (see SP 2 (24.10)),
\[\hat\rho'=\hat\rho'{}^+=\sum_{\mathbf k}\ii\left(\frac{\rho_0 k}{2u\vol}\right)^{1/2}
(\hat c_{\mathbf k}\e^{\ii(\mathbf k\cdot\mathbf r-ukt)}-
\hat c^+_{\mathbf k}\e^{-\ii(\mathbf k\cdot\mathbf r-ukt)}),\tag{3}\]
where $\rho_0$ is the unperturbed density and $u$ the speed of sound. Substituting (3) in (1) and changing from summation to integration, we have
\[\begin{aligned}
\ii D^{(0)-+}(t,\mathbf r)=\frac{\rho_0}{2u}\int\big\{&
 \langle\hat c^+_{\mathbf k}\hat c_{\mathbf k}\rangle\e^{\ii(\mathbf k\cdot\mathbf r-ukt)}\\
 &+\langle\hat c_{\mathbf k}\hat c^+_{\mathbf k}\rangle\e^{-\ii(\mathbf k\cdot\mathbf r-ukt)}
 \big\}\frac{k\,\dd^3k}{(2\pi)^3},
\end{aligned}\]
or, replacing the variable of integration $\mathbf k$ by $-\mathbf k$ in the second term and expressing the mean values in terms of the occupation numbers $N_{\mathbf k}$ of the phonon states,
\[\ii D^{(0)-+}(t,\mathbf r)=\int\frac{\rho_0k}{2u}
\{N_{\mathbf k}\e^{-\ii ukt}+(1+N_{-\mathbf k})\e^{\ii ukt}\}\e^{\ii\mathbf k\cdot\mathbf r}\frac{\dd^3k}{(2\pi)^3}.\]
The integrand (without the factor $\e^{\ii\mathbf k\cdot\mathbf r}$) is the Fourier component with respect to the coordinates. Expansion with respect to time, also, gives
\[\ii D^{(0)+-}(\omega,\mathbf k)=\frac1u\pi\rho_0 k\{N_{\mathbf k}\delta(\omega-uk)+(1+N_{-\mathbf k})\delta(\omega+uk)\}.\tag{4}\]
For the function $D^{(0)+-}$ we have, according to (2),
\[D^{(0)+-}(\omega,\mathbf k)=D^{(0)-+}(-\omega,-\mathbf k).\tag{5}\]
Two further Green's functions are defined by
\[\ii D^{--}_{12}=\langle T\hat\rho'_1\hat\rho'_2\rangle,\qquad
\ii D^{++}_{12}=\langle\tilde T\hat\rho'_1\hat\rho'_2\rangle,\tag{6}\]
with
\[D^{--}_{12}=D^{--}_{21},\qquad D^{++}_{12}=D^{++}_{21}.\tag{7}\]
For non-interacting phonons, a similar calculation gives (cf.~SP 2, \S{}31, Problem)
\[\begin{aligned} D^{(0)--}(\omega,\mathbf k)&=-[D^{(0)++}(\omega,\mathbf k)]^*\\
 &=\frac{\rho_0 k}{2u}\left\{\left[\frac1{\omega-uk+\ii 0}-\frac1{\omega+uk-\ii 0}\right]\right.\\
 &\qquad\left.-2\pi\ii[N_{\mathbf k}\delta(\omega-uk)+N_{-\mathbf k}\delta(\omega+uk)]\right\}.
\end{aligned}\tag{8}\]
In accordance with (7), $D^{(0)--}(\omega,\mathbf k)=D^{(0)--}(-\omega,-\mathbf k)$.

It follows from (8) that in the coordinate representation the function $D^{(0)--}(t,\mathbf r)$ satisfies the equation
\[\left(\frac{\partial^2}{\partial t^2}-u^2\nabla^2\right)D^{(0)--}(t,\mathbf r)
=\rho_0\delta(t)\nabla^2\delta(\mathbf r),\tag{9}\]
which replaces (92.14) for the Green's functions of ordinary particles.

""")
edit(410,('G^-$','G^{--}$'),(r'\[iG_{12}',r'\[\ii G_{12}^{--}'),(r'\hat{\Psi}_{02}',r'\hat{\Psi}_{02}^+'),(r'\hat{T}',r'\tilde{T}'),(r'\hat{V}(t)',r'\hat{V}_0(t)'))
edit(411,('U(t, r)',r'U(t,\mathbf r)'),('G_{3/2}^{0','G_{32}^{(0)'),('G_{13}^{0--}','G_{13}^{(0)--}'),('G_{13}^{0+-}','G_{13}^{(0)-+}'),('inutually','mutually'))
for i in (408,410,411):page(i,lambda t:re.sub(r'(?<![\\a-zA-Z])i(?=[ \\U(])',r'\\ii ',t))
line(237,r'\[\ii G_{12}^{(1)--}=\int\{\ii G_{13}^{(0)--}\ii G_{32}^{(0)--}(-\ii U_3)+\ii G_{13}^{(0)-+}\ii G_{32}^{(0)+-}\ii U_3\}\,\dd^4X_3.\tag{93.9}\]')
edit(412,('functions $G$ is given','functions $G^{--}$ is given'))
edit(413,('G^-$','G^{--}$'),('G^{(0)+}','G^{(0)-+}'))
line(274,r"""\[\begin{aligned}
G_{12}^{--}=G_{12}^{(0)--}+\int\big\{&
 G_{14}^{(0)--}\Sigma_{43}^{--}G_{32}^{--}+G_{14}^{(0)-+}\Sigma_{43}^{++}G_{32}^{+-}\\
 &+G_{14}^{(0)-+}\Sigma_{43}^{+-}G_{32}^{--}+G_{14}^{(0)--}\Sigma_{43}^{-+}G_{32}^{+-}\big\}\,\dd^4X_3\,\dd^4X_4
\end{aligned}\tag{94.2}\]""")
edit(414,('G^- &','G^{--} &'),(r'\Sigma_{14}',r'\Sigma_{34}'),(r'by $\Sigma$, $\Sigma^{++}$, $\Sigma^{--}$',r'by $\Sigma^{--}$, $\Sigma^{++}$, $\Sigma^{-+}$'),('for $G$ as','for $G^{--}$ as'),('iG',r'\ii G'),(r'-i\Sigma',r'-\ii\Sigma'))
edit(415,(r'\Sigma_{45}',r'\Sigma_{43}'),('^{-1}*','^{-1*}'))
edit(416,('= G^{++} + G^{-+}', '= G^{+-} + G^{-+}'),(' - G^{--})',' - G^{+-})'))
edit(417,(r'\Sigma_4^A G_{12}^A \dd^4 X_1',r'\Sigma_{43}^A G_{32}^A \dd^4 X_3'),('01}^1','01}^{-1}'),('^R F_{12}','^R F_{32}'),('$G^+$ and $G^+$','$G^{-+}$ and $G^{+-}$'),(r'\delta_{m,n}',r'\delta_{\sigma_1\sigma_2}'))
edit(418,(r'\frac{1}{N}',r'\frac{1}{\mathcal N}'),(r'= N ',r'= \mathcal N '))
line(364,r'\[(\hat G_{02}^{-1*}-\hat G_{01}^{-1})G_{12}^{-+}=-\int(\Sigma_{13}^{--}G_{32}^{-+}+\Sigma_{13}^{-+}G_{32}^{++}+G_{13}^{-+}\Sigma_{32}^{++}+G_{13}^{--}\Sigma_{32}^{-+})\,\dd^4X_3.\tag{95.9}\]')
edit(419,('$-$ + component','$-+$ component'),('G_{12}^{-1}', 'G_{12}^{-+}'),('02}^{-1}', '02}^{-1*}'),(r'\Delta_1 - \Delta_2',r'\nabla_1^2 - \nabla_2^2'),(r'\frac{i}',r'\frac{\ii}'),('-i ',r'-\ii '))
line(381,r"""\[\begin{aligned}
C(n)&=-\int\{\Sigma^{-+}(G^{--}+G^{++})+(\Sigma^{--}+\Sigma^{++})G^{-+}\}\,\dd\omega/2\pi\\
&=\int\{-\Sigma^{-+}G^{+-}+\Sigma^{+-}G^{-+}\}\,\dd\omega/2\pi,
\end{aligned}\tag{95.10}\]""")
edit(420,(r'\[- - \frac{X_1}{2} ',r'\['),(r'\Sigma^-',r'\Sigma^{-+}'),(r'\Sigma^+',r'\Sigma^{+-}'),(r'i\Sigma',r'\ii\Sigma'))
page(420,lambda t:re.sub(r'\br(?=[_,$;)])|\bp(?=[;)])',lambda m:r'\mathbf '+m[0],t))
edit(421,(r'i\Sigma',r'\ii\Sigma'),('U(r)',r'U(\mathbf r)'))
s=re.sub(r'^(A CONSIDERABLE|A WIDE|THE|THIS|ACCORDING|FORMULAF) ',lambda m:r'\lead{'+m[1].replace('FORMULAF','FORMULAE').capitalize()+'} ',s,count=1,flags=re.M)
for a,b in [('resenblance','resemblance'),('coilscrew','corkscrew'),('derivedfrom','derived from'),('vanhshing','vanishing'),('caucels','cancels'),('pheromena','phenomena'),('sum over (g)',r'sum over $(g)$')]:
 s=s.replace(a,b)
s=re.sub(r'(?<![\\a-zA-Z_])e\^(?!\{\\prime|[0-9])',r'\\e^',s)
s=re.sub(r'(?<![\\a-zA-Z_])i(?=\\(?:delta|nu|sigma|epsilon|hbar|gamma|Omega|nabla|tau)\b)',r'\\ii',s)

Path('chapter10.tex').write_text(final(s))
