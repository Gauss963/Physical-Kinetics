import re
from pathlib import Path
d=Path('tmp/pdfs')
t='\n'.join((d/'txt'/f'{i:03}.txt').read_text() for i in [4,5,6]).replace('magnetoactive\nplasmas :','magnetoactive plasmas').replace('lon mobility','Ion mobility').replace(' gus',' gas').replace('magnetoaclive','magnetoactive').replace('plamas','plasmas').replace('iransport','transport').replace('Scund','Sound').replace('effecl','effect').replace('Electron—phonon','Electron--phonon').replace('superconductors, Limiting','superconductors. Limiting').replace('transitions, Coalescence','transitions. Coalescence').replace('Fokker-Planck','Fokker--Planck').replace('The H theorem',r'The \texorpdfstring{$H$}{H} theorem').replace('the A-point',r'the \texorpdfstring{$\lambda$}{λ}-point')
ov={18:77,27:115,45:181,61:265,91:391,96:413,97:419,98:424,102:441}
out=[]
for i,s in enumerate(re.findall(r'§ *[^.,]+[.,] *(.*)',t),1):
 v=re.fullmatch(r'(.*?)(?: +([0-9\]\)]+))?',s)
 n=ov[i] if i in ov else int(v[2])
 out.append(f'{n+9} §{i}. {v[1]}')
assert len(out)==103,len(out)
(d/'sections').write_text('\n'.join(out)+'\n')
