from config import *
from collections import Counter
out=[]
for c in range(1,13):
 s=Path(f'chapter{c}.tex').read_text()
 sec=sp.index(starts[c-1])
 for j,line in enumerate(s.splitlines(),1):
  if line.startswith('% Source PDF '):n=int(line.split()[-1])
  if line.startswith(r'\section'):sec+=1
  if re.search(r'\\(?:scshape Problem\}|problem\b|solution\b)|\b(?:[Ss][Oo][Ll][Uu][Tt][Ii][Oo][Nn]|[Pp][Rr][Oo][Bb][Ll][Ee][Mm]) [0-9]+\.\s+[A-Z]|\bSOLUTION\b|^(?:Answer|Solution|ANSWER)\.',line):
   print(f'P{sec} {n}:{j} {line[:58]}')
  for f,g in re.findall(r'\\\[(.*?)\\\]|\$(.+?)\$',line):
   t=f+g
   m=re.sub(r'\\(?:left|right|bigg?[lr]?|Bigg?[lr]?)\s*\.(?!\d)','',t)
   for a,b in [('(',')'),('[',']'),(r'\{',r'\}'),(r'\langle',r'\rangle')]:
    if m.count(a)!=m.count(b):
     out.append(f'B {c} {n}:{j} {a} {m}');break
   if re.search(r'(?:\\(?:grad|curl|rot|div)\b|\\\\[^&]*?\\\\&.*?\\\\&.*?\\\\&.*?\\\\&|\\tag.*?\\tag|[α-ωΑ-Ω]|\\dd\w|\\(?:text|mathrm)\{[Dd]iv|\\text\{[a-z]{10,}\})',m):out.append(f'L {c} {n}:{j} {m}')
print('\n'.join(out))
