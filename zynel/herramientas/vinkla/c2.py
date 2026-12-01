import sys; sys.path.insert(0,'/home/claude/work/tools')
from vk import *
from PIL import Image, ImageDraw
W,H=1080,1350; S=4
def tile_icon(kind,px,tile,glyph):
    """icon drawn centered on rounded tile, supersampled"""
    N=px*S; im=Image.new('RGBA',(N,N),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,N-1,N-1),radius=int(N*0.22),fill=tile)
    c=N/2; u=N/170  # unit = 1/170 of tile
    def P(x,y): return (c+x*u,c+y*u)
    if kind=='euro':
        d.ellipse((c-50*u,c-50*u,c+50*u,c+50*u),fill=glyph)
        d.text((c,c+2*u),'€',font=font(int(70*u),'Bold'),fill=tile,anchor='mm')
    elif kind=='cursor':
        pts=[(-26,-40),(-26,36),(-8,19),(6,46),(20,40),(7,14),(32,14)]
        # centre bbox
        xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; ox=(min(xs)+max(xs))/2; oy=(min(ys)+max(ys))/2
        d.polygon([P(x-ox,y-oy) for x,y in pts],fill=glyph)
    elif kind=='trend':
        pts=[(-46,26),(-12,-8),(6,10),(38,-24)]
        d.line([P(x,y) for x,y in pts],fill=glyph,width=int(11*u),joint='curve')
        for x,y in pts[1:3]: pass
        r=5.5*u
        for x,y in (pts[0],pts[-1]): 
            q=P(x,y); d.ellipse((q[0]-r,q[1]-r,q[0]+r,q[1]+r),fill=glyph)
        d.polygon([P(46,-34),P(46,2),P(10,-34)],fill=glyph)  # head
    elif kind=='card':
        d.rounded_rectangle((c-54*u,c-38*u,c+54*u,c+38*u),radius=10*u,fill=glyph)
        d.ellipse((c-40*u,c-22*u,c-16*u,c+2*u),fill=tile)
        d.pieslice((c-46*u,c+4*u,c-10*u,c+40*u),180,360,fill=tile)
        for i,w in enumerate((40,40,26)):
            y=c-20*u+i*17*u; d.rounded_rectangle((c-2*u,y,c-2*u+w*u,y+8*u),radius=4*u,fill=tile)
    elif kind=='funnel':
        pts=[(-48,-40),(48,-40),(10,6),(10,44),(-10,34),(-10,6)]
        xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; oy=(min(ys)+max(ys))/2
        d.polygon([P(x,y-oy) for x,y in pts],fill=glyph)
    elif kind=='target':
        for r,col in ((52,glyph),(38,tile),(26,glyph),(12,tile),(5,glyph)):
            d.ellipse((c-r*u,c-r*u,c+r*u,c+r*u),fill=col)
    return im.resize((px,px),Image.LANCZOS)
def paste(base,im,xy):
    base.alpha_composite(im,(int(xy[0]),int(xy[1])))
def footer(base,bg,y=1262):
    # isotype tile + tagline, centred as a group
    tile={SLATE:(TEAL,SLATE,YEL),OFF:(SLATE,YEL,CORAL),CORAL:(YEL,SLATE,CORAL),TEAL:(SLATE,CORAL,TEAL),YEL:(SLATE,YEL,CORAL)}[bg]
    iso=isotype(84,*tile); txt='RRSS | WEB | MARKETING | IA'; f=font(26,'Medium'); sp=3
    tw=sum(f.getlength(ch)+sp for ch in txt)-sp; gap=22; total=84+gap+tw; x0=(W-total)/2
    paste(base,iso,(x0,y-42))
    col=OFF if bg in (SLATE,CORAL) else SLATE
    d=ImageDraw.Draw(base); x=x0+84+gap
    for ch in txt:
        d.text((x,y),ch,font=f,fill=col,anchor='lm'); x+=f.getlength(ch)+sp
BODY={'CPL':('Coste por lead','Lo que te cuesta conseguir un contacto interesado: inversión dividida entre leads. Sin él, no sabes si tu publicidad funciona.'),
'CTR':('Porcentaje de clics','De cada 100 personas que ven tu anuncio, cuántas hacen clic. Si es bajo, suele fallar el mensaje o la imagen.'),
'ROAS':('Retorno publicitario','Cuántos euros facturas por cada euro invertido en anuncios. Un ROAS de 4 son 4 € por cada 1 €.'),
'CRM':('Tu base de contactos','Donde vive cada contacto: de dónde vino, qué dijo y en qué punto está. Sin CRM, los leads se pierden en el WhatsApp.'),
'EMBUDO':('Del interés a la compra','El camino desde que alguien te conoce hasta que compra. Cada etapa necesita su propio mensaje.'),
'LEAD':('Contacto con intención','Encaja con lo que vendes y tiene intención real de compra. Mejor 10 así que 100 curiosos.')}
# (key, bg, acronym colour, text colour, tile colour, glyph colour, icon)
SL=[('CPL',SLATE,YEL,OFF,YEL,SLATE,'euro'),('CTR',OFF,CORAL,SLATE,CORAL,OFF,'cursor'),('ROAS',CORAL,OFF,OFF,SLATE,OFF,'trend'),
    ('CRM',TEAL,SLATE,SLATE,YEL,SLATE,'card'),('EMBUDO',SLATE,TEAL,OFF,TEAL,SLATE,'funnel'),('LEAD',YEL,SLATE,SLATE,SLATE,YEL,'target')]
def slide(i,key,bg,acr,txt,tile,glyph,icon):
    im=Image.new('RGBA',(W,H),bg); d=ImageDraw.Draw(im)
    paste(im,tile_icon(icon,176,tile,glyph),((W-176)/2,120))
    if key=='LEAD':
        d.text((W/2,410),'LEAD',font=font(128,'Bold'),fill=acr,anchor='mm')
        d.text((W/2,530),'CUALIFICADO',font=font(128,'Bold'),fill=acr,anchor='mm')
        yt=690
    else:
        d.text((W/2,455),key,font=font(230,'Bold'),fill=acr,anchor='mm'); yt=690
    t,b=BODY[key]
    d.text((W/2,yt),t,font=font(66,'Bold'),fill=txt,anchor='mm')
    f=font(42,'Regular'); ls=wrap(b,f,820)
    y=yt+92
    for l in ls:
        d.text((W/2,y),l,font=f,fill=txt,anchor='mm'); y+=60
    footer(im,bg)
    return im
def cover():
    im=Image.new('RGBA',(W,H),OFF); d=ImageDraw.Draw(im)
    ph=Image.open('/home/claude/work/orig/2027-01-26_IG-FB_C2_glosario-360_01.jpg').convert('RGB').crop((0,0,1080,930)).convert('RGBA')
    im.alpha_composite(ph,(0,0))
    f=font(66,'Bold'); 
    l1a='Glosario 360: '; hl='6 siglas'
    wa=f.getlength(l1a); wh=f.getlength(hl); pad=22; total=wa+wh+2*pad; x0=(W-total)/2; y=1040
    d.text((x0,y),l1a,font=f,fill=SLATE,anchor='lm')
    bx0=x0+wa; d.rounded_rectangle((bx0,y-52,bx0+wh+2*pad,y+52),radius=16,fill=CORAL)
    d.text((bx0+pad,y),hl,font=f,fill=OFF,anchor='lm')
    d.text((W/2,y+96),'que debes conocer',font=f,fill=SLATE,anchor='mm')
    footer(im,OFF)
    return im
def last():
    im=Image.new('RGBA',(W,H),CORAL); d=ImageDraw.Draw(im)
    f=font(66,'Bold'); a='¿Qué sigla te '; hl='falta?'
    wa=f.getlength(a); wh=f.getlength(hl); pad=22; total=wa+wh+2*pad; x0=(W-total)/2; y=135
    d.text((x0,y),a,font=f,fill=OFF,anchor='lm')
    bx0=x0+wa; d.rounded_rectangle((bx0,y-52,bx0+wh+2*pad,y+52),radius=16,fill=SLATE)
    d.text((bx0+pad,y),hl,font=f,fill=OFF,anchor='lm')
    old=Image.open('/home/claude/work/orig/2027-01-26_IG-FB_C2_glosario-360_08.jpg').convert('RGB').crop((98,219,982,1103)).resize((880,880),Image.LANCZOS)
    m=Image.new('L',(880*4,880*4),0); ImageDraw.Draw(m).rounded_rectangle((0,0,880*4-1,880*4-1),radius=40*4,fill=255); m=m.resize((880,880),Image.LANCZOS)
    g=Image.new('RGBA',(880,880)); g.paste(old,(0,0)); g.putalpha(m)
    im.alpha_composite(g,(100,230))
    footer(im,CORAL)
    return im
if __name__=='__main__':
    outs=[cover()]+[slide(i,*s) for i,s in enumerate(SL)]+[last()]
    for i,im in enumerate(outs,1):
        im.convert('RGB').save(f'/home/claude/work/out/2027-01-26_IG-FB_C2_glosario-360_{i:02d}.jpg',quality=95)
    Wd=Image.new('RGB',(4*540,2*675))
    for i,im in enumerate(outs): Wd.paste(im.convert('RGB').resize((540,675)),((i%4)*540,(i//4)*675))
    Wd.save('/home/claude/work/out/c2sheet.png')
