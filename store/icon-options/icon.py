# Icono 2.2.5: hoja con estrellas IA, bandas PDF (rojo) y MD (verde) del mismo
# ancho y flecha azul que sale de la hoja. python3 icon.py → icon-final-1024.png
# y extension/icons/icon-{16,32,48,128}.png
from PIL import Image, ImageDraw, ImageFilter
import math
exec(open('make.py').read().split("# A:")[0])  # S, colores, font, star, rounded_bg
GREEN=(46,158,72)
def base():
    im=rounded_bg((255,255,255),(236,241,250)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,S-1,S-1],radius=230,outline=(220,226,236),width=10)
    sh=Image.new('RGBA',(S,S),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([240,130,800,900],radius=60,fill=(26,60,120,60))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(26)),(0,16)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([230,120,790,890],radius=60,fill=WHITE,outline=(210,218,230),width=8)
    d.polygon([(640,120),(790,120),(790,270)],fill=(236,241,250)); d.polygon([(640,120),(640,270),(790,270)],fill=(205,220,245))
    star(d,400,300,115,BLUE); star(d,555,215,50,(100,160,245))
    f=font(136)
    for (y0,y1),txt,col in (((476,640),'PDF',RED),((672,836),'MD',GREEN)):
        d.rounded_rectangle([150,y0,700,y1],radius=38,fill=col)
        tw=d.textlength(txt,font=f); bb=d.textbbox((0,0),txt,font=f)
        d.text((425-tw/2,(y0+y1)/2-(bb[1]+bb[3])/2),txt,font=f,fill=WHITE)
    return im
K=2; P0,P1,P2=(575,385),(790,385),(850,225)
def bez(t): return ((1-t)**2*P0[0]+2*(1-t)*t*P1[0]+t*t*P2[0], (1-t)**2*P0[1]+2*(1-t)*t*P1[1]+t*t*P2[1])
dx,dy=P2[0]-P1[0],P2[1]-P1[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; px,py=-uy,ux
def head(e):
    tip=(P2[0]+ux*(100+e*1.4),P2[1]+uy*(100+e*1.4)); b=65+e*.6; hw=108+e*1.3
    return [tip,(P2[0]-ux*b+px*hw,P2[1]-uy*b+py*hw),(P2[0]-ux*b-px*hw,P2[1]-uy*b-py*hw)]
def layer(col,r,e):
    im=Image.new('RGBA',(S*K,S*K),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i in range(400):
        x,y=bez(i/399*.97); d.ellipse([(x-r)*K,(y-r)*K,(x+r)*K,(y+r)*K],fill=col)
    d.polygon([(x*K,y*K) for x,y in head(e)],fill=col)
    return im.resize((S,S),Image.LANCZOS)
out=base()
out.alpha_composite(layer((255,255,255,255),66,28))
out.alpha_composite(layer(BLUE+(255,),36,0))
out.save('icon-final-1024.png')
for s in (16,32,48,128): out.resize((s,s),Image.LANCZOS).save(f'../../extension/icons/icon-{s}.png')
prev=Image.new('RGB',(460,220),(241,243,244)); pd=ImageDraw.Draw(prev); pd.rectangle([0,110,460,220],fill=(53,54,58))
for row in (0,1):
    x=20
    for s in (128,48,32,16):
        ic=Image.open(f'../../extension/icons/icon-{s}.png')
        if s==128: ic=ic.resize((96,96),Image.LANCZOS)
        prev.paste(ic,(x,row*110+55-ic.height//2),ic); x+=ic.width+30
prev.save('preview-final.png')
