from config import *
for i in range(2,13):
 f=root/f'c{i}.py'
 p=f.read_text().rsplit("\nPath('chapter",1)[0]
 add=r"""
s=re.sub(r'^(A CONSIDERABLE|A WIDE|THE|THIS|ACCORDING|FORMULAF) ',lambda m:r'\lead{'+m[1].replace('FORMULAF','FORMULAE').capitalize()+'} ',s,count=1,flags=re.M)
for a,b in [('resenblance','resemblance'),('coilscrew','corkscrew'),('derivedfrom','derived from'),('vanhshing','vanishing'),('caucels','cancels'),('pheromena','phenomena'),('sum over (g)',r'sum over $(g)$')]:
 s=s.replace(a,b)
s=re.sub(r'(?<![\\a-zA-Z_])e\^(?!\{\\prime|[0-9])',r'\\e^',s)
s=re.sub(r'(?<![\\a-zA-Z_])i(?=\\(?:delta|nu|sigma|epsilon|hbar|gamma|Omega|nabla|tau)\b)',r'\\ii',s)
"""
 if i==3:add+=r"""s=s.replace(r'\\ i \cdot 3',r'\\ \ii \cdot 3')
"""
 if i==9:add+=r"""s=s.replace(r'+ i \cdot 4',r'+ \ii \cdot 4').replace(r'\pi i \omega',r'\pi\ii\omega').replace(r'\pm i |',r'\pm\ii |')
"""
 if i==12:add+=r"""s=s.replace('_{min}',r'_{\min}')
"""
 f.write_text(p+add+f"\nPath('chapter{i}.tex').write_text(final(s))\n")
