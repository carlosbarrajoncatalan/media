import sys; sys.path.insert(0, '/home/claude/work/m3')
from mk import *
from tanda1 import recolor_bg
import re, numpy as np

W, H = 1080, 1350
MDI = '/usr/local/lib/python3.13/dist-packages/material/templates/.icons/material/'

def mdi(name, px, color):
    s = open(MDI + name + '.svg').read()
    s = re.sub(r'<svg ', f'<svg width="{px}" height="{px}" fill="{hexc(color)}" ', s, count=1)
    p = subprocess.run(['rsvg-convert', '-w', str(px), '-h', str(px)], input=s.encode(), capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(p)).convert('RGBA')

def tile(img, x, y, size, bg, icon, fg):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x, y, x + size, y + size], radius=int(size * .24), fill=bg)
    ic = mdi(icon, int(size * .56), fg)
    img.alpha_composite(ic, (int(x + (size - ic.width) / 2), int(y + (size - ic.height) / 2)))

def chip(img, cx, y, text, f, bg=YEL, fg=TITLE):
    if '\n' in text:
        d = ImageDraw.Draw(img)
        lines = text.split('\n')
        _, rt, _, rb = d.textbbox((0, 0), 'Hgpq', font=f, anchor='lt')
        lh = int((rb - rt) * 1.25)
        w = max(f.getlength(l) for l in lines)
        top = y + rt - 14; bot = y + rt + lh * (len(lines) - 1) + (rb - rt) + 14
        d.rounded_rectangle([cx - w / 2 - 22, top, cx + w / 2 + 22, bot], radius=12, fill=bg)
        for i, l in enumerate(lines):
            d.text((cx, y + i * lh), l, font=f, fill=fg, anchor='mt')
        return bot
    d = ImageDraw.Draw(img)
    l, t, r, b = d.textbbox((0, 0), text, font=f, anchor='lt')
    _, rt, _, rb = d.textbbox((0, 0), 'Hgpq' + text, font=f, anchor='lt')
    w = r - l
    d.rounded_rectangle([cx - w / 2 - 18, y + rt - 10, cx + w / 2 + 18, y + rb + 10], radius=10, fill=bg)
    d.text((cx - w / 2 - l, y), text, font=f, fill=fg, anchor='lt')
    return y + rb + 10

def top_logo(img, body=TEAL, acc=CORAL, omni=False, sub=SLATE):
    lk = lockup(200 if not omni else 190, body, acc, sub_col=sub, omni=omni)
    img.alpha_composite(lk, ((W - lk.width) // 2, 52))

def foot(img, iso, txt):
    footer(img, H - 58, iso, txt, size=44, fsize=24)

def balanced(text, f, maxw):
    n = len(wrap(text, f, maxw))
    w = maxw
    while w > 200 and len(wrap(text, f, w - 10)) == n:
        w -= 10
    return w

def logo_for(bg):
    if bg == TEAL: return dict(logo_body=(255, 255, 255), logo_acc=CORAL, logo_sub=SLATE)
    if bg == CORAL: return dict(logo_body=OFF, logo_acc=SLATE, logo_sub=OFF)
    if bg == SLATE: return dict(logo_body=TEAL, logo_acc=CORAL, logo_sub=OFF)
    return dict(logo_body=TEAL, logo_acc=CORAL, logo_sub=SLATE)

def content_slide(fname, bg, panel, n, total, label, num_col, icon, tile_bg, tile_fg, title, body, sol, ink, sub_ink, iso, foot_txt, omni=False, probe_only=False, panel_h=None, **_):
    lg = logo_for(bg)
    fT = font(62, 'Bold'); fB = font(36, 'Regular'); fS = font(32, 'Bold')
    # measure content height first so the panel hugs it
    def draw(img, y0):
        d = ImageDraw.Draw(img)
        y = y0 + 80
        d.text((W // 2, y), f'{label} {n} DE {total}', font=font(30, 'Bold'), fill=sub_ink, anchor='mt')
        y += 80
        fN = font(190, 'Bold'); nw = fN.getlength(str(n)); ts = 150; gap = 34
        x = (W - (nw + gap + ts)) / 2
        d.text((x, y + ts / 2), str(n), font=fN, fill=num_col, anchor='lm')
        tile(img, int(x + nw + gap), y, ts, tile_bg, icon, tile_fg)
        y += ts + 70
        y = text_block(d, W // 2, y, title, fT, ink, balanced(title, fT, 820), 1.12)
        y = text_block(d, W // 2, y + 26, body, fB, sub_ink, balanced(body, fB, 800), 1.36)
        return chip(img, W // 2, y + 40, sol, fS) + 80
    probe = Image.new('RGBA', (W, H)); y_end = draw(probe, 0)
    if probe_only: return y_end
    y_end = panel_h or y_end
    img = Image.new('RGBA', (W, H), bg + (255,))
    top_logo(img, body=lg['logo_body'], acc=lg['logo_acc'], omni=omni, sub=lg['logo_sub'])
    y0 = int(150 + (H - 150 - 110 - y_end) / 2)
    ImageDraw.Draw(img).rounded_rectangle([70, y0, W - 70, y0 + y_end], radius=40, fill=panel)
    draw(img, y0)
    foot(img, iso, foot_txt)
    save(img, fname)

# ======================= C1 · 9 mar · lista de emails =======================
C1 = '2027-03-09_IG-FB_C1_lista-de-emails_0{}.jpg'

def c1_cover():
    img = Image.new('RGBA', (W, H), OFF + (255,))
    ph = Image.open(UP + '4411184b-image.jpg').convert('RGB')
    ph = recolor_bg(ph, (250, 250, 250), OFF, 40)
    a = np.array(ph).astype(float)
    m = ((a[:, :, 2] - a[:, :, 0]) > 60)[..., None]
    lum = a.mean(2, keepdims=True) / 160
    a = np.where(m, np.array(TEAL) * np.clip(lum, 0.7, 1.15), a)
    ph = Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
    ph = ph.resize((W, int(ph.height * W / ph.width)), Image.LANCZOS)
    img.paste(ph, (0, 250))
    fade = Image.new('RGBA', (W, 200), OFF + (0,))
    for i in range(200):
        ImageDraw.Draw(fade).line([(0, i), (W, i)], fill=OFF + (int(255 * min(1, i / 120)),))
    img.alpha_composite(fade, (0, H - 200))
    top_logo(img)
    f = font(78, 'Bold'); y = 175
    y = plain_line(img, W // 2, y, 'Tus seguidores', f, TITLE)
    y = hl_line(img, W // 2, y + 10, 'no son tuyos.', f, (255, 255, 255), CORAL)
    ImageDraw.Draw(img).text((W // 2, y + 18), 'Desliza →', font=font(32, 'Bold'), fill=SLATE, anchor='mt')
    foot(img, (SLATE, CORAL, TEAL), SLATE)
    save(img, C1.format(1))

C1_ITEMS = [
    # bg, panel, num, icon, tile_bg, tile_fg, title, body, sol, ink, sub_ink, iso, foot_txt
    (SLATE, (0x4A, 0x5B, 0x69), YEL, 'eye-off-outline', (0x5B, 0x6C, 0x7A), YEL,
     'Las redes deciden quién te ve', 'Tu publicación llega a una parte de tus seguidores, y las reglas cambian sin avisar.',
     'Con email: llegas a su bandeja', (255, 255, 255), (0xE4, 0xE8, 0xEC), (YEL, SLATE, CORAL), (255, 255, 255)),
    (TEAL, (255, 255, 255), CORAL, 'account-lock-outline', SLATE, (255, 255, 255),
     'La cuenta no es tuya', 'Un bloqueo, un hackeo o un cambio de normas y pierdes el contacto con tu comunidad.',
     'Con email: la lista es tuya', TITLE, SLATE, (SLATE, CORAL, TEAL), SLATE),
    (SLATE, (0x4A, 0x5B, 0x69), TEAL, 'form-select', (0x5B, 0x6C, 0x7A), TEAL,
     'Un seguidor no es un cliente', 'Te da un «me gusta», pero no sabes quién es ni qué necesita.',
     'Solución: formulario en tu web', (255, 255, 255), (0xE4, 0xE8, 0xEC), (TEAL, SLATE, YEL), (255, 255, 255)),
    (CORAL, (255, 255, 255), CORAL, 'email-fast-outline', SLATE, (255, 255, 255),
     'Sin seguimiento, se enfría', 'Quien te deja su email hoy se olvida de ti si no vuelve a saber nada.',
     'Solución: emails automáticos', TITLE, SLATE, (SLATE, CORAL, TEAL), (255, 255, 255)),
]

def c1_items():
    ph = max(content_slide('', *it[:2], i, 4, 'MOTIVO', *it[2:], probe_only=True) for i, it in enumerate(C1_ITEMS, 1))
    for i, it in enumerate(C1_ITEMS, 1):
        bg, panel, num, icon, tbg, tfg, title, body, sol, ink, sub, iso, ft = it
        content_slide(C1.format(i + 1), bg, panel, i, 4, 'MOTIVO', num, icon, tbg, tfg, title, body, sol, ink, sub, iso, ft, panel_h=ph)

def c1_close():
    img = Image.new('RGBA', (W, H), OFF + (255,))
    top_logo(img)
    f = font(76, 'Bold'); y = 180
    y = plain_line(img, W // 2, y, 'Tu lista de emails,', f, TITLE)
    y = hl_line(img, W // 2, y + 10, 'sí.', f, (255, 255, 255), TEAL)
    ph = Image.open(UP + '157e9c82-image.jpg').convert('RGB')
    # sky -> brand slate/teal duotone feel
    a = np.array(ph).astype(float)
    blue = (a[:, :, 2] > a[:, :, 0] + 40)[..., None]
    lum = a.mean(2, keepdims=True) / 255
    tint = np.array(SLATE) * (1 - lum) + np.array(TEAL) * lum
    a = np.where(blue, tint * 1.1, a)
    ph = Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
    ph = ph.crop((150, 0, 2576 - 0, 1760))
    card(img, ph, (60, y + 36, W - 60, y + 36 + 700))
    y = y + 36 + 700 + 44
    d = ImageDraw.Draw(img)
    y = text_block(d, W // 2, y, 'Te ayudamos a montarla: formulario en tu web, CRM y emails automáticos.', font(32, 'Regular'), SLATE, 820, 1.35)
    foot(img, (SLATE, CORAL, TEAL), SLATE)
    save(img, C1.format(6))

# ======================= C2 · 23 mar · 4 errores al publicar (OmniBrand) =======================
C2 = '2027-03-23_IG-FB_C2_errores-al-publicar_0{}.jpg'

def c2_cover():
    img = Image.new('RGBA', (W, H), YEL + (255,))
    top_logo(img, body=SLATE, acc=CORAL, omni=True, sub=SLATE)
    f = font(80, 'Bold'); y = 175
    y = plain_line(img, W // 2, y, '4 errores', f, TITLE)
    y = plain_line(img, W // 2, y + 4, 'al publicar', f, TITLE)
    y = hl_line(img, W // 2, y + 12, 'en redes', f, (255, 255, 255), SLATE)
    ImageDraw.Draw(img).text((W // 2, y + 16), 'Desliza →', font=font(32, 'Bold'), fill=TITLE, anchor='mt')
    ph = Image.open(UP + 'social-media-concept-composition__10_.jpg').convert('RGB')
    ph = ph.resize((2000, 1600), Image.LANCZOS)
    ph = recolor_bg(ph, (170, 150, 225), (0x5E, 0xBF, 0xB5), 85)
    card(img, ph, (130, y + 80, W - 130, y + 80 + 656))
    foot(img, (SLATE, YEL, CORAL), TITLE)
    save(img, C2.format(1))

C2_ITEMS = [
    (SLATE, (0x4A, 0x5B, 0x69), YEL, 'calendar-alert-outline', (0x5B, 0x6C, 0x7A), YEL,
     'Publicar a rachas', 'Tres posts una semana y luego nada en un mes. Así cuesta que se acuerden de ti.',
     'Nuestra herramienta OmniBrand:\ncalendario del mes', (255, 255, 255), (0xE4, 0xE8, 0xEC), (YEL, SLATE, CORAL), (255, 255, 255)),
    (TEAL, (255, 255, 255), CORAL, 'palette-swatch-outline', SLATE, (255, 255, 255),
     'Cada post, de una marca distinta', 'Un color hoy, otra letra mañana y otro tono la semana que viene.',
     'Nuestra herramienta OmniBrand:\ntu ADN de marca', TITLE, SLATE, (SLATE, CORAL, TEAL), SLATE),
    (SLATE, (0x4A, 0x5B, 0x69), TEAL, 'image-off-outline', (0x5B, 0x6C, 0x7A), TEAL,
     'Fotos de stock', 'Si la foto podría ser de cualquiera, tu negocio no se reconoce.',
     'Nuestra herramienta OmniBrand:\ntus fotos reales', (255, 255, 255), (0xE4, 0xE8, 0xEC), (TEAL, SLATE, YEL), (255, 255, 255)),
    (CORAL, (255, 255, 255), CORAL, 'text-box-edit-outline', SLATE, (255, 255, 255),
     'Textos que no hablan de la foto', 'Un texto genérico que vale para cualquier imagen no cuenta nada.',
     'Nuestra herramienta OmniBrand:\nun texto para cada foto', TITLE, SLATE, (SLATE, CORAL, TEAL), (255, 255, 255)),
]

def c2_items():
    ph = max(content_slide('', *it[:2], i, 4, 'ERROR', *it[2:], omni=True, probe_only=True) for i, it in enumerate(C2_ITEMS, 1))
    for i, it in enumerate(C2_ITEMS, 1):
        bg, panel, num, icon, tbg, tfg, title, body, sol, ink, sub, iso, ft = it
        content_slide(C2.format(i + 1), bg, panel, i, 4, 'ERROR', num, icon, tbg, tfg, title, body, sol, ink, sub, iso, ft, omni=True, panel_h=ph)

def c2_close():
    ph = Image.open(UP + 'social-media-concept-composition__1_.jpg').convert('RGB').resize((2000, 1600), Image.LANCZOS)
    bgc = tuple(int(v) for v in np.array(ph)[40:140, 40:140].reshape(-1, 3).mean(0))
    img = Image.new('RGBA', (W, H), bgc + (255,))
    # photo a sangre in the lower part (same background colour, so it merges)
    php = ph.resize((int(2000 * 760 / 1600), 760), Image.LANCZOS)
    img.paste(php, ((W - php.width) // 2 + 20, H - 760 - 90))
    d = ImageDraw.Draw(img)
    d.rectangle([0, H - 90, W, H], fill=bgc)
    top_logo(img, body=OFF, acc=SLATE, omni=True, sub=OFF)
    f = font(70, 'Bold'); y = 170
    y = plain_line(img, W // 2, y, '¿Cuál de los 4', f, TITLE)
    y = hl_line(img, W // 2, y + 10, 'cometes tú?', f, (255, 255, 255), CORAL)
    y = text_block(d, W // 2, y + 20, 'Con nuestra herramienta OmniBrand subes tus fotos, revisas el mes y lo apruebas.', font(32, 'Medium'), TITLE, 760, 1.3)
    button(img, W // 2, y + 60, 'Solicita tu demo', font(32, 'Bold'))
    foot(img, (SLATE, CORAL, TEAL), TITLE)
    save(img, C2.format(6))

if __name__ == '__main__':
    import os; os.makedirs(OUT, exist_ok=True)
    for fn in sys.argv[1:] or ['c1_cover', 'c1_items', 'c1_close', 'c2_cover', 'c2_items', 'c2_close']:
        globals()[fn]()
