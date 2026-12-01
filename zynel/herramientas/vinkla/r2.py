import sys; sys.path.insert(0,'/home/claude/work/tools')
from rl import *
FR='/home/claude/work/reel/fr'
cache={}
def vf(v,k):
    key=(v,k)
    if key not in cache:
        if len(cache)>40: cache.clear()
        cache[key]=Image.open(f'{FR}/{v}/{k:04d}.jpg').convert('RGB')
    return cache[key]
B=[0,4.2,8.4,12.4,16.0]; TOTAL=19.6
def render(t):
    if t>=B[4]: return endcard(t,B[4],'Automatiza la primera respuesta.','Que ningún mensaje|se quede esperando.')
    s=max(i for i in range(4) if t>=B[i]); lt=t-B[s]; v=f'v{s+1}'
    k=min(int(lt*FPS)+1,{0:132,1:133,2:126,3:114}[s])
    fr=kb(vf(v,k),lt,B[s+1]-B[s],1.0,1.06)
    if s==0:
        fr=blend(fr,SLATE,.42); grad(fr,SLATE,700,1500,.35)
        p,dy=appear(lt,.2,.5); text_c(fr,(540,800),'23:40',font(300,'Bold'),OFF,p,dy)
        p,dy=appear(lt,1.0); text_c(fr,(540,1050),'Un cliente te escribe.',font(76,'Bold'),OFF,p,dy)
    if s==1:
        fr=blend(fr,SLATE,.40); grad(fr,SLATE,900,1700,.45)
        d=ImageDraw.Draw(fr,'RGBA'); p,dy=appear(lt,.1)
        d.rounded_rectangle((70,150+dy,1010,330+dy),radius=44,fill=A(SLATE,.92*p))
        d.ellipse((104,196+dy,184,276+dy),fill=A(TEAL,p)); d.text((144,238+dy),'C',font=font(48,'Bold'),fill=A(SLATE,p),anchor='mm')
        d.text((214,214+dy),'Cliente nuevo',font=font(50,'Bold'),fill=A(OFF,p),anchor='lm')
        d.text((214,278+dy),'WhatsApp · 23:40',font=font(38,'Regular'),fill=A(TEAL,p),anchor='lm')
        f=font(54,'Medium')
        p,dy=appear(lt,.6); bubble(fr,70,820,'Hola, ¿tenéis hueco para mañana?',f,OFF,SLATE,'l',760,p,dy)
        p,dy=appear(lt,1.5); bubble(fr,70,1040,'¿Y cuánto cuesta?',f,OFF,SLATE,'l',760,p,dy)
        p,dy=appear(lt,2.4); bubble(fr,70,1200,'¿Hola…?',f,OFF,SLATE,'l',760,p,dy)
        p,dy=appear(lt,3.2); chip(fr,(540,1560),'¿Quién contesta?',font(90,'Bold'),YEL,SLATE,p,dy,padx=56,pady=36,r=40)
    if s==2:
        fr=blend(fr,SLATE,.46); grad(fr,SLATE,900,1700,.35)
        p,dy=appear(lt,.1); chip(fr,(540,190),'CON UN CHATBOT',font(58,'Bold'),TEAL,SLATE,p,dy,padx=46,pady=28,r=34)
        f=font(52,'Medium')
        p,dy=appear(lt,.4); bubble(fr,70,330,'Hola, ¿tenéis hueco para mañana?',f,OFF,SLATE,'l',760,p,dy)
        p,dy=appear(lt,1.1); bubble(fr,1010,560,'¡Hola! Sí, mañana a las 10:00. ¿Te lo reservo?',f,TEAL,SLATE,'r',760,p,dy)
        p,dy=appear(lt,1.8); w,h=chip(fr,(540,930),'Respondido en 2 s',font(46,'Bold'),YEL,SLATE,p,dy,padx=40,pady=22,r=30)
        p,dy=appear(lt,2.3); chip(fr,(540,1290),'24/7',font(200,'Bold'),CORAL,OFF,p,dy,padx=70,pady=34,r=36)
        p,dy=appear(lt,2.9); text_c(fr,(540,1560),'Sin pausas, sin esperas.',font(70,'Bold'),OFF,p,dy)
    if s==3:
        fr=blend(fr,SLATE,.30); grad(fr,SLATE,800,1700,.62)
        p,dy=appear(lt,.1); chip(fr,(540,230),'09:00',font(80,'Bold'),YEL,SLATE,p,dy,padx=54,pady=30,r=36)
        p,dy=appear(lt,.5); lines_c(fr,(540,1250),'Y tu equipo retoma por la mañana.',font(92,'Bold'),OFF,900,112,p,dy)
        p,dy=appear(lt,1.6); text_c(fr,(540,1620),'Con el cliente ya atendido.',font(60,'Medium'),OFF,p*.95,dy)
    if s>0 and lt<0.2: fr=blend(fr,SLATE,(0.2-lt)/0.2*.8)
    return fr
if __name__=='__main__':
    pops=[.4,1.1,4.8,5.7,6.6,7.4,8.5,9.2,9.9,10.2,10.7,11.3,12.9,16.5]
    make_sfx('/tmp/r2.wav',TOTAL,pops,[4.15,8.35,12.35,15.95])
    encode(render,TOTAL,'2027-01-21_IG-FB-TT_R2_quien-contesta_vinkla.mp4','/tmp/r2.wav')
