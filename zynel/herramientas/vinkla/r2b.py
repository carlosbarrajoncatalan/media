import sys; sys.path.insert(0,'/home/claude/work/tools')
from PIL import ImageFilter
from rl2 import *
FR='/home/claude/work/reel/fr/'
def vf(v,lt,n):
    k=int(lt*30)%(2*(n-1)); k=k if k<n else 2*(n-1)-k
    i=k+1
    return Image.open(f'{FR}{v}/{i:04d}.jpg').convert('RGB')
N={'v1':132,'v2':166,'v3':126,'v4':139}
F=font(104,'Bold'); X=70
T=[0,3.1,8.7,13.5,19.3,23.4]; TOTAL=29.0
def s1(lt):  # noche
    fr=blend(vf('v1',lt,132),SLATE,.35); scrim(fr,.92,520); mark(fr)
    p,dy=appear(lt,.2,.4); hl(fr,X,820,'23:40',font(260,'Bold'),'y',p,dy)
    phrase(fr,lt,X,1180,[(1.4,'Un cliente',None),(2.0,'te escribe.','s')],F); return fr
def chat(fr,lt,items,y0=360):
    d=ImageDraw.Draw(fr,'RGBA')
    y=y0
    for t0,txt,side in items:
        if lt<t0: y+=170; continue
        p,dy=appear(lt,t0,.35); f=font(46,'Medium'); w=f.getlength(txt)+80
        x=X if side=='l' else W-X-w
        bg=OFF if side=='l' else TEAL
        d.rounded_rectangle((x,y+dy,x+w,y+dy+110),radius=40,fill=A(bg,p))
        d.text((x+40,y+dy+55),txt,font=f,fill=A(SLATE,p),anchor='lm'); y+=170
    return y
def blurbg(v,lt,n,amt):
    im=vf(v,lt,n).resize((216,384),Image.BILINEAR).filter(ImageFilter.GaussianBlur(5)).resize((W,H),Image.BILINEAR)
    return blend(im,SLATE,amt)
def s2(lt):
    fr=blurbg('v2',lt+.6,166,.74); mark(fr)
    chat(fr,lt,[(.3,'Hola, ¿tenéis hueco para mañana?','l'),(1.6,'¿Y cuánto cuesta?','l'),(3.0,'¿Hola…?','l')])
    if lt>=4.5:
        p,dy=appear(lt,4.5,.4); hl(fr,X,1010+dy,'¿Quién contesta?',font(104,'Bold'),'y',p,0)
    return fr
def s3(lt):
    fr=blend(vf('v2',lt,166),SLATE,.4); scrim(fr,.93,380); mark(fr)
    p,dy=appear(lt,.2,.4); hl(fr,X,640,'09:15',font(200,'Bold'),'c',p,dy)
    phrase(fr,lt,X,930,[(.5,'Sin respuesta.',None),(2.0,'Si contestas mañana,',None),(3.0,'quizá compró','y'),(3.6,'en otro sitio.','y')],font(88,'Bold')); return fr
def s4(lt):
    fr=blurbg('v3',lt,126,.78); mark(fr)
    d=ImageDraw.Draw(fr,'RGBA')
    p,dy=appear(lt,.1); hl(fr,X,330,'CON UN AGENTE INTELIGENTE',font(54,'Bold'),'t',p,dy)
    y=520
    for t0,txt,side in [(.5,'Hola, ¿tenéis hueco para mañana?','l'),(1.2,'¡Claro! Te propongo mañana a las 10:00','r'),(1.9,'¿Y cuánto cuesta?','l'),(2.5,'Desde 49 €. ¿Te lo reservo?','r')]:
        if lt>=t0:
            p,dy=appear(lt,t0,.35); f=font(44,'Medium'); w=min(f.getlength(txt)+80,W-2*X)
            x=X if side=='l' else W-X-w; bg=OFF if side=='l' else TEAL; fg=SLATE
            d.rounded_rectangle((x,y+dy,x+w,y+dy+110),radius=40,fill=A(bg,p)); d.text((x+40,y+dy+55),txt,font=f,fill=A(fg,p),anchor='lm')
        y+=150
    if lt>=3.0:
        p,dy=appear(lt,3.0); hl(fr,X,1160+dy,'Respondido en 2 s',font(70,'Bold'),'t',p,0)
    if lt>=3.9:
        p,dy=appear(lt,3.9); text_c(fr,(X+26,1430+dy),'24/7',font(210,'Bold'),CORAL,p,0,anchor='lm')
    return fr
def s5(lt):
    fr=blend(vf('v3',lt,126),SLATE,.35); scrim(fr,.92,560); mark(fr)
    p,dy=appear(lt,.2,.4); hl(fr,X,760,'09:00',font(200,'Bold'),'y',p,dy)
    phrase(fr,lt,X,1050,[(.5,'Empieza la mañana.','y'),(1.7,'Tu equipo empieza',None),(2.4,'con el cliente ya atendido.',None)],font(68,'Bold')); return fr
def s6(lt):
    fr=blend(vf('v4',lt,139),SLATE,.4); scrim(fr,.93,520); mark(fr)
    phrase(fr,lt,X,880,[(.3,'Ningún mensaje',None),(1.0,'se queda esperando.','y')],font(84,'Bold'))
    p,dy=appear(lt,2.2); text_c(fr,(X+26,1330+dy),'Sin pausas, sin esperas.',font(52,'Medium'),OFF,p,anchor='lm'); return fr
def s7(lt):
    fr=Image.new('RGB',(W,H),CORAL); p,dy=appear(lt,.15,.5); paste_a(fr,ISO(300).convert('RGBA'),(X+14,480+dy),p)
    phrase(fr,lt,X,880,[(.2,'Automatiza la',None),(.6,'primera respuesta','s')],font(88,'Bold'))
    p,dy=appear(lt,2.9); text_c(fr,(X+26,1190+dy),'Que ningún mensaje se quede esperando.',font(44,'Regular'),OFF,p,anchor='lm')
    return fr
sc=list(zip(T,[s1,s2,s3,s4,s5,s7]))
if __name__=='__main__':
    if len(sys.argv)>1:
        ts=[1.5,3.8,6.0,8.0,10.5,12.5,15.0,17.0,19.0,21.5,23.5,26.0,27.5,28.8]
        def render(t):
            i=max(k for k,(t0,_) in enumerate(sc) if t>=t0); return sc[i][1](t-sc[i][0])
        Wd=Image.new('RGB',(270*7,960))
        for i,t in enumerate(ts): Wd.paste(render(t).resize((270,480)),((i%7)*270,(i//7)*480))
        Wd.save('/home/claude/work/out/r2b_prev.png')
    else:
        pops=[.2,1.4,2.0,3.4,4.7,6.1,7.6,8.9,9.2,10.7,11.7,12.3,13.9,14.7,15.4,16.0,16.5,17.5,19.5,19.8,21.0,21.7,23.6,24.0,25.7]
        build(sc,TOTAL,'2027-01-21_IG-FB-TT_R2_quien-contesta_v4.mp4',pops,[t-.02 for t in T[1:]],[CORAL,TEAL,YEL,CORAL,TEAL,YEL])
