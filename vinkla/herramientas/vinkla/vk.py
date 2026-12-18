import subprocess, io, os
from PIL import Image, ImageDraw, ImageFont
FONT='/home/claude/zynel-media/brand/fonts/SpaceGrotesk-VariableFont_wght.ttf'
SLATE=(0x3C,0x4C,0x59); TEAL=(0x5E,0xBF,0xB5); YEL=(0xF2,0xA7,0x1B); CORAL=(0xF2,0x63,0x63); OFF=(0xF2,0xEB,0xEC)
_fc={}
def font(size,w='Bold'):
    k=(size,w)
    if k not in _fc:
        f=ImageFont.truetype(FONT,size); f.set_variation_by_name(w.encode()); _fc[k]=f
    return _fc[k]
GLYPH=open('/home/claude/work/glyph_a.txt').read()
def hexc(c): return '#%02X%02X%02X'%c
_ic={}
def isotype(px,bg,a,tri):
    k=(px,bg,a,tri)
    if k in _ic: return _ic[k]
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1536" height="1536" viewBox="0 0 1536 1536">
<rect width="1536" height="1536" rx="75" fill="{hexc(bg)}"/>
<g transform="translate(198.832052 1204.615725)"><path fill="{hexc(a)}" d="{GLYPH}"/></g>
<polygon fill="{hexc(tri)}" points="1047.44,839.13 1220.89,740.02 1220.89,938.25"/></svg>'''
    p=subprocess.run(['rsvg-convert','-w',str(px),'-h',str(px)],input=svg.encode(),capture_output=True,check=True).stdout
    im=Image.open(io.BytesIO(p)).convert('RGBA'); _ic[k]=im; return im
def logo(px_w, page=1):
    """wordmark with claim from Identidad.pdf page (1=slate bg) cropped to content, returns RGBA on slate"""
    svg=open(f'/home/claude/work/logo{page}.svg').read()
    p=subprocess.run(['rsvg-convert','-w','3000'],input=svg.encode(),capture_output=True,check=True).stdout
    im=Image.open(io.BytesIO(p)).convert('RGB')
    import numpy as np
    a=np.array(im).astype(int); bg=a[200,200]
    m=(abs(a-bg).sum(2)>40); ys,xs=np.where(m[100:-100,100:-100]); ys+=100; xs+=100
    c=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)); h=int(c.height*px_w/c.width)
    return c.resize((px_w,h),Image.LANCZOS)
def center_text(d,xy,text,f,fill,anchor='mm'):
    d.text(xy,text,font=f,fill=fill,anchor=anchor)
def wrap(text,f,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if f.getlength(t)<=maxw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
