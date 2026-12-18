import sys; sys.path.insert(0,'/home/claude/work/tools')
from vk import *
from PIL import Image, ImageDraw
import numpy as np, subprocess, os, wave
W,H,FPS=1080,1920,30
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def appear(t,t0,dur=0.38): 
    p=ease((t-t0)/dur); return p, int((1-p)*46)
def A(c,a): return (c[0],c[1],c[2],int(255*max(0,min(1,a))))
def blend(fr,col,a): 
    if a<=0: return fr
    return Image.blend(fr,Image.new('RGB',fr.size,col),min(1,a))
_grad={}
def grad(fr,col,y0,y1,amax):
    k=(col,y0,y1,amax)
    if k not in _grad:
        a=np.zeros((H,W),'uint8')
        for y in range(H):
            p=min(1,max(0,(y-y0)/(y1-y0))) if y1>y0 else 0
            a[y,:]=int(255*amax*p)
        _grad[k]=(Image.new('RGB',(W,H),col),Image.fromarray(a))
    s,m=_grad[k]; fr.paste(s,(0,0),m)
def text_c(fr,xy,s,f,fill,p=1,dy=0,anchor='mm',sp=0):
    d=ImageDraw.Draw(fr,'RGBA')
    if sp:
        tw=sum(f.getlength(c)+sp for c in s)-sp; x=xy[0]-tw/2
        for c in s: d.text((x,xy[1]+dy),c,font=f,fill=A(fill,p),anchor='lm'); x+=f.getlength(c)+sp
    else: d.text((xy[0],xy[1]+dy),s,font=f,fill=A(fill,p),anchor=anchor)
def lines_c(fr,xy,s,f,fill,maxw,lh,p=1,dy=0):
    ls=wrap(s,f,maxw); y0=xy[1]-(len(ls)-1)*lh/2
    for i,l in enumerate(ls): text_c(fr,(xy[0],y0+i*lh),l,f,fill,p,dy)
    return len(ls)
def chip(fr,xy,s,f,bg,fg,p=1,dy=0,padx=44,pady=26,r=28,anchor_x='c'):
    d=ImageDraw.Draw(fr,'RGBA'); w=f.getlength(s)+2*padx; h=f.size+2*pady
    x0=xy[0]-w/2 if anchor_x=='c' else xy[0]; y0=xy[1]-h/2+dy
    d.rounded_rectangle((x0,y0,x0+w,y0+h),radius=r,fill=A(bg,p))
    d.text((x0+w/2,y0+h/2-f.size*0.04),s,font=f,fill=A(fg,p),anchor='mm'); return w,h
def bubble(fr,x,y,s,f,bg,fg,side='l',maxw=700,p=1,dy=0,pad=34):
    d=ImageDraw.Draw(fr,'RGBA'); ls=wrap(s,f,maxw); lh=int(f.size*1.22)
    w=max(f.getlength(l) for l in ls)+2*pad; h=len(ls)*lh+2*pad-8
    x0=x if side=='l' else x-w; y0=y+dy
    d.rounded_rectangle((x0,y0,x0+w,y0+h),radius=46,fill=A(bg,p))
    for i,l in enumerate(ls): d.text((x0+pad,y0+pad-4+i*lh+lh/2),l,font=f,fill=A(fg,p),anchor='lm')
    return h
def paste_a(fr,im,xy,p=1):
    im=im.convert('RGBA'); a=im.split()[3].point(lambda v:int(v*p)); fr.paste(im.convert('RGB'),(int(xy[0]),int(xy[1])),a)
def endcard(t,t0,l1,l2,cta='HABLEMOS EN VINKLA'):
    fr=Image.new('RGB',(W,H),SLATE)
    lg=logo(800); p,dy=appear(t,t0,.5); paste_a(fr,lg.convert('RGBA'),((W-lg.width)/2,380+dy),p)
    p,dy=appear(t,t0+.5); n=lines_c(fr,(540,930),l1,font(84,'Bold'),OFF,880,104,p,dy)
    p,dy=appear(t,t0+1.1)
    L=l2.split('|'); y0=930+n*104/2+80
    for i,l in enumerate(L): text_c(fr,(540,y0+i*64),l,font(50,'Regular'),OFF,p*0.92,dy)
    p,dy=appear(t,t0+1.7); chip(fr,(540,1390),cta,font(64,'Bold'),YEL,SLATE,p,dy,padx=56,pady=34,r=44)
    p,dy=appear(t,t0+2.2); text_c(fr,(540,1585),'RRSS | WEB | MARKETING | IA',font(38,'Medium'),OFF,p,dy,sp=4)
    return fr
def kb(im,t,dur,z0=1.0,z1=1.07,cx=.5,cy=.5):
    z=z0+(z1-z0)*min(1,t/dur); w=im.width/z; h=im.height/z
    x=(im.width-w)*cx; y=(im.height-h)*cy
    return im.resize((W,H),Image.BILINEAR,box=(x,y,x+w,y+h))
def encode(render,total,name,sfx):
    d=f'/tmp/{name}_fr'; os.makedirs(d,exist_ok=True)
    n=int(total*FPS)
    for i in range(n):
        render(i/FPS).save(f'{d}/{i:04d}.jpg',quality=94)
    subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(FPS),'-i',f'{d}/%04d.jpg','-i',sfx,'-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'/home/claude/work/out/{name}'],check=True)
def make_sfx(path,total,pops,whooshes):
    sr=44100; n=int(sr*total); y=np.zeros(n)
    rng=np.random.default_rng(3)
    for t in pops:
        i=int(t*sr); L=int(.16*sr); x=np.arange(L)/sr
        s=np.sin(2*np.pi*(660+420*np.exp(-x*40))*x)*np.exp(-x*28)*0.22
        y[i:i+L]+=s[:max(0,min(L,n-i))] if i<n else 0
    for t in whooshes:
        i=int(t*sr); L=int(.30*sr); x=np.arange(L)/sr
        z=rng.standard_normal(L); k=np.ones(60)/60; z=np.convolve(z,k,'same')  # lowpass noise
        env=np.sin(np.pi*x/.30)**2*0.30; y[i:i+L]+=(z*env)[:max(0,min(L,n-i))]
    y=np.clip(y,-1,1); w=wave.open(path,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y*32767).astype('int16').tobytes()); w.close()
