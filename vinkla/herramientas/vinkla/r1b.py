import sys; sys.path.insert(0,'/home/claude/work/tools')
from rl2 import *
U='/mnt/user-data/uploads/'
P={k:Image.open(U+f).convert('RGB') for k,f in dict(p1='916722db-image.jpg',p2='055bfd61-image.jpg',p3='aad553cc-image.jpg',p4='645b68db-image.jpg').items()}
F=font(112,'Bold'); X=70
T=[0,2.2,3.0,5.1,11.4,16.9,19.7]; TOTAL=26.4
def s1(lt):
    fr=pan(P['p1'],lt,3.8,.55,.52,1.0,1.1); fr=blend(fr,SLATE,.22); scrim(fr,.9,560); mark(fr)
    phrase(fr,lt,X,1010,[(.1,'¿La IA va a',None),(.6,'quitarte','y'),(1.1,'el trabajo?','y')],F); return fr
def s2(lt):
    fr=Image.new('RGB',(W,H),CORAL); p,dy=appear(lt,.05,.4); text_c(fr,(540,900),'NO.',font(470,'Bold'),SLATE,p,dy); mark(fr); return fr
def s3(lt):
    fr=pan(P['p2'],lt,4,.38,.46,1.0,1.1); fr=blend(fr,SLATE,.22); scrim(fr,.9,560); mark(fr)
    phrase(fr,lt,X,1010,[(.1,'Pero sí el',None),(.6,'trabajo','y'),(1.1,'repetitivo.','y')],F); return fr
CHK=['Copiar datos a mano','Responder lo mismo 50 veces','Montar el informe a mano']
def s4(lt):
    fr=Image.new('RGB',(W,H),SLATE); d=ImageDraw.Draw(fr,'RGBA'); mark(fr)
    p,dy=appear(lt,.1); text_c(fr,(X,420),'La IA se encarga de…',font(66,'Bold'),OFF,p,dy,anchor='lm')
    for i,tx in enumerate(CHK):
        t0=.2+i*.5; p,dy=appear(lt,t0); y=520+i*190+dy
        d.rounded_rectangle((X,y,W-X,y+150),radius=40,fill=A(OFF,p))
        CK=[2.2,4.1,5.7]; done=lt>=CK[i]; q=ease((lt-CK[i])/.35) if done else 0
        cx,cy=X+75,y+75
        if done:
            d.ellipse((cx-34,cy-34,cx+34,cy+34),fill=A(TEAL,p)); d.line([(cx-14,cy+1),(cx-3,cy+13),(cx+17,cy-12)],fill=A(OFF,p),width=9,joint='curve')
        else: d.ellipse((cx-34,cy-34,cx+34,cy+34),outline=A(SLATE,p*.6),width=6)
        f=font(50,'Medium'); col=CORAL if done else SLATE
        d.text((X+150,cy),tx,font=f,fill=A(col,p),anchor='lm')
        if done: d.line([(X+150,cy+2),(X+150+f.getlength(tx)*q,cy+2)],fill=A(CORAL,p),width=6)
    return fr
def s5(lt):
    fr=pan(P['p4'],lt,5.5,.50,.58,1.0,1.1); fr=blend(fr,SLATE,.25); scrim(fr,.9,560); mark(fr)
    p,dy=appear(lt,.15,.4); hl(fr,X,820,'…y las personas, de:',font(70,'Bold'),None,p,dy)
    phrase(fr,lt,X,960,[(2.7,'Estrategia','y'),(3.6,'Creatividad','y'),(4.5,'Cercanía','y')],F); return fr
def s6(lt):
    fr=pan(P['p3'],lt,3.4,.40,.58,1.0,1.08); fr=blend(fr,SLATE,.2); scrim(fr,.9,640); mark(fr)
    phrase(fr,lt,X,1130,[(.3,'Personas + IA =',None),(1.7,'resultados','y')],F); return fr
def s7(lt):
    fr=Image.new('RGB',(W,H),CORAL)
    p,dy=appear(lt,.15,.5); paste_a(fr,ISO(300).convert('RGBA'),(X+14,540+dy),p)
    phrase(fr,lt,X,900,[(.2,'Marketing 360',None),(2.0,'con personas','s')],font(96,'Bold'))
    p,dy=appear(lt,3.0); text_c(fr,(X+26,1260+dy),'Tecnología de verdad, equipo de verdad.',font(46,'Regular'),OFF,p,anchor='lm')
    return fr
if __name__=='__main__':
    sc=list(zip(T,[s1,s2,s3,s4,s5,s6,s7]))
    if len(sys.argv)>1:
        ts=[24.0,25.5,1.8,3.6,4.6,7.5,11.5,13.0,16.5,17.8,20.6,21.8,24.2]
        def render(t):
            i=max(k for k,(t0,_) in enumerate(sc) if t>=t0); return sc[i][1](t-sc[i][0])
        ims=[render(t).resize((270,480)) for t in ts]
        Wd=Image.new('RGB',(270*6,960))
        for i,im in enumerate(ims): Wd.paste(im,((i%6)*270,(i//6)*480))
        Wd.save('/home/claude/work/out/r1b_prev.png')
    else:
        pops=[.1,.6,1.1,2.25,3.1,3.6,4.1,5.3,5.8,6.3,7.4,9.3,10.9,11.5,14.1,15.0,15.9,17.2,18.6,19.9,20.3,22.5]
        build(sc,TOTAL,'2027-01-15_IG-FB-TT_R1_personas-mas-ia_v4.mp4',pops,[t-.02 for t in T[1:]],[CORAL,TEAL,YEL,CORAL,TEAL,YEL])
