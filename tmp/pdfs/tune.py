from pathlib import Path
q=Path('tmp/pdfs')
p=q/'convert.py'
s=p.read_text().replace(' for k,v in [',r''' s=re.sub(r'_\{(?:\\(?:text|mathrm)\{)?rot\}?\}',r'_{\\mathrm{RotationLabel}}',s)
 s=re.sub(r'_\{\\(?:text|mathrm)\{rot\}\}',r'_{\\mathrm{RotationLabel}}',s)
 for k,v in [''',1).replace(' return s.strip()',r''' s=re.sub(r'(?<![A-Za-z\\])d\s*(?=\\(?:cos|sin|ln|Gamma|mathscr|Phi|Delta|Theta|Pi|Sigma|bm|varepsilon|ell|bar|dot|hat)\b)',r'\\dd ',s)
 s=s.replace('RotationLabel','rot').replace(r'\dd ^',r'\dd^')
 return s.strip()''').replace("innote and label=='Equation-Block'","innote and label in ('Equation-Block','Text')").replace("  if not s or label",r"""  if i in starts and label=='Text' and not body:s=re.sub(r'^[A-Z]{2,}\b',lambda m:r'\lead{'+m[0].title()+'}',s)
  if not s or label""").replace("r'\\S{}') or (i in sp",r"r'\S{}') or (i in sp")
p.write_text(s)
for n in range(1,13):
 f=q/f'c{n}.py'
 f.write_text('\n'.join(Path('../Electrodynamics of Continuous/tmp/pdfs/c16.py').read_text().splitlines()[:19]).replace('chapter16.',f'chapter{n}.')+"\nPath('chapter%d.tex').write_text(final(s))\n"%n)
