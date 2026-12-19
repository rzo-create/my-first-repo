"""Build getty-alt.html from source/alt.src.html and the masks in assets/.
Usage (from the getty-tshirt/alt folder):  python3 tools/build_alt.py
"""
import base64, io
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent.parent
assets = root / 'assets'


def mask_uri(name):
    im = Image.open(assets / name)
    if im.mode != 'RGBA':  # grey mask -> white with that alpha (used as a CSS mask)
        m = im.convert('L')
        im = Image.new('RGBA', m.size, (255, 255, 255, 0))
        im.putalpha(m)
    buf = io.BytesIO()
    im.save(buf, 'PNG')
    return '"data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode() + '"'


html = (root / 'source' / 'alt.src.html').read_text(encoding='utf-8')
for key, name in (('__SKETCH__', 'alt_sketch.png'), ('__BCREAM__', 'alt_b_cream.png'), ('__BRED__', 'alt_b_red.png'), ('__LOGOMASK__', 'andone-logo-mask-640.png')):
    html = html.replace(key, mask_uri(name))
for key, name in (('__GEMMONO__', 'gemini-pose-mono.jpg'), ('__GEMCOLOR__', 'gemini-pose-color.jpg')):
    html = html.replace(key, 'data:image/jpeg;base64,' + base64.b64encode((assets / name).read_bytes()).decode())
(root / 'getty-alt.html').write_text(html, encoding='utf-8')
print('wrote', root / 'getty-alt.html')
