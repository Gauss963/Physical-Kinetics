from config import *
data=(root/'diagrams').read_text().strip().split('\n---\n')
nums=['93.4','93.5','93.6','93.7','93.8','93.10','93.11','93.12','93.13','94.1','94.8','94.9','95.12']
p=Path('main.tex').read_text().split(r'\begin{document}')[0]+r'\begin{document}\pagestyle{empty}'
for v,t in zip(nums,data,strict=True):
 f='figures/eq'+v.replace('.','-')
 Path(f+'.tex').write_text(t+'\n')
 p+=r'\[\vcenter{\hbox{\input{'+f+r'}}}\tag{'+v+r'}\]'+'\n'
 if v in ['93.13']:p+=r'\newpage'
(root/'dtest.tex').write_text(p+r'\end{document}')
