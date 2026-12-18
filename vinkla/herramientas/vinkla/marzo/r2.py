from rr import *
# Reel 11 mar · OmniBrand por dentro (Café Aurora)
LAP = Image.open(UP + '9f341eb3-image.jpg').convert('RGB')
F = font(90, 'Bold')
T = [0, 5.25, 7.95, 14.15, 18.45, 21.45]; TOTAL = 28.4

def s1(lt):
    fr = blend(kb(LAP, lt, 4.5, 1.0, 1.08, .42, .5), SLATE, .5); mark(fr)
    p, dy = appear(lt, .2); hlc(fr, 700, 'OMNIBRAND POR DENTRO', font(58, 'Bold'), 't', p, dy)
    phrase(fr, lt, 880, [(.8, 'Tu mes de redes', 's'), (1.5, 'en una sola tarde.', 'y')], font(100, 'Bold'))
    if lt >= 2.6:
        p, dy = appear(lt, 2.6); hlc(fr, 1230, 'Así se usa:', font(70, 'Bold'), 'o', p, dy)
    return fr

def step(lt, vid, bg, n, title, sub, light=False):
    v = vframe(vid, lt)
    fr = Image.new('RGB', (RW, RH), bg); mark(fr, coral_scene=light)
    p, dy = appear(lt, .1); hlc(fr, 470, n, font(120, 'Bold'), 'c' if not light else 's', p, dy)
    p, dy = appear(lt, .4); hlc(fr, 660, title, font(80 if len(title) < 22 else 70, 'Bold'), 'y', p, dy)
    if sub and lt >= 1.0:
        p, dy = appear(lt, 1.0); hlc(fr, 790, sub, font(52, 'Medium'), None, p, dy, col=OFF if not light else SLATE)
    p, dy = appear(lt, .6, .5)
    screen_card(fr, v, 1260, 1000, p, dy, radius=30)
    return fr

def s2(lt): return step(lt, 'om_fotos', SLATE, '1', 'Subes tus fotos', 'Las de tu negocio, no de stock.')
def s3(lt): return step(lt, 'om_cal', TEAL, '2', 'La IA prepara tu mes', 'Posts, reels, carrusel y stories.', light=True)
def s4(lt): return step(lt, 'om_edit', SLATE, '3', 'Cambias lo que quieras', 'Textos, fotos y canción.')
def s5(lt): return step(lt, 'om_pub', TEAL, '4', 'Apruebas. Se publica solo.', 'Sin tu OK no sale nada.', light=True)

def s6(lt):
    fr = endcard_bg(SLATE)
    p, dy = appear(lt, .15, .5); lk = lockup(420, TEAL, CORAL, sub_col=OFF, omni=True)
    paste_a(fr, lk, ((RW - lk.width) / 2, 600 + dy), p)
    phrase(fr, lt, 900, [(.5, 'Todo un mes programado', None), (1.0, 'en una sola tarde.', 'y')], font(84, 'Bold'))
    if lt >= 2.8:
        p, dy = appear(lt, 2.8); hlc(fr, 1280, 'SOLICITA TU DEMO', font(74, 'Bold'), 'c', p, dy)
    return fr

SC = list(zip(T, [s1, s2, s3, s4, s5, s6]))
if __name__ == '__main__':
    build(SC, TOTAL, '2027-03-11_IG-FB-TT-YT_R2_omnibrand-por-dentro', [CORAL, YEL, CORAL, YEL, TEAL],
          pops=[], voice='/home/claude/work/m3/aud/r2_voz.wav',
          preview=len(sys.argv) > 1)
