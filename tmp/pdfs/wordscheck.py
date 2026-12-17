import re,glob,collections
fs=glob.glob('chapter*.tex')
def plain(s):
 s=re.sub(r'\\\[.*?\\\]',' ',s,flags=re.S)
 s=re.sub(r'\\[a-zA-Z]+',' ',s)
 return re.sub(r'\$.*?\$',' ',s)
alltext='\n'.join(open(f).read() for f in fs)
c=collections.Counter(re.findall(r"(?<![\\A-Za-z])[A-Za-z]+",plain(alltext)))
w=set(open('/usr/share/dict/words').read().lower().splitlines())
print(' '.join(k for k in c if k.islower() and len(k)>2 and k not in w and c[k]<4 and not any(re.sub(p,r,k) in w for p,r in [('s$',''),('d$',''),('es$',''),('ed$',''),('ing$',''),('ied$','y'),('ies$','y'),('ing$','e'),('ly$',''),('ing$',''),('isation','ization'),('ise','ize'),('our','or')])))
