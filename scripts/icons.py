# Draws app icons: reference = red 書 on paper, vocab = paper 語 on red.
from PIL import Image, ImageDraw, ImageFont
import sys, os
F='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
def icon(ch, bg, fg, size, pad=0.0):
    im=Image.new('RGBA' if bg is None else 'RGB',(size,size),bg or (0,0,0,0)); d=ImageDraw.Draw(im)
    f=ImageFont.truetype(F,int(size*0.5*(1-pad)))
    b=d.textbbox((0,0),ch,font=f)
    d.text(((size-(b[2]-b[0]))/2-b[0],(size-(b[3]-b[1]))/2-b[1]),ch,font=f,fill=fg)
    # small underline mark, the red-pen signature
    w=size*0.18*(1-pad); y=size*0.5+size*0.5*(1-pad)/2+size*0.04
    d.rounded_rectangle([size/2-w/2,y,size/2+w/2,y+size*0.022],radius=size*0.011,fill=fg)
    return im
PAPER='#f7f6f3'; RED='#b23a2a'
for name,ch,bg,fg in [('reference','書',PAPER,RED),('vocab','語','#1d2b6b',PAPER)]:
    www=f'{name}/www'
    for s in (192,512): icon(ch,bg,fg,s).save(f'{www}/icon-{s}.png')
    icon(ch,bg,fg,512,pad=0.25).save(f'{www}/icon-maskable.png')
    os.makedirs(f'{name}/assets',exist_ok=True)
    icon(ch,bg,fg,1024).save(f'{name}/assets/icon-only.png')
    Image.new('RGB',(1024,1024),bg).save(f'{name}/assets/icon-background.png')
    fgim=icon(ch,None,fg,1024,pad=0.3)
    fgim.save(f'{name}/assets/icon-foreground.png')
    sp=Image.new('RGB',(2732,2732),bg); sp.paste(icon(ch,bg,fg,600),(1066,1066)); sp.save(f'{name}/assets/splash.png')
    sp.save(f'{name}/assets/splash-dark.png')
print('ok')
