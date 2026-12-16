"""Ep. 011 thumbnail v3: Thomas (HF, Qwen-Image-Edit) large + Z-Image background + <=4 words. 16 Dec 2026."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
D='presenter/thumb_ep011/'; W,H=1280,720
F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
def bg(name, dark=0.75):
    b=Image.open(D+name).convert('RGB').resize((W,H),Image.LANCZOS)
    return ImageEnhance.Brightness(b).enhance(dark)
def thomas(img, name, h=820, x=None):
    t=Image.open(D+f'cut/thomas_{name}_cut.png').convert('RGBA')
    bb=t.getbbox(); t=t.crop(bb); s=h/t.height; t=t.resize((int(t.width*s),h),Image.LANCZOS)
    t=Image.merge('RGBA',[*ImageEnhance.Contrast(t.convert('RGB')).enhance(1.08).split(),t.split()[3]])
    x=W-t.width+40 if x is None else x
    img.paste(t,(x,H-h+110),t)
def text(img, lines, x=48, y=70, w=640):
    d=ImageDraw.Draw(img)
    for t,c in lines:
        s=220
        while d.textlength(t,font=ImageFont.truetype(F,s))>w: s-=2
        f=ImageFont.truetype(F,s)
        d.text((x+6,y+6),t,font=f,fill=(0,0,0))
        d.text((x,y),t,font=f,fill=c,stroke_width=5,stroke_fill=(0,0,0)); y+=int(s*1.08)
def leftfade(img):
    g=Image.new('L',(W,H)); gd=ImageDraw.Draw(g)
    for x in range(700): gd.line([(x,0),(x,H)],fill=int(150*(1-x/700)))
    return Image.composite(Image.new('RGB',(W,H),(5,8,10)),img,g)
WH=(255,255,255); RED=(255,52,52)
a=leftfade(bg('bg_camera_wall.png',0.9)); thomas(a,'shocked'); text(a,[('YOU CAN\'T',WH),('SEE',WH),('EVERYTHING.',RED)])
b=leftfade(bg('bg_blood_vial_screen.png',0.55)); thomas(b,'doubt'); text(b,[('NOT IN',WH),('THE FILM.',RED)],y=120)
c=leftfade(bg('bg_blood_vial_screen.png',0.55)); thomas(c,'shocked'); text(c,[('YOU CAN\'T',WH),('SEE',WH),('EVERYTHING.',RED)])
for n,im in zip('ABC',[a,b,c]):
    im.save(f'thumbnails/ep011/ep011_thumb_v3_{n}.jpg',quality=92)
sheet=Image.new('RGB',(3*W+40,H+20+3*94*3+40),(30,30,30))
for i,im in enumerate([a,b,c]):
    sheet.paste(im,(i*(W+20),0)); sm=im.resize((168,94),Image.LANCZOS).resize((504,282),Image.NEAREST); sheet.paste(sm,(i*(W+20),H+20))
sheet.save('/tmp/v3_sheet.jpg',quality=85)
