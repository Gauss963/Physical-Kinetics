from pathlib import Path
import fitz,cv2,numpy as np
p=fitz.open('Physical-Kinetics.pdf')
im=p[0].get_pixmap(clip=(92,494,143,543),matrix=fitz.Matrix(5,5),colorspace=fitz.csGRAY)
m=np.frombuffer(im.samples,dtype=np.uint8).reshape(im.height,im.width)
cv2.imwrite("tmp/pdfs/logo.png",m)
cs,_=cv2.findContours(cv2.threshold(m,160,255,cv2.THRESH_BINARY_INV)[1],cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)
out=['% Pergamon Press mark, vectorized from the inspection copy service.',r'\begin{tikzpicture}[x=.0066cm,y=-.0066cm]',r'\fill[even odd rule]']
for c in cs:
 if abs(cv2.contourArea(c))<7:continue
 pts=cv2.approxPolyDP(c,0.68,True)[:,0]
 out.append('--'.join(f'({x},{y})' for x,y in pts)+'--cycle')
Path('figures/imprint.tex').write_text('\n'.join(out)+';\n\\end{tikzpicture}\n')
