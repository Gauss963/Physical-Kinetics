from config import *
import fitz,shutil
D=fitz.open('main.pdf');P=Path('proof')
toc=D.get_toc()
names=D.resolve_names()
def target(s):return names[s]['page']+1
index=toc[-1][2]
pg={1:1,2:4,3:5,4:6,5:6,6:7,7:toc[0][2],8:toc[0][2]+1,9:toc[1][2],457:index-1,462:len(D)}
for i in range(10,457):pg[i]=target('original.'+str(i-9))
for n in range(458,462):pg[n]=target('indexpage.'+str(n))
ranges=[]
for n in range(1,463):
 a=pg[n];b=pg.get(n+1,len(D)+1)
 if n<10 or n+1 in starts or n in (457,461,462):b-=1
 if n in (5,6,7):b=a+1
 if n==461:b=len(D)
 ranges.append([a,max(a,b)])
fig={}
for p in D:
 for b in p.get_text('dict',flags=0)['blocks']:
  for ln in b['lines']:
   m=re.fullmatch(r'Fig\. (\d+)', ''.join(s['text'] for s in ln['spans']).strip())
   if m:fig[int(m[1])]=p.number+1
assert sorted(fig)==list(range(1,36)),sorted(set(range(1,36))-set(fig))
for i,p in fig.items():
 a,b=ranges[figpages[i-1]-1]
 ranges[figpages[i-1]-1]=[min(p,a),max(p,b)]
def folio(i):
 return '扉頁 書目 版權 v vi vii ix x xi'.split()[i-1] if i<=9 else ('館藏條碼' if i==462 else str(i-9))
t=(root/'viewer').read_text().replace('Mechanics','Physical Kinetics').replace('199','462').replace('168 頁',str(len(D))+' 頁').replace("n>29?","n>9&&n<462?").replace('(n-29)','(n-9)')
t=t.replace('MAPDATA',json.dumps(ranges)).replace('FIGDATA',json.dumps(figpages)).replace('FIGNEW',json.dumps([0]+[fig[i] for i in sorted(fig)])).replace("for(let j=a;j<=b;j++)","if(n===462)$('r').textContent='館藏條碼，僅保留在原稿';else for(let j=a;j<=b;j++)")
cn='書前資料 目錄 序言 符號表 氣體動力論 擴散近似 無碰撞電漿 電漿中的碰撞 磁場中的電漿 不穩定性理論 絕緣體 量子液體 金屬 非平衡系統的圖解法 超導體 相變動力學 索引'.split()
opts=''.join(f'<option value="{n}">'+(str(k-3)+'　' if 4<=k<16 else '')+c+'</option>' for k,(n,c) in enumerate(zip([1,4,7,9]+starts+[458],cn)))
t=re.sub(r'<option value="1">.*?</select>',opts+'</select>',t,count=1)
t=re.sub('<span>圖版</span>.*?</nav>','<span>圖版</span>'+''.join(f'<a href="proof/plate{n}.png">{n}–{min(35,n+19)}</a>' for n in range(1,36,20))+'</nav>',t)
Path('compare.html').write_text(t)
(root/'ranges.json').write_text(json.dumps(ranges))
(P/'pages.tsv').write_text('scan\toriginal\tnew_first\tnew_last\n'+''.join('%d\t%s\t%d\t%d\n'%(i,folio(i),a,b) for i,(a,b) in enumerate(ranges,1) if i<462)+'462\t館藏條碼\t\t\n')
