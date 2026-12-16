"""Ep. 011 thumbnail v2: one focal point (fingertip drop), 2 big words + name."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W, H = 1280, 720
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
src = Image.open("illustrations/ep011/img/t1_fingertip_drop.jpg").convert("RGB")
sw, sh = src.size
# zoom on finger + drop (drop ~ (0.53,0.44)); place drop at ~66% x
z = 1.55
cw, ch = int(sw / z), int(sh / z)
dx, dy = 0.53 * sw, 0.44 * sh
x0 = int(dx - 0.66 * cw); y0 = int(dy - 0.50 * ch)
x0 = max(0, min(sw - cw, x0)); y0 = max(0, min(sh - ch, y0))
img = src.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.LANCZOS)
img = ImageEnhance.Contrast(img).enhance(1.12)
# darken left for text
grad = Image.new("L", (W, 1))
for x in range(W):
    t = max(0.0, 1 - x / (W * 0.62))
    grad.putpixel((x, 0), int(235 * t ** 1.3))
grad = grad.resize((W, H))
img = Image.composite(Image.new("RGB", (W, H), (6, 10, 12)), img, grad)
d = ImageDraw.Draw(img)
def fit(text, maxw, start):
    s = start
    while True:
        f = ImageFont.truetype(FONT, s)
        if d.textlength(text, font=f) <= maxw or s < 20: return f
        s -= 2
X = 60
name = "ELIZABETH HOLMES"
fn = fit(name, 640, 70)
d.text((X, 150), name, font=fn, fill=(79, 195, 200), stroke_width=3, stroke_fill=(0, 0, 0))
fb = fit("WORKED.", 640, 190)
for i, t in enumerate(["IT NEVER", "WORKED."]):
    y = 250 + i * int(fb.size * 1.0)
    d.text((X + 6, y + 8), t, font=fb, fill=(0, 0, 0))
    d.text((X, y), t, font=fb, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
img.save("thumbnails/ep011/ep011_thumbnail_v2.jpg", quality=92)
img.resize((320, 180), Image.LANCZOS).save("/tmp/thumb_small.jpg")
