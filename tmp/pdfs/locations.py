from config import *
from difflib import SequenceMatcher as SM
def norm(t):return re.sub('[^a-z]','',t.lower())
for j,n in enumerate(sp):
 title=norm(re.sub(r'\\texorpdfstring\{.*?\}\{(.*?)\}',r'\1',sections[j]))
 opts=[]
 for i in range(n-2,n+3):
  ls=lines[i-1]
  for h,(x,y,r,b,t) in enumerate(ls):
   if y<36 or h>len(ls)-2: continue
   for a in [t,t+ls[h+1][-1]]:
    if abs(len(norm(a))-len(title))<19:opts.append((round(SM(None,norm(a),title).ratio(),2),i,t[:63]))
 o=max(opts)
 if o[1]!=n or o[0]<.78:print(j+1,n,title[:34],o)
print('missing', [i+1 for i,t in enumerate(lines) if len(t)<9])
for i in [*dict.fromkeys(figpages)]:
 print(i,[(round(y),t[:19]) for x,y,r,b,t in lines[i-1] if len(t)<40 and re.search(r'f[il1][gc]',t,re.I)])
