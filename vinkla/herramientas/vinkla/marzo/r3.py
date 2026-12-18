from rr import *
# Reel 24 mar · Semana Santa · «Te vas de vacaciones. ¿Y tu negocio?»
AIR = Image.open(UP + 'edf6a8f1-image.jpg').convert('RGB')
FRI = Image.open(UP + 'cefdd249-image.jpg').convert('RGB')
HAM = Image.open(UP + '878f55f5-image.jpg').convert('RGB')
F = font(92, 'Bold')
T = [0, 4.4, 9.0, 13.6, 17.0, 20.4]; TOTAL = 27.0

def s1(lt):
    fr = blend(kb(AIR, lt, 4.6, 1.0, 1.08, .45, .5), SLATE, .38); mark(fr)
    grad(fr, SLATE, 900, 1700, .8)
    p, dy = appear(lt, .2); hlc(fr, 1060, 'SEMANA SANTA', font(66, 'Bold'), 't', p, dy)
    phrase(fr, lt, 1190, [(.7, 'Tú te vas', None), (1.3, 'de vacaciones.', 'y')], font(100, 'Bold'))
    return fr

def s2(lt):
    fr = blurbg(FRI, .78); mark(fr)
    p, dy = appear(lt, .1); hlc(fr, 430, '¿Y tu negocio?', font(104, 'Bold'), 'c', p, dy)
    f = font(52, 'Medium')
    bubble(fr, lt, .8, 680, '¿Abrís el Jueves Santo?', 'l', f, OFF, SLATE)
    bubble(fr, lt, 1.6, 880, '¿Tenéis hueco el lunes?', 'r', f, OFF, SLATE)
    bubble(fr, lt, 2.4, 1080, '¿Me mandáis precio?', 'l', f, OFF, SLATE)
    if lt >= 3.2:
        p, dy = appear(lt, 3.2); hlc(fr, 1330, 'Los mensajes no se van de vacaciones.', font(50, 'Bold'), None, p, dy)
    return fr

def item(lt, bg, n, title, sub, light=False):
    fr = blend(kb(FRI, lt + 4, 12, 1.1, 1.16, .5, .5), bg, .9); mark(fr, coral_scene=light)
    p, dy = appear(lt, .1); hlc(fr, 470, 'DÉJALO EN AUTOMÁTICO', font(58, 'Bold'), 's' if light else 'o', p, dy)
    p, dy = appear(lt, .4); hlc(fr, 620, n, font(220, 'Bold'), 'y', p, dy)
    phrase(fr, lt, 960, [(.9, title[0], None), (1.4, title[1], 's' if light else 'c')], font(92, 'Bold'))
    if lt >= 2.2:
        p, dy = appear(lt, 2.2); hlc(fr, 1290, sub, font(52, 'Medium'), None, p, dy, col=SLATE if light else OFF)
    return fr

def s3(lt): return item(lt, SLATE, '1', ('Las respuestas', 'de WhatsApp'), 'Horarios, citas y dudas, al momento.')
def s4(lt): return item(lt, TEAL, '2', ('Tus redes,', 'programadas'), 'Aunque tú estés en la playa.', light=True)
def s5(lt): return item(lt, SLATE, '3', ('Los emails', 'de seguimiento'), 'Nadie se queda sin respuesta.')

def s6(lt):
    fr = Image.new('RGB', (RW, RH), SLATE)
    top = 840; ph = HAM.crop((0, 120, HAM.width, 120 + int(HAM.width * (RH - top) / RW)))
    k = min(1, lt / 5); z = 1 + .05 * k
    w, h = ph.width / z, ph.height / z
    ph = ph.resize((RW, RH - top), Image.BICUBIC, box=((ph.width - w) / 2, 0, (ph.width + w) / 2, h))
    fr.paste(ph, (0, top))
    grad(fr, SLATE, top - 10, top + 180, 1.0, up=True)
    mark(fr, dark_band=False)
    phrase(fr, lt, 300, [(.3, 'Desconecta tú.', None), (.9, 'Que tu negocio', None), (1.4, 'siga conectado.', 'y')], font(86, 'Bold'))
    if lt >= 3.5:
        p, dy = appear(lt, 3.5); hlc(fr, 715, 'HABLEMOS EN VINKLA', font(60, 'Bold'), 'c', p, dy)
    return fr

SC = list(zip(T, [s1, s2, s3, s4, s5, s6]))
if __name__ == '__main__':
    build(SC, TOTAL, '2027-03-24_IG-FB-TT-YT_R3_semana-santa', [CORAL, YEL, TEAL, YEL, CORAL],
          pops=[], voice='/home/claude/work/m3/aud/r3_voz.wav',
          preview=len(sys.argv) > 1)
