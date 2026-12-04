"""Featured image: python3 featured.py SHOT CROP(x0,y0,x1,y1) OUT_BASE TAG LINE1 LINE2 SUB1 [SUB2]
Writes OUT_BASE.webp and OUT_BASE.png (1200x630)."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
shot_p,crop,out,tag,l1,l2,*subs=sys.argv[1:]
crop=tuple(int(v) for v in crop.split(','))
W,H=1200,630; bg=(251,250,248); ink=(28,25,23); muted=(107,101,96); acc=(234,88,12)
im=Image.new('RGB',(W,H),bg)
glow=Image.new('L',(W,H),0); ImageDraw.Draw(glow).ellipse([-260,-300,520,300],fill=90); glow=glow.filter(ImageFilter.GaussianBlur(90))
im.paste(Image.new('RGB',(W,H),(255,232,214)),(0,0),glow)
B='/System/Library/Fonts/Supplemental/Arial Bold.ttf'; R='/System/Library/Fonts/Supplemental/Arial.ttf'
fB=lambda s:ImageFont.truetype(B,s); fR=lambda s:ImageFont.truetype(R,s)
shot=Image.open(shot_p).convert('RGB').crop(crop)
sw=640; shot=shot.resize((sw,int(shot.height*sw/shot.width)))
if shot.height>440: shot=shot.crop((0,0,sw,440))
x0,y0=560,max(60,(H-shot.height)//2)
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle([x0+10,y0+24,x0+sw+10,y0+shot.height+24],radius=22,fill=110); sh=sh.filter(ImageFilter.GaussianBlur(22))
im.paste(Image.new('RGB',(W,H),(120,100,90)),(0,0),sh)
mask=Image.new('L',shot.size,0); ImageDraw.Draw(mask).rounded_rectangle([0,0,shot.width,shot.height],radius=18,fill=255)
im.paste(shot,(x0,y0),mask); d=ImageDraw.Draw(im)
d.rounded_rectangle([60,64,104,108],radius=11,fill=acc); d.text((70,69),'R',font=fB(30),fill=(255,255,255))
d.text((116,74),'Rakazo Guide',font=fB(24),fill=ink)
tw=d.textbbox((0,0),tag,font=fB(18))[2]; d.rounded_rectangle([60,150,92+tw,186],radius=18,fill=(255,236,222)); d.text((76,158),tag,font=fB(18),fill=acc)
size=58
while max(d.textbbox((0,0),t,font=fB(size))[2] for t in (l1,l2))>470: size-=2
d.text((60,206),l1,font=fB(size),fill=ink); d.text((60,206+size+12),l2,font=fB(size),fill=acc)
y=372
for s in subs: d.text((60,y),s,font=fR(28),fill=muted); y+=38
d.text((60,560),'rakazo.org',font=fB(22),fill=ink)
im.save(out+'.webp',quality=88); im.save(out+'.png',optimize=True); print('saved',out)
