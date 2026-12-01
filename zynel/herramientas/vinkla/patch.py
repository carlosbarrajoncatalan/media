import sys; sys.path.insert(0,'/home/claude/work/tools')
from vk import *
import numpy as np, subprocess, cv2
from PIL import Image, ImageDraw
src,dst,mode=sys.argv[1],sys.argv[2],sys.argv[3]
GATE=20.6 if mode=='r1' else 22.3
W,H=1080,1920
TILE=isotype(66,TEAL,SLATE,YEL); BIG=isotype(312,TEAL,SLATE,YEL)
def mark_text(bright):
    im=Image.new('RGBA',(190,40),(0,0,0,0)); d=ImageDraw.Draw(im); f=font(22,'Medium'); x=0
    col=(60,76,89,170) if bright else (242,235,236,175)
    for ch in 'VINKLA360': d.text((x,20),ch,font=f,fill=col,anchor='lm'); x+=f.getlength(ch)+4
    return im
TX=(np.array([11,43,62]))
def near(c,t,tol): return np.all(np.abs(c.astype(int)-np.array(t))<tol)
def over(fr,im,x,y,p=1.0):
    im=im.convert('RGBA'); a=im.split()[3].point(lambda v:int(v*p)); fr.paste(im.convert('RGB'),(x,y),a)
cta_font=font(50,'Bold')
def cta_pill(text):
    w=int(cta_font.getlength(text))+2*52; h=132
    im=Image.new('RGBA',(w*3,h*3),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,w*3-1,h*3-1),radius=66*3,fill=YEL+(255,))
    d.text((w*3/2,h*3/2-3),text,font=ImageFont.truetype(FONT,150) if False else font(150,'Bold'),fill=SLATE+(255,),anchor='mm')
    return im.resize((w,h),Image.LANCZOS)
PILL=cta_pill('Hablemos en VINKLA') if mode=='r1' else None
dec=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',src,'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',dst],stdin=subprocess.PIPE)
n=0; sz=W*H*3
while True:
    b=dec.stdout.read(sz)
    if len(b)<sz: break
    a=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
    # --- small top-left mark ---
    tile=a[268,90]; tpx=a[268,240]; has=near(tile,TX,30)
    band=lambda c:(near(c,CORAL,40) or near(c,TEAL,40))
    if has or band(tile):
        fr=Image.fromarray(a)
        if not band(tpx):
            m=np.zeros((H,W),np.uint8); m[232:304,160:318]=255
            sub=cv2.inpaint(a[220:320,70:340],m[220:320,70:340],6,cv2.INPAINT_TELEA); a[220:320,70:340]=sub
            fr=Image.fromarray(a); bright=a[268,330].mean()>190
            over(fr,mark_text(bright),167,250)
        if has: fr.paste(TILE.convert('RGB'),(82,234),TILE.split()[3])
        a=np.array(fr)
    # --- end card ---
    bgc=a[650,40].astype(float); c=a[650,110].astype(float); d=bgc-TX; den=float((d*d).sum()); p=0
    if den>2000: p=max(0,min(1,float(((bgc-c)*d).sum())/den))
    reg=a[540:760,150:340].astype(int); tealf=(np.abs(reg-np.array(TEAL)).sum(2)<90).mean()
    navy=(np.abs(a[520:780,100:370].astype(int)-TX).sum(2)<60).mean()
    tsec=n/30.0
    if tsec>=GATE and (navy>0.03 or tealf>0.003):
        pp=1
        fr=Image.fromarray(a); over(fr,BIG,77,493,pp)
        if PILL is not None:
            yc=a[1451,100].astype(float)
            if near(yc,YEL,40): fr.paste(PILL.convert('RGB'),(80,1386),PILL.split()[3])
        a=np.array(fr)
    enc.stdin.write(a.tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('frames',n)
