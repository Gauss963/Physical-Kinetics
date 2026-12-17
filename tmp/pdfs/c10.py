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
Path('chapter10.tex').write_text(final(s))
