import re,glob,collections
for c in range(1,13):
 text=open(f'chapter{c}.tex').read()
 for i,t in enumerate(text.splitlines(),1):
  if '% Source' in t:scan=t.split()[-1]
  for m in re.findall(r'\$([^$]*)\$|\\\[(.*?)\\\]',t):
   s=''.join(m)
   for name,pat in [('d',r'(?<![a-zA-Z\\])d(?:[A-Za-z]{1,3}(?![A-Za-z])| ?\\(?:eta|epsilon|alpha|tau|theta|omega|mu|chi|rho|nu|phi|varphi|sigma|lambda|psi|zeta|xi|Omega|delta|mathbf|mathcal|gamma)(?![a-z]))'),('bad',r'(?<![\\a-zA-Z])(?:[a-ln-z]i(?:[A-Z]|\\)|i(?:\\[a-z]{4,}|0)|[0-9]\.[a-z]|[A-Z]\.\s*[a-z]|[a-z]\.\s*[a-z](?![a-z]))'),('rep',r'([a-zA-Z]_\{?[a-z0-9]\}?) - \1(?![\'_a-z0-9^])')]:
    for k in re.finditer(pat,s):
     print(name,c,scan,i,s[max(0,k.start()-12):k.end()+12])
