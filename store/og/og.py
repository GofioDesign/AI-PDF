# Imagen social del repositorio (GitHub «Social preview», 1280×640) a partir de la marquesina del usuario.
#   python3 store/og/og.py  -> store/og/social-preview-1280x640.png
import os
from PIL import Image, ImageDraw, ImageFont
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.join(here, '..', '..')
BG = (0, 21, 232)
W, H = 1280, 640
im = Image.new('RGB', (W, H), BG)
m = Image.open(os.path.join(root, 'store', 'chrome', 'marquesina-1400x560.png')).convert('RGB')
mw = 1100; m = m.resize((mw, int(m.height * mw / m.width)), Image.LANCZOS)
im.paste(m, ((W - mw) // 2, 150))
d = ImageDraw.Draw(im)
F = '/usr/share/fonts/opentype/inter/'
title = ImageFont.truetype(F + 'InterDisplay-ExtraBold.otf', 76)
sub = ImageFont.truetype(F + 'Inter-SemiBold.otf', 34)
icon = Image.open(os.path.join(root, 'extension', 'icons', 'icon-128.png')).convert('RGBA').resize((96, 96), Image.LANCZOS)
t = 'IA → PDF · MD · IA'
tw = d.textlength(t, font=title)
x = (W - (tw + 96 + 24)) // 2
im.paste(icon, (int(x), 34), icon)
d.text((x + 96 + 24, 40), t, font=title, fill='white')
s = 'Guarda tus chats con IA en PDF o Markdown, o pásalos a otra IA'
d.text(((W - d.textlength(s, font=sub)) // 2, 576), s, font=sub, fill=(220, 228, 255))
im.save(os.path.join(here, 'social-preview-1280x640.png'), optimize=True)
print('OK')
