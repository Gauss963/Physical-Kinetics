from pathlib import Path
from PIL import Image
import fitz
q=Path('tmp/pdfs');d=fitz.open(q/'test.pdf')
from PIL import ImageChops
def sheet(lst,w=710):
 cells=[]
 for i in lst:
  a=d[i-1].get_pixmap(matrix=fitz.Matrix(2.8,2.8));im=Image.frombytes('RGB',(a.width,a.height),a.samples)
  im=im.crop(ImageChops.invert(im).getbbox()); im.thumbnail((w-10,397));cells.append(im)
 h=max(a.height for a in cells)+12
 out=Image.new('RGB',(w*2,h*((len(lst)+1)//2)),'white')
 for i,v in enumerate(cells):out.paste(v,(i%2*w+(w-v.width)//2,i//2*h+5))
 out.save(q/'cut.png')
if __name__=='__main__':sheet([25,44,8,9],592)
