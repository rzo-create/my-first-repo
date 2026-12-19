"""Official AND ONE logo -> transparent PNGs.
Removes the white ground (colour-to-alpha), drops the faint drop shadow, crops tight, upscales 2x.
Outputs:
  andone-logo-color.png       full colour, for light bodies
  andone-logo-on-dark.png     black parts turned white, colours kept, for dark bodies
  andone-logo-mask.png        one-colour shape (white), to tint any colour
"""
import os
from pathlib import Path
import numpy as np
_root = Path(__file__).resolve().parent.parent
os.chdir(_root / "logo")   # outputs land in getty-tshirt/logo
from PIL import Image, ImageFilter

src = Image.open(str(_root / 'originals' / 'andone-logo-official.jpg')).convert('RGB')
src = src.crop((270, 70, 1260, 1020))          # inside the grey frame line
src = src.resize((src.width * 2, src.height * 2), Image.LANCZOS)
a = np.asarray(src).astype(np.float32)

# colour to alpha against white
d = 255.0 - a
alpha = d.max(axis=2) / 255.0
# drop jpeg noise and the soft grey drop shadow (low-saturation, light)
sat = a.max(axis=2) - a.min(axis=2)
shadow = (alpha < 0.45) & (sat < 40)
alpha[shadow] = 0
alpha[alpha < 0.06] = 0
alpha = np.clip((alpha - 0.06) / 0.94, 0, 1)
safe = np.where(alpha > 0, alpha, 1)
rgb = 255.0 - d / safe[..., None]
rgb = np.clip(rgb, 0, 255)
# grey stamp shadow around the red ball: neutral, not-solid-black pixels near the ball -> gone
red = ((a[..., 0] - a[..., 1]) > 80).astype(np.uint8) * 255
rm = Image.fromarray(red, 'L')
small = rm.resize((rm.width // 4, rm.height // 4)).filter(ImageFilter.MaxFilter(19))
near = np.asarray(small.resize(rm.size)) > 0
grey = near & (sat < 45) & (a.min(axis=2) > 55)
alpha[grey] = 0

def save(rgb, alpha, name):
    out = np.dstack([rgb, alpha * 255]).astype(np.uint8)
    im = Image.fromarray(out, 'RGBA')
    im = im.crop(im.getbbox())
    pad = 24
    canvas = Image.new('RGBA', (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    canvas.paste(im, (pad, pad))
    canvas.save(name, optimize=True)
    return canvas.size

print('color', save(rgb, alpha, 'andone-logo-color.png'))
# dark version: near-neutral dark pixels (the black lettering) -> white
neutral = (sat < 60) & (rgb.max(axis=2) < 150)
dark = rgb.copy()
dark[neutral] = [246, 244, 238]
print('dark', save(dark, alpha, 'andone-logo-on-dark.png'))
white = np.full_like(rgb, 255)
print('mask', save(white, alpha, 'andone-logo-mask.png'))

# preview on several grounds
c = Image.open('andone-logo-color.png'); dk = Image.open('andone-logo-on-dark.png'); m = Image.open('andone-logo-mask.png')
W, H = c.size
pv = Image.new('RGB', (W * 3 // 2, H // 2))
for i, (im, bg) in enumerate([(c, (244, 243, 239)), (dk, (20, 20, 20)), (m, (28, 37, 65))]):
    t = Image.new('RGBA', (W, H), bg + (255,)); t.alpha_composite(im)
    pv.paste(t.convert('RGB').resize((W // 2, H // 2)), (i * W // 2, 0))
# pv.save('logo_preview.png')
