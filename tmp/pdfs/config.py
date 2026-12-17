from pathlib import Path
import re,json,fitz
root=Path('tmp/pdfs')
starts=[n+9 for n in [1,89,115,168,217,265,284,312,329,391,413,427,448]]
titles='Kinetic Theory of Gases|The Diffusion Approximation|Collisionless Plasmas|Collisions in Plasmas|Plasmas in Magnetic Fields|Instability Theory|Insulators|Quantum Liquids|Metals|The Diagram Technique for Non-equilibrium Systems|Superconductors|Kinetics of Phase Transitions'.split('|')
sp=[];sections=[]
for l in (root/'sections').read_text().splitlines():
 p,n,t=re.match(r'(\d+) §(\d+)\. (.*)',l).groups()
 sp.append(int(p));sections.append(t)
figpages=[60,64,74,76,85,88,133,146,150,155,157,176,213,223,234,238,242,244,244,249,249,280,287,289,290,291,304,353,353,375,376,426,426,444,447]
def collect():
 lines=[]
 pdf=fitz.open("Physical-Kinetics.pdf")
 for i in range(1,463):
  p=root/'txt'/f'{i:03}.tsv'
  out=[];line=None
  if p.exists():
   for l in p.read_text().splitlines()[1:]:
    v=l.split('\t')
    if len(v)!=12 or v[0]!='5':continue
    x,y,w,h=[int(k)*pdf[i-1].rect.width/1520 for k in v[6:10]]
    if v[2:5]!=line:out.append([x,y,x+w,y+h,v[11]])
    else:
     m=out[-1];m[0]=min(x,m[0]);m[1]=min(y,m[1]);m[2]=max(m[2],x+w);m[3]=max(m[3],y+h);m[4]+=' '+v[11]
    line=v[2:5]
  lines.append(out)
 (root/'lines.json').write_text(json.dumps(lines))
if __name__=='__main__':collect()
lines=json.loads((root/'lines.json').read_text())
def final(s):
 s=re.sub(r"('+)(_(?:\{[^{}]+\}|[a-zA-Z0-9]))(?= *\^)",r'\2\1',s)
 s=re.sub(r"(\\mathcal\{E\}|[pv])_(\d)'_\{(\\m(?:ax|in))\}",r"\1'_{\2\,\3}",s)
 s=re.sub(r'\\(?:text|mathrm|operatorname)\{(\\nabla[^{}]*)\}',r'\1 ',s)
 return s
_clean=final
def final(s):
 s=_clean(s)
 s=re.sub(r"('+)\s*\^(\{[^{}]+\}|\\[A-Za-z]+|[0-9A-Za-z*])",lambda m:"^{"+(r"\prime "*len(m[1]))+m[2].strip('{}')+"}",s)
 s=re.sub(r'(?<![a-zA-Z\\])d\s*(?=\\(?:cos|sin|ln|Gamma|mathscr|Phi|Delta|Theta|Pi|Sigma|bm|varepsilon|ell|bar|dot|hat)(?![A-Za-z]))',r'\\dd ',s)
 return s
def movenote(t,anchor,key):
 off=t.index('\\fn{'+key);start=off+3
 level=0
 for i in range(start,len(t)):
  level+=(t[i]=='{')-(t[i]=='}')
  if not level:break
 note=t[off:i+1]
 return (t[:off]+t[i+1:]).replace(anchor,anchor+note,1)
_base=final
def final(s):
 h={'THE BORN CASE':'The Born case','LONDON CASE':'London case','PIPPARD CASE':'Pippard case'}
 s=re.sub(r'^(?:[A-Z -]{5,})$',lambda m:r'\subsection*{'+h.get(m[0],m[0].capitalize())+'}',s,flags=re.M)
 s=re.sub(r'\\S\{\}\\S\{\}(\d+)-(?=\d)',r'\\S{}\\S{}\1--',s)
 return _base(s)
