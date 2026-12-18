import sys; sys.path.insert(0, '/home/claude/work/m3')
from mk import *
import numpy as np

W, H = 1080, 1350

def recolor_bg(photo, src, dst, tol=60):
    """shift colours close to src towards dst (keeps texture)"""
    a = np.array(photo.convert('RGB')).astype(float)
    d = np.sqrt(((a - np.array(src)) ** 2).sum(2))
    w = np.clip(1 - d / tol, 0, 1)[..., None]
    a = a + (np.array(dst) - np.array(src)) * w
    return Image.fromarray(np.clip(a, 0, 255).astype('uint8'))

# ---------- PP1 · 1 mar · OmniBrand ----------
def pp1():
    img = Image.new('RGBA', (W, H), OFF + (255,))
    lk = lockup(250, omni=True)
    img.alpha_composite(lk, ((W - lk.width) // 2, 70))
    y = 70 + lk.height + 44
    f = font(74, 'Bold')
    y = plain_line(img, W // 2, y, 'Marzo ya ha empezado.', f, TITLE)
    f2 = font(74, 'Bold')
    y = plain_line(img, W // 2, y + 8, '¿Tus redes ya saben', f2, TITLE)
    y = hl_line(img, W // 2, y + 10, 'qué van a publicar?', f2, TITLE, YEL)
    ph = Image.open(UP + '8b5a4e7a-image.jpg')
    # crop around the phone
    ph = ph.crop((200, 0, 2420, 1490))
    card(img, ph, (140, y + 30, W - 140, y + 30 + 535))
    y = y + 30 + 535 + 44
    d = ImageDraw.Draw(img)
    y = text_block(d, W // 2, y, 'OmniBrand prepara tu mes con las fotos de tu negocio: posts, reels, carrusel y stories. Tú revisas y apruebas.', font(30, 'Regular'), SLATE, 820, 1.35)
    button(img, W // 2, H - 100, 'Solicita tu demo', font(34, 'Bold'))
    save(img, '2027-03-01_IG-FB-GB_PP1_omnibrand-marzo-redes.jpg')

# ---------- PP2 · 15 mar · Día del Consumidor ----------
def pp2():
    ph = Image.open(UP + 'social-media-concept-composition__6_.jpg').convert('RGB')
    ph = recolor_bg(ph, (68, 192, 194), TEAL, 70)
    img = fit_crop(ph, (W, H), (0.5, 0.62)).convert('RGBA')
    f1 = font(58, 'Bold'); f2 = font(72, 'Bold')
    y = 92
    y = plain_line(img, W // 2, y, 'Hoy es el Día del Consumidor.', f1, (255, 255, 255))
    y = plain_line(img, W // 2, y + 14, 'Y el consumidor de hoy', f2, SLATE)
    y = plain_line(img, W // 2, y + 4, 'te escribe a las', f2, SLATE)
    y = hl_line(img, W // 2, y + 12, 'once de la noche.', f2, (255, 255, 255), CORAL)
    save(img, '2027-03-15_IG-FB_PP2_dia-del-consumidor_v2.jpg')

# ---------- PP3 · 20 mar · Vinkla Recepción ----------
def pp3():
    img = Image.new('RGBA', (W, H), OFF + (255,))
    f = font(64, 'Bold')
    y = 70
    y = plain_line(img, W // 2, y, 'Hoy es sábado.', f, TITLE)
    y = plain_line(img, W // 2, y + 6, '¿Quién contesta', f, TITLE)
    y = hl_line(img, W // 2, y + 12, 'el WhatsApp', f, (255, 255, 255), CORAL)
    y = plain_line(img, W // 2, y + 2, 'de tu clínica?', f, TITLE)
    ph = Image.open(UP + '1d2b78a1-image.png').convert('RGB')
    ph = ph.crop((60, 0, 1264, 848))  # empty reception: nobody at the desk on Saturday
    ch = int((W - 120) / (ph.width / ph.height))
    card(img, ph, (60, y + 40, W - 60, y + 40 + ch))
    y = y + 40 + ch + 46
    d = ImageDraw.Draw(img)
    text_block(d, W // 2, y, 'Cuando tu equipo no está, Vinkla Recepción atiende a tus pacientes y les da cita con huecos reales de tu agenda.', font(31, 'Regular'), SLATE, 880, 1.35)
    footer(img, H - 55, (SLATE, CORAL, TEAL), SLATE)
    save(img, '2027-03-20_IG-FB_PP3_recepcion-sabado_v3.jpg')

# ---------- LinkedIn 1 · 4 mar · Marketing 360 conectado ----------
LW, LH = 1200, 627
def li1():
    img = Image.new('RGBA', (LW, LH), OFF + (255,))
    ph = Image.open(UP + 'd582a46a-image.jpg').convert('L')
    # duotone: dark -> slate, light -> off-white, keep a teal tint on mid
    ph = ImageOps.colorize(ph, black=SLATE, mid=TEAL, white=OFF, midpoint=150)
    ph = ph.crop((380, 330, 2576, 2468))
    card(img, ph, (700, 60, 1140, 567), radius=26)
    lk = lockup(150)
    img.alpha_composite(lk, (60, 60))
    y = 60 + lk.height + 40
    f = font(52, 'Bold')
    y = plain_line(img, 60, y, 'Marketing 360 no es', f, TITLE, 'l')
    y = plain_line(img, 60, y, 'estar en todas partes.', f, TITLE, 'l')
    y = hl_line(img, 60, y + 16, 'Es que todo esté conectado.', font(44, 'Bold'), TITLE, YEL, pad=(12, 8), anchor_x='l')
    d = ImageDraw.Draw(img)
    text_block(d, 60, y + 18, 'Web, redes, anuncios, CRM e IA trabajando juntos. Por eso nos llamamos Vinkla: de vínculo.', font(24, 'Regular'), SLATE, 600, 1.35, anchor_x='l')
    # footer left
    iso = isotype(34, SLATE, CORAL, TEAL); img.alpha_composite(iso, (60, LH - 34 - 40))
    ImageDraw.Draw(img).text((60 + 34 + 12, LH - 40 - 17), 'RRSS | WEB | MARKETING | IA', font=font(18, 'Bold'), fill=SLATE, anchor='lm')
    save(img, '2027-03-04_LI_marketing-360-conectado.jpg')

# ---------- LinkedIn 2 · 18 mar · OmniBrand multimarca ----------
def li2():
    img = Image.new('RGBA', (LW, LH), SLATE + (255,))
    ph = Image.open(UP + '2b29931f-image.jpg').convert('RGB')
    ph = recolor_bg(ph, (5, 100, 200), (0x4E, 0xAF, 0xA5), 110)
    ph = ph.crop((100, 250, 1700, 2150))
    card(img, ph, (790, 50, 1150, 577), radius=26)
    lk = lockup(150, body=TEAL, acc=CORAL, sub_col=OFF, omni=True)
    img.alpha_composite(lk, (60, 70))
    y = 70 + lk.height + 48
    f = font(44, 'Bold')
    y = plain_line(img, 60, y, 'Martes, 17:00. Subo las fotos.', f, (255, 255, 255), 'l')
    y = plain_line(img, 60, y + 4, '17:20. Reviso el calendario.', f, (255, 255, 255), 'l')
    y = plain_line(img, 60, y + 4, '18:00. Apruebo.', f, (255, 255, 255), 'l')
    y = hl_line(img, 72, y + 26, 'Mi mes de redes, listo.', font(44, 'Bold'), TITLE, YEL, pad=(12, 8), anchor_x='l')
    d = ImageDraw.Draw(img)
    text_block(d, 60, y + 18, 'Posts, reels, carrusel y stories con las fotos de mi negocio. Lo cambio si quiero y se publica solo.', font(25, 'Regular'), OFF, 680, 1.35, anchor_x='l')
    save(img, '2027-03-18_LI_omnibrand-martes-por-la-tarde.jpg')

if __name__ == '__main__':
    import os; os.makedirs(OUT, exist_ok=True)
    for fn in sys.argv[1:] or ['pp1', 'pp2', 'pp3', 'li1', 'li2']:
        globals()[fn]()
