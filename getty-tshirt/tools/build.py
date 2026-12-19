"""Build the mockup page: embeds the images in assets/ into source/design.src.html.

Usage (from the getty-tshirt folder):  python3 tools/build.py
Output: getty-tshirt.html
"""
import base64
from pathlib import Path

root = Path(__file__).resolve().parent.parent
assets = root / 'assets'


def data_uri(name, mime):
    return f'data:{mime};base64,' + base64.b64encode((assets / name).read_bytes()).decode()


html = (root / 'source' / 'design.src.html').read_text(encoding='utf-8')
for key, name, mime in [
    ('__CHARA__', 'chara2.webp', 'image/webp'),
    ('__RING__', 'ring_g.png', 'image/png'),
    ('__SIL_W__', 'sil_w.png', 'image/png'),
    ('__SIL_K__', 'sil_k.png', 'image/png'),
    ('__LOGO_W__', 'logo_w.png', 'image/png'),
    ('__LOGO_K__', 'logo_k.png', 'image/png'),
    ('__OFFICIAL_DARK__', 'andone-logo-on-dark-640.png', 'image/png'),
    ('__OFFICIAL_COLOR__', 'andone-logo-color-640.png', 'image/png'),
]:
    html = html.replace(key, data_uri(name, mime))
(root / 'getty-tshirt.html').write_text(html, encoding='utf-8')
print('wrote', root / 'getty-tshirt.html')
