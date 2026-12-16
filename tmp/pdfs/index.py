from config import *
out=[r'''\thispagestyle{empty}\null\clearpage
\titlespacing*{\chapter}{0pt}{8pt}{16pt}
\frontchapter{Index}
\begingroup
\setlength{\parindent}{0pt}
\setlength{\columnsep}{8mm}
\newcommand{\entry}[2]{\par\hangindent=\dimexpr#1em+1em\relax\noindent\hspace*{#1em}#2\par}
\newcommand{\iref}[1]{\hyperlink{original.#1}{#1}}
\centerline{\small\itshape Page numbers refer to the original edition. Select a number to open the corresponding text.}
\smallskip
\fontsize{10}{12.25}\selectfont\raggedright
\begin{multicols}{2}''']
prev=''
def ref(m):
 x=m[1]
 if m[2]:
  y=m[2]
  return r'\mbox{\iref{'+x+r'}--\hyperlink{original.'+x[:max(0,len(x)-len(y))]+y+'}{'+y+'}}'
 return r'\iref{'+x+'}'
for n in range(458,462):
 rows=(root/f'i{n}').read_text().splitlines()
 for j,row in enumerate(rows):
  l=row.lstrip()
  sub=len(row)-len(l)
  if not sub and prev!=l[0]:
   if prev:out.append(r'\smallskip\needspace{3\baselineskip}')
   prev=l[0]
  if j+1<len(rows) and len(rows[j+1])-len(rows[j+1].lstrip())>sub:out.append(r'\needspace{2\baselineskip}')
  if not j:out.append(r'\hypertarget{indexpage.'+str(n)+'}{}%')
  l=re.sub(r'(\d+)(?:[-–](\d+))?',ref,l).replace('–','--').replace('Notation x',r'Notation \hyperlink{original.xi}{x}').replace('λ',r'$\lambda$').replace('H theorem','$H$ theorem').replace('S-matrix','$S$-matrix')
  l=re.sub(r'\bsee(?: also| under)?\b',lambda m:r'\emph{'+m[0]+'}',l)
  out.append(r'\entry{'+str(sub)+'}{'+l+'}')
out+=['\\end{multicols}','\\endgroup']
Path('index.tex').write_text('\n'.join(out)+'\n')
