import pymupdf,io
from PIL import Image,ImageChops
for L in('vi','en'):
    for p,n in zip(pymupdf.open(f'figs_{L}.pdf'),['flow','screens','arch','market','pop']):
        i=Image.open(io.BytesIO(p.get_pixmap(dpi=220).tytes('png') if 0 else p.get_pixmap(dpi=220).tobytes('png'))).convert('RGB')
        b=ImageChops.difference(i,Image.new('RGB',i.size,'white')).getbbox();b=(max(0,b[0]-8),max(0,b[1]-8),b[2]+8,b[3]+8)
        i.crop(b).save(f'fig_{n}_{L}.png')
