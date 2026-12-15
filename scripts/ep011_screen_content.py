"""Ep. 011: put an incoming-message screen on the phone lying on the bench in d2b_bench_phone
(rule: no empty screens). Original kept as *_blank.jpg. The screen is seen almost edge-on, so the
content is shapes (a lit lock screen with one message card), not readable text."""
import os, sys
import numpy as np, cv2
from PIL import Image, ImageDraw

IMG = sys.argv[1] if len(sys.argv) > 1 else "illustrations/ep011/img"
name = "d2b_bench_phone"
src = os.path.join(IMG, name + ".jpg")
blank = os.path.join(IMG, name + "_blank.jpg")
if not os.path.exists(blank):
    os.rename(src, blank)
im = cv2.imread(blank)
quad = np.float32([[898, 837], [1188, 822], [1190, 831], [910, 853]])   # far-left, far-right, near-right, near-left (2048 px)

Wf, Hf = 1600, 760
flat = Image.new("RGB", (Wf, Hf), (120, 14, 20))
d = ImageDraw.Draw(flat)
for y in range(Hf):                      # dark red lock-screen wallpaper
    c = int(70 + 70 * y / Hf)
    d.line([(0, y), (Wf, y)], fill=(c, 10, 16))
d.rounded_rectangle([120, 230, Wf - 120, 520], 40, fill=(236, 236, 238))   # one incoming message
d.ellipse([160, 290, 300, 430], fill=(60, 110, 200))
for i, w in enumerate((900, 1150)):
    d.rounded_rectangle([340, 300 + i * 80, 340 + w, 340 + i * 80], 18, fill=(150, 152, 158))
d.rounded_rectangle([660, 60, 940, 120], 20, fill=(235, 220, 222))   # clock bar
flat = cv2.resize(np.array(flat)[:, :, ::-1], (320, 152), interpolation=cv2.INTER_AREA)
Wf, Hf = 320, 152

M = cv2.getPerspectiveTransform(np.float32([[0, 0], [Wf, 0], [Wf, Hf], [0, Hf]]), quad)
warp = cv2.warpPerspective(flat, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_LINEAR)
warp = cv2.GaussianBlur(warp, (0, 0), 0.8)
mask = np.zeros(im.shape[:2], np.uint8)
cv2.fillConvexPoly(mask, quad.astype(np.int32), 255)
mask = cv2.GaussianBlur(mask, (3, 3), 0).astype(np.float32)[..., None] / 255
out = im.astype(np.float32) * (1 - mask) + (warp.astype(np.float32) * 0.95 + 12) * mask
cv2.imwrite(src, np.clip(out, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
print("wrote", src)
