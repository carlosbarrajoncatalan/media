from rr import *
# Reel 3 mar · Vinkla Recepción · «Domingo, 23:40»
ICONS = Image.open(UP + '07edfcd2-image.jpg').convert('RGB')
CLINIC = Image.open(UP + 'ebad0983-image.png').convert('RGB')
F = font(92, 'Bold')
T = [0, 4.6, 9.85, 14.2, 17.0, 21.45]; TOTAL = 26.8

def s1(lt):
    fr = blend(kb(CLINIC, lt, 4.6, 1.0, 1.08, .5, .5), SLATE, .5); mark(fr)
    p, dy = appear(lt, .2); hlc(fr, 680, 'DOMINGO', font(96, 'Bold'), None, p, dy)
    p, dy = appear(lt, .6); hlc(fr, 820, '23:40', font(250, 'Bold'), 'y', p, dy)
    phrase(fr, lt, 1230, [(1.6, 'Un paciente escribe', None), (2.3, 'a tu clínica.', 'c')], F)
    return fr

def s2(lt):
    fr = blurbg(ICONS, .78); mark(fr)
    f = font(52, 'Medium')
    bubble(fr, lt, .2, 520, 'Hola, ¿podría cambiar mi cita del lunes?', 'l', f, OFF, SLATE)
    bubble(fr, lt, 1.6, 800, '¿Hola…?', 'l', f, OFF, SLATE)
    if lt >= 4.1:
        p, dy = appear(lt, 4.1); hlc(fr, 1330, '¿Quién contesta?', font(104, 'Bold'), 'y', p, dy)
    if lt >= 2.1:
        p, dy = appear(lt, 2.1); hlc(fr, 1120, 'Recepción ya ha cerrado.', font(60, 'Bold'), None, p, dy)
    return fr

def s3(lt):
    fr = Image.new('RGB', (RW, RH), TEAL); mark(fr, coral_scene=True)
    p, dy = appear(lt, .1); hlc(fr, 300, 'VINKLA RECEPCIÓN', font(60, 'Bold'), 's', p, dy)
    p, dy = appear(lt, .3, .5)
    phone_chat(fr, lt, [(.4, 'Hola, ¿podría cambiar mi cita del lunes a las 10:30? Me ha surgido un viaje.', 'me'),
                        (1.0, '¡Claro, Pablo! Tengo el martes a las 17:30 o el miércoles a las 10:00. ¿Cuál te viene mejor?', 'them'),
                        (1.7, 'El martes', 'me'),
                        (2.2, 'Hecho: te esperamos el martes a las 17:30. ¡Buen viaje!', 'them')],
               top=440, w=620, h=1080, p=p, dy=dy)
    if lt >= 2.7:
        p, dy = appear(lt, 2.7); hlc(fr, 1580, 'Citas reales de tu agenda.', font(66, 'Bold'), 'y', p, dy)
    return fr

def s4(lt):
    v = vframe('rc_resumen', lt)
    fr = Image.new('RGB', (RW, RH), SLATE); mark(fr)
    phrase(fr, lt, 500, [(.2, 'El lunes, tu equipo', None), (.8, 'lo encuentra', None), (1.3, 'todo apuntado.', 'y')], F)
    p, dy = appear(lt, 1.6, .5)
    screen_card(fr, v, 1330, 980, p, dy, radius=30)
    return fr

def s5(lt):
    fr = blend(kb(ICONS, lt, 4, 1.08, 1.14, .5, .6), SLATE, .82); mark(fr)
    p, dy = appear(lt, .1); hlc(fr, 540, 'Con tu mismo número', font(76, 'Bold'), 'c', p, dy)
    f = font(62, 'Bold')
    for i, txt in enumerate(['Entiende notas de voz', 'Contesta en su idioma', 'Apunta las urgencias', 'Nunca da consejos médicos']):
        check_row(fr, lt, .3 + i * .8, 790 + i * 175, txt, f, done_t=.6 + i * .8)
    return fr

def s6(lt):
    fr = endcard_bg(CORAL)
    p, dy = appear(lt, .15, .5); iso = isotype(260, SLATE, CORAL, TEAL); paste_a(fr, iso, ((RW - 260) / 2, 470 + dy), p)
    phrase(fr, lt, 880, [(.5, 'Tu WhatsApp,', None), (1.0, 'siempre atendido.', 's')], font(98, 'Bold'))
    if lt >= 2.15:
        p, dy = appear(lt, 2.15); hlc(fr, 1270, 'PIDE TU DEMO', font(78, 'Bold'), 'y', p, dy)
    return fr

SC = list(zip(T, [s1, s2, s3, s4, s5, s6]))
if __name__ == '__main__':
    build(SC, TOTAL, '2027-03-03_IG-FB-TT-YT_R1_recepcion-domingo', [TEAL, CORAL, YEL, TEAL, SLATE],
          pops=[], voice='/home/claude/work/m3/aud/r1_voz.wav',
          preview=len(sys.argv) > 1)
