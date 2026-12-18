import subprocess, io, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

FONT = '/home/claude/media/brand/fonts/SpaceGrotesk-VariableFont_wght.ttf'
SLATE = (0x3C, 0x4C, 0x59); TEAL = (0x5E, 0xBF, 0xB5); YEL = (0xF2, 0xA7, 0x1B)
CORAL = (0xF2, 0x63, 0x63); OFF = (0xF2, 0xEB, 0xEC); TITLE = (0x2F, 0x3D, 0x49)
UP = '/mnt/user-data/uploads/'
OUT = '/home/claude/work/m3/out/'
GLYPH = open('/home/claude/media/vinkla/herramientas/vinkla/glyph_a.txt').read()

_fc = {}
def font(size, w='Bold'):
    k = (size, w)
    if k not in _fc:
        f = ImageFont.truetype(FONT, size); f.set_variation_by_name(w.encode()); _fc[k] = f
    return _fc[k]

def hexc(c): return '#%02X%02X%02X' % c

def isotype(px, bg, a, tri):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1536" height="1536" viewBox="0 0 1536 1536">
<rect width="1536" height="1536" rx="75" fill="{hexc(bg)}"/>
<g transform="translate(198.832052 1204.615725)"><path fill="{hexc(a)}" d="{GLYPH}"/></g>
<polygon fill="{hexc(tri)}" points="1047.44,839.13 1220.89,740.02 1220.89,938.25"/></svg>'''
    p = subprocess.run(['rsvg-convert', '-w', str(px), '-h', str(px)], input=svg.encode(), capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(p)).convert('RGBA')

# wordmark from Identidad (7.png: teal + coral "a" on white) -> RGBA
_wm = None
def wordmark(width, body=TEAL, acc=CORAL):
    global _wm
    if _wm is None:
        im = np.array(Image.open('/home/claude/work/logos/7.png').convert('RGB')).astype(float)
        dist = 255 * 3 - im.sum(2)
        ys, xs = np.where(dist > 30)
        im = im[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        # coral vs teal: red channel high = coral
        alpha = np.clip((255 * 3 - im.sum(2)) / (255 * 3 - sum(TEAL)) * 255, 0, 255)
        is_coral = im[:, :, 0] > im[:, :, 1] + 30
        _wm = (alpha, is_coral)
    alpha, is_coral = _wm
    h, w = alpha.shape
    rgb = np.zeros((h, w, 3)); rgb[:] = body; rgb[is_coral] = acc
    # extend coral mask to anti-aliased edge of the "a": everything right of a's left x
    cx = np.where(is_coral.any(0))[0].min() - 2
    rgb[:, cx:] = acc
    im = Image.fromarray(np.dstack([rgb, alpha]).astype('uint8'), 'RGBA')
    return im.resize((width, int(h * width / w)), Image.LANCZOS)

def lockup(width, body=TEAL, acc=CORAL, sub_col=SLATE, omni=False):
    wm = wordmark(width, body, acc)
    if not omni: return wm
    f = font(int(wm.height * 0.52), 'Medium')
    gap = int(wm.height * 0.35)
    tw = int(f.getlength('OmniBrand'))
    c = Image.new('RGBA', (wm.width + gap * 2 + 3 + tw, wm.height), (0, 0, 0, 0))
    c.alpha_composite(wm, (0, 0))
    d = ImageDraw.Draw(c)
    x = wm.width + gap
    d.rectangle([x, int(wm.height * .2), x + 2, int(wm.height * .95)], fill=sub_col + (160,))
    d.text((x + 3 + gap, int(wm.height * .62)), 'OmniBrand', font=f, fill=sub_col, anchor='lm')
    return c

def wrap(text, f, maxw):
    lines = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split():
            t = (cur + ' ' + w).strip()
            if f.getlength(t) <= maxw: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
    return lines

def text_block(d, cx, y, text, f, fill, maxw, lh=1.18, anchor_x='c'):
    lines = wrap(text, f, maxw)
    step = int(f.size * lh)
    for ln in lines:
        if anchor_x == 'c': d.text((cx, y), ln, font=f, fill=fill, anchor='mt')
        else: d.text((cx, y), ln, font=f, fill=fill, anchor='lt')
        y += step
    return y

def hl_line(img, cx, y, text, f, fg, box, pad=(22, 10), anchor_x='c', radius=12):
    """highlighted line: box built on the font's cap-height/descender ink so text is centred and never leaves the box"""
    d = ImageDraw.Draw(img)
    l, t, r, b = d.textbbox((0, 0), text, font=f, anchor='lt')
    _, rt, _, rb = d.textbbox((0, 0), 'Hgpqy' + text, font=f, anchor='lt')
    w = r - l
    x0 = cx - w / 2 if anchor_x == 'c' else cx
    top = y + rt - pad[1]; bot = y + rb + pad[1]
    d.rounded_rectangle([x0 - pad[0], top, x0 + w + pad[0], bot], radius=radius, fill=box)
    d.text((x0 - l, y), text, font=f, fill=fg, anchor='lt')
    return bot + int(f.size * .22)

def plain_line(img, cx, y, text, f, fg, anchor_x='c'):
    d = ImageDraw.Draw(img)
    if anchor_x == 'c': d.text((cx, y), text, font=f, fill=fg, anchor='mt')
    else: d.text((cx, y), text, font=f, fill=fg, anchor='lt')
    asc, desc = f.getmetrics()
    return y + int((asc + desc) * 1.0)

def footer(img, cy, iso_cols, txt_col, cx=None, size=46, fsize=26):
    cx = img.width // 2 if cx is None else cx
    iso = isotype(size, *iso_cols)
    f = font(fsize, 'Bold'); t = 'RRSS | WEB | MARKETING | IA'
    tw = f.getlength(t); total = size + 18 + tw
    x = int(cx - total / 2)
    img.alpha_composite(iso, (x, int(cy - size / 2)))
    ImageDraw.Draw(img).text((x + size + 18, cy), t, font=f, fill=txt_col, anchor='lm')

def button(img, cx, cy, text, f, bg=CORAL, fg=(255, 255, 255)):
    d = ImageDraw.Draw(img)
    w = f.getlength(text) + 80; h = f.size + 40
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.rounded_rectangle([cx - w / 2, cy - h / 2 + 6, cx + w / 2, cy + h / 2 + 6], radius=h / 2, fill=(0, 0, 0, 50))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=h / 2, fill=bg)
    d.text((cx, cy), text, font=f, fill=fg, anchor='mm')

def card(img, photo, box, radius=28, pad=0, bg=(255, 255, 255), shadow=True):
    x0, y0, x1, y1 = box
    if shadow:
        sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
        ds.rounded_rectangle([x0, y0 + 10, x1, y1 + 10], radius=radius, fill=(0, 0, 0, 45))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    ph = ImageOps.fit(photo.convert('RGB'), (x1 - x0 - 2 * pad, y1 - y0 - 2 * pad), Image.LANCZOS)
    base = Image.new('RGBA', (x1 - x0, y1 - y0), bg + (255,))
    base.paste(ph, (pad, pad))
    m = Image.new('L', base.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, base.width - 1, base.height - 1], radius=radius, fill=255)
    img.paste(base, (x0, y0), m)

def fit_crop(photo, size, center=(0.5, 0.5)):
    return ImageOps.fit(photo.convert('RGB'), size, Image.LANCZOS, centering=center)

def save(img, name):
    img.convert('RGB').save(OUT + name, quality=93)
    print('ok', name)
