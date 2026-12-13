# Icono 2.2.5: el de la «opción C» con una flecha azul que sale de la hoja (python3 arrow.py; luego copiar icon-*.png a extension/icons/)
from PIL import Image, ImageDraw
import math
BLUE=(26,115,232,255); WHITE=(255,255,255,255)
base=Image.open('option-C-1024.png').convert('RGBA')
K=2; S=1024*K
P0,P1,P2=(560,480),(800,480),(860,300)
def bez(t): return ((1-t)**2*P0[0]+2*(1-t)*t*P1[0]+t*t*P2[0], (1-t)**2*P0[1]+2*(1-t)*t*P1[1]+t*t*P2[1])
dx,dy=P2[0]-P1[0],P2[1]-P1[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; px,py=-uy,ux
def head(extra):
    tipd=105+extra*1.4; back=70+extra*0.6; hw=115+extra*1.3
    tip=(P2[0]+ux*tipd,P2[1]+uy*tipd)
    return [tip,(P2[0]-ux*back+px*hw,P2[1]-uy*back+py*hw),(P2[0]-ux*back-px*hw,P2[1]-uy*back-py*hw)]
def layer(col, r, extra):
    im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i in range(400):
        x,y=bez(i/399*0.97); d.ellipse([(x-r)*K,(y-r)*K,(x+r)*K,(y+r)*K],fill=col)
    d.polygon([(x*K,y*K) for x,y in head(extra)],fill=col)
    return im.resize((1024,1024),Image.LANCZOS)
out=base.copy()
out.alpha_composite(layer(WHITE,38+30,30))
out.alpha_composite(layer(BLUE,38,0))
out.save('big.png')
for s in (16,32,48,128): out.resize((s,s),Image.LANCZOS).save(f'icon-{s}.png')
prev=Image.new('RGB',(460,220),(241,243,244)); pd=ImageDraw.Draw(prev); pd.rectangle([0,110,460,220],fill=(53,54,58))
for row in (0,1):
    x=20
    for s in (128,48,32,16):
        ic=Image.open(f'icon-{s}.png')
        if s==128: ic=ic.resize((96,96),Image.LANCZOS)
        prev.paste(ic,(x,row*110+55-ic.height//2),ic); x+=ic.width+30
prev.save('preview.png')
