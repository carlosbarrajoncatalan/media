"""Vinkla reel kit (marzo 2027): textos centrados, cajas resaltadas, barridos de color, marca superior fija."""
import sys; sys.path.insert(0, '/home/claude/work/m3')
from mk import *
import numpy as np, os, wave, glob
from PIL import ImageFilter

RW, RH, FPS = 1080, 1920, 30
OUTV = '/home/claude/work/m3/out/'

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def appear(t, t0, dur=0.4):
    p = ease((t - t0) / dur); return p, int((1 - p) * 46)
def A(c, a): return (c[0], c[1], c[2], int(255 * max(0, min(1, a))))
def blend(fr, col, a): return Image.blend(fr, Image.new('RGB', fr.size, col), min(1, a)) if a > 0 else fr

_g = {}
def grad(fr, col, y0, y1, amax, up=False):
    k = (col, y0, y1, amax, up)
    if k not in _g:
        a = np.zeros((RH, RW), 'uint8')
        for y in range(RH):
            p = min(1, max(0, (y - y0) / (y1 - y0)))
            if up: p = 1 - p
            a[y, :] = int(255 * amax * p)
        _g[k] = (Image.new('RGB', (RW, RH), col), Image.fromarray(a))
    s, m = _g[k]; fr.paste(s, (0, 0), m)

STY = {'y': (YEL, SLATE), 't': (TEAL, SLATE), 'c': (CORAL, (255, 255, 255)), 's': (SLATE, OFF), 'o': (OFF, SLATE)}

def hlc(fr, cy, text, f, style=None, p=1, dy=0, col=OFF):
    """centred line. Pills are built around the cap height (cap top -> baseline) with equal padding,
    so the text is optically centred and descenders still stay inside the pill."""
    d = ImageDraw.Draw(fr, 'RGBA')
    l, _, r, _ = d.textbbox((0, 0), text, font=f, anchor='ls')
    cap = -d.textbbox((0, 0), 'H', font=f, anchor='ls')[1]
    pad_y = int(f.size * .30); pad_x = int(f.size * .34)
    top = cy + dy; base = top + pad_y + cap
    x = RW / 2 - (l + r) / 2
    hgt = cap + 2 * pad_y
    if (r - l) + 2 * pad_x < hgt: pad_x = (hgt - (r - l)) / 2   # short texts (a digit) -> square pill
    if style:
        bg, fg = STY[style]
        d.rounded_rectangle((x + l - pad_x, top, x + r + pad_x, base + pad_y), radius=int(f.size * .22), fill=A(bg, p))
        d.text((x, base), text, font=f, fill=A(fg, p), anchor='ls')
    else:
        d.text((x, base), text, font=f, fill=A(col, p), anchor='ls')
    return cap + 2 * pad_y + int(f.size * .10)

def phrase(fr, lt, y, lines, f, gap=10):
    """lines: [(t_appear, text, style)] stacked and centred"""
    for t0, text, style in lines:
        if lt >= t0:
            p, dy = appear(lt, t0); h = hlc(fr, y, text, f, style, p, dy)
        else:
            h = hlc(Image.new('RGB', (10, 10)), 0, text, f, style)
        y += h + gap
    return y

def paste_a(fr, im, xy, p=1):
    im = im.convert('RGBA'); a = im.split()[3].point(lambda v: int(v * p))
    fr.paste(im.convert('RGB'), (int(xy[0]), int(xy[1])), a)

# ---- marca superior fija: isotipo pequeño + wordmark, sin pastilla ----
_mk = {}
def mark(fr, coral_scene=False, dark_band=True):
    """isotipo + wordmark centrados: el cuadrado mide lo mismo que el alto del wordmark y comparten base"""
    if dark_band and not coral_scene:
        grad(fr, SLATE, 0, 420, .62, up=True)
    if coral_scene not in _mk:
        wm = wordmark(160, body=OFF if coral_scene else TEAL, acc=SLATE if coral_scene else CORAL)
        s = wm.height
        iso = isotype(s, SLATE, CORAL, TEAL) if coral_scene else isotype(s, CORAL, SLATE, TEAL)
        _mk[coral_scene] = (iso, wm)
    iso, wm = _mk[coral_scene]
    gap = int(wm.height * .35)
    tot = iso.width + gap + wm.width; x = (RW - tot) // 2; y = 200 - wm.height // 2
    paste_a(fr, iso, (x, y)); paste_a(fr, wm, (x + iso.width + gap, y))

def kb(im, t, dur, z0=1.0, z1=1.07, cx=.5, cy=.5):
    """slow Ken Burns on a 9:16 crop of im (no shaking: monotonic, eased)"""
    k = min(1, t / dur); z = z0 + (z1 - z0) * k
    ar = RW / RH
    bw, bh = (im.height * ar, im.height) if im.width / im.height > ar else (im.width, im.width / ar)
    w, h = bw / z, bh / z
    x = (im.width - w) * cx; y = (im.height - h) * cy
    return im.resize((RW, RH), Image.BICUBIC, box=(x, y, x + w, y + h))

_vc = {}
def vframe(name, lt):
    fs = _vc.setdefault(name, sorted(glob.glob(f'/home/claude/work/vid/fr/{name}/*.jpg')))
    i = min(len(fs) - 1, int(lt * FPS))
    return Image.open(fs[i]).convert('RGB')

def blurbg(im, amt=.72, col=SLATE):
    s = im.resize((216, 384), Image.BILINEAR).filter(ImageFilter.GaussianBlur(5)).resize((RW, RH), Image.BILINEAR)
    return blend(s, col, amt)

def screen_card(fr, im, cy, width, p=1, dy=0, radius=34, zoom=1.0):
    w = int(width * zoom); h = int(im.height * w / im.width)
    ph = im.resize((w, h), Image.LANCZOS)
    x = (RW - w) // 2; y = int(cy - h / 2 + dy)
    sh = Image.new('RGBA', (RW, RH), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x, y + 14, x + w, y + h + 14), radius=radius, fill=(0, 0, 0, int(90 * p)))
    fr.paste(Image.new('RGB', (RW, RH), (0, 0, 0)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)).split()[3])
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, fill=int(255 * p))
    fr.paste(ph, (x, y), m)
    return y, y + h

def bubble(fr, lt, t0, y, text, side, f, bg, fg, maxw=760):
    if lt < t0: return
    p, dy = appear(lt, t0, .35)
    d = ImageDraw.Draw(fr, 'RGBA'); ls = wrap(text, f, maxw); lh = int(f.size * 1.25); pad = 34
    w = max(f.getlength(l) for l in ls) + 2 * pad; h = len(ls) * lh + 2 * pad - 10
    x = 80 if side == 'l' else RW - 80 - w
    d.rounded_rectangle((x, y + dy, x + w, y + dy + h), radius=40, fill=A(bg, p))
    for i, l in enumerate(ls):
        d.text((x + pad, y + dy + pad + i * lh), l, font=f, fill=A(fg, p), anchor='lt')
    return h

def check_row(fr, lt, t0, y, text, f, done_t=None, col=OFF, box=TEAL):
    if lt < t0: return
    p, dy = appear(lt, t0)
    d = ImageDraw.Draw(fr, 'RGBA')
    s = int(f.size * 1.05); tw = f.getlength(text); tot = s + 28 + tw; x = (RW - tot) / 2
    d.rounded_rectangle((x, y + dy, x + s, y + dy + s), radius=14, fill=A(box, p))
    if done_t is not None and lt >= done_t:
        q = ease((lt - done_t) / .25)
        d.line([(x + s * .24, y + dy + s * .52), (x + s * .43, y + dy + s * .72)], fill=A(SLATE, q), width=9)
        d.line([(x + s * .43, y + dy + s * .72), (x + s * .78, y + dy + s * .3)], fill=A(SLATE, q), width=9)
    d.text((x + s + 28, y + dy + s / 2), text, font=f, fill=A(col, p), anchor='lm')

def wipe(old, new, p, col):
    p = ease(p); front = int(p * (RW + 300)); out = old.copy()
    if front - 300 > 0: out.paste(new.crop((0, 0, min(RW, front - 300), RH)), (0, 0))
    ImageDraw.Draw(out).rectangle((max(0, front - 300), 0, min(RW, front), RH), fill=col)
    return out

def make_sfx(path, total, pops, whooshes):
    sr = 44100; n = int(sr * total); y = np.zeros(n); rng = np.random.default_rng(3)
    for t in pops:
        i = int(t * sr); L = int(.14 * sr); x = np.arange(L) / sr
        s = np.sin(2 * np.pi * (620 + 300 * np.exp(-x * 40)) * x) * np.exp(-x * 30) * 0.07
        e = min(n, i + L); y[i:e] += s[:e - i]
    for t in whooshes:
        i = int(t * sr); L = int(.32 * sr); x = np.arange(L) / sr
        z = np.convolve(rng.standard_normal(L), np.ones(80) / 80, 'same')
        s = z * np.sin(np.pi * x / .32) ** 2 * 0.5
        e = min(n, i + L); y[i:e] += s[:e - i]
    y = np.clip(y, -1, 1)
    w = wave.open(path, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((y * 32767).astype('int16').tobytes()); w.close()

def build(scenes, total, name, wipes, pops=(), preview=False, voice=None):
    def render(t):
        i = max(k for k, (t0, _) in enumerate(scenes) if t >= t0)
        fr = scenes[i][1](t - scenes[i][0])
        if i > 0 and t - scenes[i][0] < 0.42:
            old = scenes[i - 1][1](t - scenes[i - 1][0])
            fr = wipe(old, fr, (t - scenes[i][0]) / 0.42, wipes[i - 1])
        return fr
    if preview:
        ts = [s + d for s, _ in scenes for d in (1.2, 3.0)] + [total - .3]
        ts = [t for t in ts if t < total][:14]
        sheet = Image.new('RGB', (270 * 7, 480 * 2), 'white')
        for i, t in enumerate(ts):
            sheet.paste(render(t).resize((270, 480)), ((i % 7) * 270, (i // 7) * 480))
        sheet.save(f'/tmp/{name}_prev.jpg', quality=85); return
    d = f'/tmp/{name}_fr'; os.makedirs(d, exist_ok=True)
    for f in glob.glob(d + '/*.jpg'): os.remove(f)
    for i in range(int(total * FPS)):
        render(i / FPS).save(f'{d}/{i:04d}.jpg', quality=93)
    sfx = f'/tmp/{name}.wav'; make_sfx(sfx, total, pops, [t - .05 for t, _ in scenes[1:]])
    aud = sfx
    if voice:
        aud = f'/tmp/{name}_mix.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', voice, '-i', sfx, '-filter_complex',
                        f'[0:a]apad,atrim=0:{total}[v];[1:a]volume=0.35[s];[v][s]amix=inputs=2:normalize=0:duration=first[m]',
                        '-map', '[m]', '-ar', '44100', aud], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{d}/%04d.jpg', '-i', aud,
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k',
                    '-shortest', '-movflags', '+faststart', OUTV + name + '.mp4'], check=True)
    print('ok', name)

def endcard_bg(col):
    return Image.new('RGB', (RW, RH), col)


# ---- móvil dibujado (silueta, sin marco blanco) con mensajes de WhatsApp que entran uno a uno ----
WA_BG = (0xEF, 0xE7, 0xDD); WA_ME = (0xD9, 0xF7, 0xC4); WA_THEM = (255, 255, 255)
def phone_chat(fr, lt, msgs, cx=540, top=520, w=640, h=1160, p=1, dy=0, title='Tu clínica dental', sub='en línea'):
    """msgs: [(t0, text, 'me'|'them')]; 'me' = paciente (verde, derecha)"""
    layer = Image.new('RGBA', (w + 60, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    ox, oy = 30, 30
    d.rounded_rectangle((ox, oy, ox + w, oy + h), radius=86, fill=(0x22, 0x2B, 0x33, 255))
    bz = 18; sx0, sy0, sx1, sy1 = ox + bz, oy + bz, ox + w - bz, oy + h - bz
    d.rounded_rectangle((sx0, sy0, sx1, sy1), radius=70, fill=WA_BG + (255,))
    hb = 150
    d.rounded_rectangle((sx0, sy0, sx1, sy0 + hb), radius=70, fill=SLATE + (255,))
    d.rectangle((sx0, sy0 + 80, sx1, sy0 + hb), fill=SLATE + (255,))
    d.ellipse((sx0 + 34, sy0 + 50, sx0 + 104, sy0 + 120), fill=TEAL + (255,))
    d.text((sx0 + 69, sy0 + 85), 'CD', font=font(28, 'Bold'), fill=(255, 255, 255), anchor='mm')
    d.text((sx0 + 124, sy0 + 72), title, font=font(34, 'Bold'), fill=(255, 255, 255), anchor='lm')
    d.text((sx0 + 124, sy0 + 108), sub, font=font(24, 'Regular'), fill=(0xD6, 0xDD, 0xE2), anchor='lm')
    f = font(33, 'Regular'); y = sy0 + hb + 34; maxw = int((sx1 - sx0) * .74)
    for t0, text, who in msgs:
        if lt < t0: break
        q, ddy = appear(lt, t0, .3)
        ls = wrap(text, f, maxw - 48); lh = int(f.size * 1.3)
        bw = max(f.getlength(s) for s in ls) + 48; bh = len(ls) * lh + 34
        bx = sx1 - 26 - bw if who == 'me' else sx0 + 26
        col = WA_ME if who == 'me' else WA_THEM
        d.rounded_rectangle((bx, y + ddy, bx + bw, y + ddy + bh), radius=22, fill=col + (int(255 * q),))
        for i, s in enumerate(ls):
            d.text((bx + 24, y + ddy + 17 + i * lh), s, font=f, fill=(0x2A, 0x33, 0x3B, int(255 * q)), anchor='lt')
        y += bh + 22
    sh = Image.new('RGBA', layer.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((ox, oy + 16, ox + w, oy + h + 16), radius=86, fill=(0, 0, 0, 110))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    x = int(cx - layer.width / 2); yy = int(top - 30 + dy)
    paste_a(fr, sh, (x, yy), p); paste_a(fr, layer, (x, yy), p)
