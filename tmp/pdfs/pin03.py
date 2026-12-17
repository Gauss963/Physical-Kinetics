from pathlib import Path
from PIL import Image, ImageStat, ImageChops
import re,fitz
for label,path in [('new','tmp/pdfs/chapters/book-all03.pdf'),('old','Physical-Kinetics.pdf')]:
 d=fitz.open(path)
 assert len(list(Path('proof',label).glob('*.png')))==len(d)
 for i,p in enumerate(d,1):
  img=Image.open(Path('proof',label,f'{i:03}.png'))
  if label=="old" and i==457:assert not ImageChops.invert(img).getbbox();continue
  z=1400/p.rect.height
  ref=p.get_pixmap(matrix=fitz.Matrix(z,z),colorspace=fitz.csGRAY if label=='old' else fitz.csRGB)
  assert img.size==(ref.width,ref.height) and img.tobytes()==ref.samples,(label,i)
  if label=='new' and i in [2,d.get_toc()[-1][2]-1]:assert not ImageChops.invert(img).getbbox()
  if label=='new' and i==1:
   ref=fitz.open('cover/Physical-Kinetics.pdf')[0].get_pixmap()
   z=Image.frombytes('RGB',(ref.width,ref.height),ref.samples)
   a=p.get_pixmap()
   diff=ImageStat.Stat(ImageChops.difference(z,Image.frombytes('RGB',(a.width,a.height),a.samples))).mean
   print('mean difference per channel to TikZ cover',diff,flush=True)
   assert max(diff)<0.1
 print(label,len(d),'pages pixel exact',flush=True)
