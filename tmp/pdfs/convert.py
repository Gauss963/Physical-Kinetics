from config import *
from bs4 import BeautifulSoup,NavigableString
import sys,collections
def tex(s):
 for a,b in [('§',r'\S{}'),('–','--'),('—','---'),('…',r'\dots{}'),('“',chr(96)*2),('”',"''"),('’',"'"),('‘',chr(96)),('&',r'\&'),('%',r'\%'),('#',r'\#'),('ﬁ','fi'),('ﬂ','fl'),('−','-'),('′',"'"),('\xad',''),('°',r'\textdegree{}'),('×',r'\(\times\)')]:s=s.replace(a,b)
 s=re.sub(r'"([^"]+)"',lambda m:chr(96)*2+m[1]+"''",s)
 s=re.sub(r'\b(i\.e\.|e\.g\.|cf\.|Fig\.|Figs\.) ',r'\1~',s)
 return re.sub(r'\\S\{\} +(?=\d)','\\'+'\\S{}',s)
def equation(s):
 s=s.strip().replace('−','-').replace('′',"'").replace(r'\varrho',r'\rho')
 s=re.sub(r'_\{(?:\\(?:text|mathrm)\{)?rot\}?\}',r'_{\\mathrm{RotationLabel}}',s)
 s=re.sub(r'_\{\\(?:text|mathrm)\{rot\}\}',r'_{\\mathrm{RotationLabel}}',s)
 for k,v in [('grad',r'\nabla '),('curl',r'\nabla\times '),('rot',r'\nabla\times '),('div',r'\nabla\cdot ')]:
  s=re.sub(r'(?:\\(?:operatorname|text|mathrm|mathbf)\{\s*'+k+r'\s*\}|(?<![a-zA-Z])\\?'+k+r'(?![a-zA-Z]))',lambda m:v,s)
 s=re.sub(r'\\(?:mathbf|boldsymbol)\{(\\[a-zA-Z]+)\}',r'\\bm{\1}',s)
 s=re.sub(r'\\(?:mathrm|text)\{\s*d\s*\}',r'\\dd ',s)
 s=re.sub(r'(?<![a-zA-Z\\])([cmprxvSeV]?)(d)(?=[a-zA-Z](?![a-zA-Z]{2})|\\(?:Omega|rho|varphi|phi|mathbf|tau|omega|alpha|theta|sigma|mathcal|varepsilon|lambda|chi|xi|psi|gamma|kappa|eta|beta|pi|nu|delta|mu|ell|zeta|epsilon)|\s*[\(\|]|\^\{?[234]|\}\{[cm]?d)',lambda m:(m[1]+r'\,' if m[1] else '')+r'\dd ',s)
 s=re.sub(r'(?<![a-zA-Z\\])e\^(?=\{?-?i(?![a-z]{2}))',r'\\e^',s)
 s=re.sub(r'(?<![a-zA-Z\\])i(?=\\(?:omega|pi|phi|mathbf|theta)|k[xzr]\b|\(\\omega)',r'\\ii ',s)
 s=s.replace(r'\quad \tag',r'\tag').replace(r'\mathbf{\dd ',r'\mathbf{d').replace(r'\cdot  ',r'\cdot ')
 s=re.sub(r'(?<![A-Za-z\\])d\s*(?=\\(?:cos|sin|ln|Gamma|mathscr|Phi|Delta|Theta|Pi|Sigma|bm|varepsilon|ell|bar|dot|hat)\b)',r'\\dd ',s)
 s=s.replace('RotationLabel','rot').replace(r'\dd ^',r'\dd^')
 return s.strip()
def span(t):
 if isinstance(t,NavigableString):return tex(str(t))
 if t.name=='br':return ' '
 if t.name=='math':
  e=equation(t.get_text())
  if e in [r'\dagger',r'\ddagger',r'\uparrow','†','‡']:return '†'
  if t.get('display')=='block':
   e=re.sub(r'\s*(?:\\[q]+uad\s*)?\((\d+(?:\.\d+)?[a-z]?)\)\s*$',r'\\tag{\1}',e)
   if r'\\' in e and r'\begin' not in e:
    e=re.sub(r'(\\tag{[^}]+})?$',lambda m:m[0],e)
    a,sep,b=e.partition(r'\tag')
    e=r'\begin{gathered} '+a+r' \end{gathered}'+sep+b
   return r'\['+e+r'\]'
  return '$'+e+'$' if e else ''
 s=''.join(span(a) for a in t.children)
 if t.name=='i':return r'\emph{'+s+'}'
 if t.name=='b' and s.isalpha() and len(s)==1:return r'$\mathbf{'+s+'}$'
 if t.name in ('sup','sub') and s not in ['†','‡',r'\S{}','¶']:return r'\text'+('superscript' if t.name=='sup' else 'subscript')+'{'+s+'}'
 return s
def figure(n):
 return r'\begin{figure}[htbp]'+'\n'+r'  \centering\input{figures/fig%03d}'%n+'\n'+r'  \caption{}\label{fig:%d}'%n+'\n'+r'\end{figure}'
def page(i):
 raw=(root/'pages'/f'{i:03}.html').read_text()
 if not raw.rstrip().endswith('</div>'):print(i,'truncated:',raw[-48:])
 d=BeautifulSoup(raw,'html.parser')
 body=[];notes=[];sec=0
 figs=[j+1 for j,p in enumerate(figpages) if p==i]
 innote=False;tailnote=False
 for b in d.find_all('div'):
  label=b.get('data-label')
  s=span(b).strip()
  if i in starts and label=='Text' and not body:s=re.sub(r'^[A-Z]{2,}\b',lambda m:r'\lead{'+m[0].title()+'}',s)
  if not s or label in ['Page-Header','Page-Footer','Image','Picture','Figure','Diagram']:continue
  if label=='Text' and re.match(r'^[‡†¶]',s) and int(b.get('data-bbox','0 0').split()[1])>720:tailnote=True
  if tailnote:label='Footnote'
  s=re.sub(r'(?<!\\S\{\})\\S\{\}(?!\\S|\s*\d)', '†',s)
  if label=='Caption' or re.fullmatch(r'Fig\.\s*\d+\.?',s,re.I):
   if not figs or s.startswith('('):continue
   s=figure(figs.pop(0))
  elif label=='Footnote' or innote and label in ('Equation-Block','Text'):
   innote=True
   for part in re.split(r'(?=[†‡¶])',s):
    if not part.strip():continue
    if notes and part[0] not in '†‡¶':notes[-1]+='\n'+part
    else:notes.append(part.lstrip('†‡¶ '))
   continue
  elif label=='Section-Header' or re.match(r'^\\S\{\}\s*\d+\.',s) or s.upper() in ['PROBLEM','PROBLEMS']:
   if s.upper().strip('†‡. ')=='PROBLEMS':s=r'\problems'+('†' if '†' in s else '')
   elif s.upper().strip('†‡. ')=='PROBLEM':s=r'\par\medskip\centerline{\scshape Problem}\par\nobreak\smallskip'
   elif s.startswith(r'\S{}') or (i in sp and sections[min(sp.index(i)+sec,len(sp)-1)].lower() in s.lower() and not s.isupper()):
    if i not in sp:print(i,'section mismatch',s[:65]);body.append(s);continue
    s=r'\section{'+sections[min(sp.index(i)+sec,len(sp)-1)]+'}'+''.join(re.findall('[†‡]',s));sec+=1
   elif i in starts and not s.upper().startswith('PROBLEM'):continue
   else:print(i,'header?',s[:60])
  elif label not in ['Equation-Block','Text']:print(i,label,s[:50])
  innote=False
  s=re.sub(r'^(?:\\emph\{)?(?:PROBLEM\s+)?(\d+)\.\}?\s+(?=[A-Z$\\])',r'\\problem ',s,flags=re.I)
  s=re.sub(r'^(?:\\emph\{)?SOLUTION[\.:,]?\}?[:.]?\s*',r'\\solution ',s,flags=re.I) if re.match(r'^(?:\\emph\{)?(?:Solution|SOLUTION)\b[.:}]',s) else s
  s=re.sub(r'^(?:\\emph\{)?(?:Answer|ANSWER)[:.]\}?\s*',r'\\problemtitle{Answer.} ',s)
  if s:body.append(s)
 if i in sp and sec!=sp.count(i):print(i,'section',sec,body[0][:60] if body else None)
 if figs:print(i,'unplaced figures',figs);body.extend(figure(n) for n in figs)
 out=''
 for s in body:
  if out and not (s.startswith((r'\[',r'\begin{figure}')) or out.endswith((r'\]',r'\end{figure}'))):out+='\n'
  out+='\n'+s
 out=re.sub('[†‡¶](?: ?[†‡¶])+','†',out)
 k=len(re.findall('[†‡¶]',out))
 if k!=len(notes):print(i,'note count',k,len(notes))
 def foot(m):
  if notes:return r'\fn{'+notes.pop(0)+'}'
  return ''
 out=re.sub('[†‡¶]',foot,out)
 for n in notes:out+=r'\fn{'+n+'}'
 out=re.sub(r'\s+\\fn\{',lambda m:r'\fn{',out.strip())
 out=out.replace(r'\fn{}','')
 out=r'\origpage{'+str(i-9)+'}%\n'+out
 if i in starts:out=r'\chapter{'+titles[starts.index(i)]+'}\n'+out
 return out
if __name__=='__main__':
 for c in map(int,sys.argv[1:]):
  out=''
  for i in range(starts[c-1],starts[c]):
   if not (root/'pages'/f'{i:03}.html').exists():break
   body=page(i)
   if out and out.rstrip().endswith(('.',r'.\]','}')):out+='\n'
   if out.endswith('-\n') and body.split('\n')[1][:1].islower():out=out[:-2]+'%\n'
   out+='% Source PDF '+str(i)+'\n'+body+'\n'
  (root/f'chapter{c}.tex').write_text(out)
