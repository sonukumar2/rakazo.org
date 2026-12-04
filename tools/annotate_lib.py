import math, sys
from PIL import Image, ImageDraw, ImageFont
S, OUT = sys.argv[1], sys.argv[2]
C=(234,88,12); W=(255,255,255)
F=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 19)
def box(d,x,y,w,h,pad=6): d.rounded_rectangle([x-pad,y-pad,x+w+pad,y+h+pad],radius=10,outline=C,width=4)
def arrow(d,p1,p2,width=5):
    d.line([p1,p2],fill=C,width=width); a=math.atan2(p2[1]-p1[1],p2[0]-p1[0]); L=20
    d.polygon([p2,(p2[0]-L*math.cos(a-0.45),p2[1]-L*math.sin(a-0.45)),(p2[0]-L*math.cos(a+0.45),p2[1]-L*math.sin(a+0.45))],fill=C)
def label(d,x,y,t):
    bb=d.textbbox((0,0),t,font=F); w=bb[2]-bb[0]; h=bb[3]-bb[1]
    d.rounded_rectangle([x,y,x+w+28,y+h+20],radius=10,fill=C); d.text((x+14,y+10-bb[1]),t,font=F,fill=W)
def go(src,dst,items,crop=None):
    im=Image.open(f"{S}/{src}").convert('RGB'); ox=oy=0
    if crop: im=im.crop(crop); ox,oy=crop[0],crop[1]
    d=ImageDraw.Draw(im)
    for it in items:
        bx=it['box']; box(d,bx[0]-ox,bx[1]-oy,bx[2],bx[3])
        f=it['from']; t=it['to']; arrow(d,(f[0]-ox,f[1]-oy),(t[0]-ox,t[1]-oy))
        l=it['lab']; label(d,l[0]-ox,l[1]-oy,it['text'])
    im.save(f"{OUT}/{dst}",quality=86); print(dst, im.size)
