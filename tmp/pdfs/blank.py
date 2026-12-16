from pathlib import Path
import fitz,io
from PIL import Image
src=fitz.open('Physical-Kinetics.pdf')
p=src[456]
raw=src.xref_stream_raw(p.get_images()[0][0])
assert raw[572:574]==b'\xff\xd8' and raw[-4:]==b'\xff\xd9\xff\xd9'
im=Image.open(io.BytesIO(raw[:572]+raw[574:-2]))
assert im.getextrema()==((255,255),)*3
f=Path('tmp/pdfs/render/old/457.png')
im.convert('L').resize(Image.open(f).size).save(f)
print('original 457',im.size,im.getextrema())
