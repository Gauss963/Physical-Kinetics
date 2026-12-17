from config import *
from collections import Counter
import fitz, os, unicodedata
d=fitz.open('main.pdf'); old=fitz.open('Physical-Kinetics.pdf')
q=Path('proof')
assert len(d)==len(d) and len(old)==462
main=Path('main.tex').read_text()
assert re.findall(r'\\input\{chapter(\d+)\}',main)==[str(i) for i in range(1,13)]
assert r'\include{cover}' in main and 'tikzpicture' in Path('cover.tex').read_text()
assert not any(p.get_images() for p in d)
assert not any(re.search(r'Warning:|Missing character|Overfull|Underfull', f.read_text()) for f in [Path('main.log')]+[root/f'chapters/ch{i}.log' for i in range(1,13)])
assert all(Path('main.pdf').stat().st_mtime>=p.stat().st_mtime for p in [*Path('figures').glob('*.tex'),*Path('.').glob('*.tex')])
pages=json.loads((root/'ranges.json').read_text())
toc=d.get_toc()
assert [v for k,v,x in toc if k==1][2:-1]==titles
def norm(s):return re.sub(r'[^a-zA-Z0-9]','',unicodedata.normalize('NFKC',s)).lower()
for (k,v,x),sec,source in zip([e for e in toc if e[0]==2],sections,sp,strict=True):
 assert norm(v)==norm(re.sub(r'\\texorpdfstring\{.*?\}\{(.*?)\}',r'\1',sec)),(v,sec)
 assert pages[source-1][0]<=x<=pages[source-1][1],(sec,x,pages[source-1])
out=['chapter\tscan_first\tscan_last\tnew_first\tnew_last\tstandalone_pages\tsections\tequation_tags\tfigures\tproblems\tsolutions\tfootnotes']
figs=[];eqs=[];num=0
for i in range(1,13):
 p=Path(f'chapter{i}.tex');s=p.read_text();z=fitz.open(root/f'chapters/ch{i}.pdf')
 assert z.name and Path(z.name).stat().st_mtime>=p.stat().st_mtime
 a,b=starts[i-1],starts[i]-1
 l,r=pages[a-1][0],pages[b-1][1]
 assert list(map(int,re.findall(r'% Source PDF (\d+)',s)))==list(range(a,b+1))
 assert list(map(int,re.findall(r'\\origpage\{(\d+)\}',s)))==list(range(a-9,b-8))
 assert {x for x in z.resolve_names() if x.startswith('original.')}=={'original.'+str(n-9) for n in range(a,b+1)}
 assert [e[1] for e in z.get_toc()]==[e[1] for e in toc if l<=e[2]<=r],(i,l,r)
 if [x[2] for x in z.get_toc()]!=[e[2]-l+1 for e in toc if l<=e[2]<=r]:print("page offsets",i,[x[2] for x in z.get_toc()],[e[2]-l+1 for e in toc if l<=e[2]<=r])
 nums=list(map(int,re.findall(r'\\input\{figures/fig(\d+)\}',s)))
 assert nums==list(map(int,re.findall(r'\\label\{fig:(\d+)\}',s)))
 figs.extend(nums)
 assert all((Path('figures')/f'fig{f:03}.tex').stat().st_mtime<=Path(z.name).stat().st_mtime for f in nums)
 ps=s.count(r'\problem ')+s.count(r'\scshape Problem}')
 sols=s.count(r'\solution ')
 for part in s.split(r'\section{')[1:]:
  assert part.count(r'\problem ')+part.count(r'\scshape Problem}')==part.count(r'\solution ')
 assert ps==sols==sum(x.get_text().count('Solution.') for x in z)==sum(x.get_text().count('Solution.') for x in d[l-1:r])
 for k,chunk in re.findall(r'% Source PDF (\d+)\n(.*?)(?=% Source PDF |\Z)',s,re.S):
  for label in re.findall(r'\\tag\{([^}]+)\}',chunk):
   eqs.append((int(k),label))
 row=[i,a,b,l,r,len(z),len(z.get_toc())-1,s.count(r'\tag{'),len(nums),ps,sols,s.count(r'\fn{')]
 out.append('\t'.join(map(str,row)))
print('chapter checks passed',len(eqs))
assert figs==list(range(1,36))
assert all(r'\begin{tikzpicture}' in (Path('figures')/f'fig{f:03}.tex').read_text() for f in figs)
def captions(doc):
 return [(int(m[1]),p.number+1) for p in doc for m in re.finditer(r'^Fig\. (\d+)\s*$',p.get_text(),re.M)]
caps=captions(d)
assert [i for i,j in caps]==figs
assert all(pages[figpages[i-1]-1][0]<=j<=pages[figpages[i-1]-1][1] for i,j in caps)
idx=Path('index.tex').read_text().split('selectfont')[-1]
targets=Counter('original.'+s for s in re.findall(r'\\(?:iref\{|hyperlink\{original\.)(.*?)\}',idx))
links=[l for p in d[toc[-1][2]-1:] for l in p.get_links() if l.get('nameddest','').startswith('original.')]
assert targets==Counter(l['nameddest'] for l in links)
names=d.resolve_names()
for lnk in links:
 k=lnk['nameddest']
 assert names[k]['page']==lnk['page']
 if k.split('.')[1].isdigit():
  scan=int(k.split('.')[1])+9;lo,hi=pages[scan-1];assert lo<=lnk['page']+1<=hi
print('figures',len(caps),'index',len(links),'entries',idx.count(r'\entry{'))
words=[p.get_text('words') for p in d]
tags=[(j,w[4][1:-1]) for j,ws in enumerate(words,1) for w in ws if 12<=j<toc[-1][2]-1 and w[2]>523 and re.fullmatch(r'\(\d[\d.a-z]*\)',w[4])]
unused=set(range(len(tags)));missing=[]; hits=[]
for scan,label in eqs:
 a,b=pages[scan-1]
 pos=next((k for k in range(len(tags)) if k in unused and a<=tags[k][0]<=b and tags[k][1]==label),None)
 if pos is not None:
  unused.remove(pos);hits.append((scan,label,tags[pos][0]))
 else:missing.append((scan,label,a,b))
print('missing vertical edge tags',len(missing),missing[:14])
assert not missing
(q/'equations.tsv').write_text('scan\toriginal\ttag\tnew\n'+''.join(f'{i}\t{i-9}\t({v})\t{j}\n' for i,v,j in hits))
(q/'chapters.tsv').write_text('\n'.join(out)+'\n')
(q/'figures.tsv').write_text('figure\tscan\toriginal\tnew\ttex\n'+''.join(f'{i}\t{figpages[i-1]}\t{figpages[i-1]-9}\t{j}\tfigures/fig{i:03}.tex\n' for i,j in caps))
