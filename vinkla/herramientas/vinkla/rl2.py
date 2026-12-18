import sys; sys.path.insert(0,'/home/claude/work/tools')
from rl import *
import numpy as np
from vk import *
ISO=lambda px: isotype(px,SLATE,CORAL,TEAL)   # logo principal (13.png)
_WM=None
def wordmark():
    global _WM
    if _WM is None:
        im=Image.open('/mnt/user-data/uploads/06418638-image.png').convert('RGB')
        a=np.array(im).astype(int); bg=a[0,0]; d=np.abs(a-bg).sum(2); ys,xs=np.where(d>40)
        box=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
        al=np.clip(d*3,0,255).astype('uint8')   # soft alpha
        # unpremultiply colour: use the original colours, alpha from distance
        rgba=Image.fromarray(np.dstack([np.array(im),al])).crop(box)
        _WM=rgba
    return _WM
def mark(fr,p=1):
    bgp=fr.getpixel((300,242)); coral=sum(abs(bgp[i]-CORAL[i]) for i in range(3))<60
    if not coral:
        a=np.array(fr).astype(float); g=np.clip(1-np.abs(np.arange(H)-240)/300,0,1)[:,None,None]*.72
        a=a*(1-g)+np.array(SLATE)*g; fr.paste(Image.fromarray(a.astype('uint8')),(0,0))
    wm=wordmark(); w=176; wm=wm.resize((w,int(wm.height*w/wm.width)),Image.LANCZOS)
    if coral:
        arr=np.array(wm); isc=(arr[...,0]>180)&(arr[...,1]<150)
        arr[...,:3]=np.where(isc[...,None],np.array(SLATE),np.array(OFF)).astype('uint8'); wm=Image.fromarray(arr)
    paste_a(fr,ISO(64).convert('RGBA'),(70,210),p)
    paste_a(fr,wm,(70+64+16,int(242-wm.height/2)),p)
STY={'y':(YEL,SLATE),'t':(TEAL,SLATE),'c':(CORAL,OFF),'s':(SLATE,OFF)}
def hl(fr,x,y,text,f,style=None,p=1,dy=0,col=OFF):
    d=ImageDraw.Draw(fr,'RGBA'); asc,desc=f.getmetrics(); w=f.getlength(text); padx=26; padt=4; padb=10
    if style:
        bg,fg=STY[style]
        d.rounded_rectangle((x,y+dy,x+w+2*padx,y+dy+asc+desc+padt+padb),radius=22,fill=A(bg,p))
        d.text((x+padx,y+dy+padt+asc),text,font=f,fill=A(fg,p),anchor='ls')
    else:
        d.text((x+padx,y+dy+padt+asc),text,font=f,fill=A(col,p),anchor='ls')
    return asc+desc+padt+padb
def phrase(fr,lt,x,y,lines,f,gap=14):
    """lines: [(t_appear,text,style)]; stacked top-down from y"""
    for (t0,text,style) in lines:
        if lt>=t0:
            p,dy=appear(lt,t0,.4); h=hl(fr,x,y,text,f,style,p,dy)
        else: h=f.getmetrics()[0]+f.getmetrics()[1]+14
        y+=h+gap
def scrim(fr,amax=.88,y0=620):
    grad(fr,SLATE,y0,H,amax)
def pan(img,lt,dur,cx0,cx1,z0=1.0,z1=1.08):
    k=min(1,lt/dur); z=z0+(z1-z0)*k; ch=img.height/z; cw=ch*9/16
    cx=(cx0+(cx1-cx0)*k)*img.width; x=min(max(cx-cw/2,0),img.width-cw); y=(img.height-ch)/2
    return img.resize((W,H),Image.BILINEAR,box=(x,y,x+cw,y+ch))
def wipe_comp(old,new,p,col):
    p=ease(p); front=int(p*(W+260)); out=old.copy()
    if front-260>0: out.paste(new.crop((0,0,min(W,front-260),H)),(0,0))
    d=ImageDraw.Draw(out); d.rectangle((max(0,front-260),0,min(W,front),H),fill=col)
    return out
def build(scenes,total,name,pops,whooshes,wipes):
    """scenes: list of (t0,fn(lt)); wipes: colours per boundary"""
    def render(t):
        i=max(k for k,(t0,_) in enumerate(scenes) if t>=t0)
        fr=scenes[i][1](t-scenes[i][0])
        if i>0 and t-scenes[i][0]<0.42:
            old=scenes[i-1][1](t-scenes[i-1][0])
            fr=wipe_comp(old,fr,(t-scenes[i][0])/0.42,wipes[i-1])
        return fr
    sfx=f'/tmp/{name}.wav'; make_sfx(sfx,total,pops,whooshes)
    encode(render,total,name,sfx)
    return render
