import sys; sys.path.insert(0,'/home/claude/work/tools')
from rl import *
U='/mnt/user-data/uploads/'
def prep(path,cw,ch):
    im=Image.open(path).convert('RGB'); s=max(cw/im.width,ch/im.height)*1.0
    im=im.resize((int(im.width*s+.5),int(im.height*s+.5)),Image.LANCZOS)
    x=(im.width-cw)//2; y=(im.height-ch)//2
    return im.crop((x,y,x+cw,y+ch))
def rmask(cw,ch,r=52):
    m=Image.new('L',(cw*3,ch*3),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw*3-1,ch*3-1),radius=r*3,fill=255); return m.resize((cw,ch),Image.LANCZOS)
CARDS={ 'p1':(760,1140,'916722db-image.jpg'),'p2':(960,640,'055bfd61-image.jpg'),'p3':(960,640,'aad553cc-image.jpg'),'p4':(960,640,'645b68db-image.jpg')}
IM={}; MK={}
for k,(cw,ch,f) in CARDS.items(): IM[k]=prep(U+f,cw,ch); MK[k]=rmask(cw,ch)
def card(fr,k,cx,cy,lt,dur,p=1,dy=0):
    cw,ch,_=CARDS[k]; z=1.0+0.07*min(1,lt/dur); w=cw/z; h=ch/z
    x=(cw-w)*.5; y=(ch-h)*.5
    ph=IM[k].resize((cw,ch),Image.BILINEAR,box=(x,y,x+w,y+h))
    x0=int(cx-cw/2); y0=int(cy-ch/2+dy)
    # soft shadow
    sh=Image.new('L',(cw+160,ch+160),0); ImageDraw.Draw(sh).rounded_rectangle((80,100,cw+80,ch+100),radius=52,fill=int(70*p))
    from PIL import ImageFilter
    sh=sh.filter(ImageFilter.GaussianBlur(28)); fr.paste(Image.new('RGB',sh.size,(20,28,34)),(x0-80,y0-80),sh)
    m=MK[k].point(lambda v:int(v*p)); fr.paste(ph,(x0,y0),m)
B=[0,4.2,8.0,12.0,16.0]; TOTAL=19.6
def render(t):
    if t>=B[4]: return endcard(t,B[4],'¿Quieres un equipo así para tu marca?','IA para lo repetitivo.|Personas para lo que importa.')
    s=max(i for i in range(4) if t>=B[i]); lt=t-B[s]; dur=B[s+1]-B[s]
    if s==0:
        fr=Image.new('RGB',(W,H),SLATE)
        p,dy=appear(lt,.15); lines_c(fr,(540,340),'¿La IA va a quitarte el trabajo?',font(88,'Bold'),OFF,900,108,p,dy)
        p,dy=appear(lt,.5,.55); card(fr,'p1',540,1170,lt,dur,p,dy)
    if s==1:
        fr=Image.new('RGB',(W,H),YEL)
        p,dy=appear(lt,.15); text_c(fr,(540,470),'No.',font(300,'Bold'),SLATE,p,dy)
        p,dy=appear(lt,.5,.55); card(fr,'p2',540,1010,lt,dur,p,dy)
        p,dy=appear(lt,1.3); lines_c(fr,(540,1480),'Pero sí el trabajo repetitivo.',font(78,'Bold'),SLATE,900,96,p,dy)
    if s==2:
        fr=Image.new('RGB',(W,H),TEAL)
        p,dy=appear(lt,.15); lines_c(fr,(540,480),'La IA se encarga de lo repetitivo.',font(88,'Bold'),SLATE,900,108,p,dy)
        p,dy=appear(lt,.5,.55); card(fr,'p3',540,1030,lt,dur,p,dy)
        p,dy=appear(lt,1.4); text_c(fr,(540,1470),'Tareas, respuestas, seguimientos.',font(56,'Medium'),SLATE,p,dy)
    if s==3:
        fr=Image.new('RGB',(W,H),CORAL)
        p,dy=appear(lt,.15); lines_c(fr,(540,560),'Las personas, de la estrategia y la creatividad.',font(82,'Bold'),OFF,900,102,p,dy)
        p,dy=appear(lt,.5,.55); card(fr,'p4',540,1130,lt,dur,p,dy)
    if s>0 and lt<0.2: fr=blend(fr,SLATE,(0.2-lt)/0.2*.8)
    return fr
if __name__=='__main__':
    if len(sys.argv)>1:
        ts=[1.5,3.5,5.5,7.5,9.5,11.5,13.5,15.5,17.0,18.5]
        ims=[render(t).resize((270,480)) for t in ts]
        Wd=Image.new('RGB',(270*5,960))
        for i,im in enumerate(ims): Wd.paste(im,((i%5)*270,(i//5)*480))
        Wd.save('/home/claude/work/out/r1prev.png')
    else:
        pops=[.15,.7,4.4,4.8,5.6,8.2,8.6,9.4,12.2,12.6,16.2,17.0,17.6,18.2]
        make_sfx('/tmp/r1.wav',TOTAL,pops,[4.15,7.95,11.95,15.95])
        encode(render,TOTAL,'2027-01-15_IG-FB-TT_R1_personas-mas-ia_vinkla.mp4','/tmp/r1.wav')
