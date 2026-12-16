from pathlib import Path
import fitz,os,subprocess,concurrent.futures
root=Path('tmp/pdfs')
(root/'txt').mkdir(exist_ok=True)
def one(n):
 dest=root/'txt'/('%03d'%n)
 if dest.with_suffix('.tsv').exists():return
 d=fitz.open('Physical-Kinetics.pdf')
 p=d[n-1];k=1520/p.rect.width
 data=p.get_pixmap(matrix=fitz.Matrix(k,k),colorspace=fitz.csGRAY).tobytes()
 subprocess.run(['tesseract','stdin',str(dest),'--dpi','265','--psm','6','txt','tsv'],input=data,check=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'})
 print(n,flush=True)
if __name__=="__main__":
 with concurrent.futures.ProcessPoolExecutor(3) as pool:list(pool.map(one,range(1,463)))
