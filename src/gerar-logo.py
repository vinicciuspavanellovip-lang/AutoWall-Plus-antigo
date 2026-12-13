# Logo do AutoWall Plus: por do sol (papel de parede) + play de vidro. Gera PNG 1024 e ICO.
import sys, math, os
from PIL import Image, ImageDraw, ImageFilter, ImageChops
OUT=os.path.dirname(os.path.abspath(__file__)); N=1024; K=2; S=N*K
def squircle(size,m,n=5.0):
    im=Image.new('L',(size,size),0); c=size/2; r=c-m
    p=[(c+r*math.copysign(abs(math.cos(a))**(2/n),math.cos(a)), c+r*math.copysign(abs(math.sin(a))**(2/n),math.sin(a))) for a in [i*2*math.pi/1440 for i in range(1440)]]
    ImageDraw.Draw(im).polygon(p,fill=255); return im
def grad(stops,size):
    g=Image.new('RGB',(1,size))
    for y in range(size):
        t=y/(size-1)
        for (a,ca),(b,cb) in zip(stops,stops[1:]):
            if a<=t<=b:
                k=(t-a)/(b-a); g.putpixel((0,y),tuple(round(ca[i]+(cb[i]-ca[i])*k) for i in range(3))); break
    return g.resize((size,size))
def hill(base,amp,ph,per):
    m=Image.new('L',(S,S),0); pts=[(x,S*(base+amp*math.sin(x/S*2*math.pi*per+ph))) for x in range(0,S+1,4)]
    ImageDraw.Draw(m).polygon(pts+[(S,S),(0,S)],fill=255); return m
def tri(cx,cy,r,rad):
    # triangulo de cantos redondos, levemente deslocado para parecer centralizado
    m=Image.new('L',(S,S),0); d=ImageDraw.Draw(m)
    p=[(cx+r*math.cos(a),cy+r*math.sin(a)) for a in (0,2*math.pi/3,4*math.pi/3)]
    d.polygon(p,fill=255); d.line(p+[p[0],p[1]],fill=255,width=int(rad*2),joint='curve')
    for x,y in p: d.ellipse([x-rad,y-rad,x+rad,y+rad],fill=255)
    return m
def make(small):
    im=grad([(0,(58,28,150)),(.38,(176,38,160)),(.68,(255,78,92)),(1,(255,168,76))],S)
    if not small:
        sun=Image.new('L',(S,S),0); ImageDraw.Draw(sun).ellipse([S*.2,S*.2,S*.8,S*.8],fill=120)
        im.paste(Image.new('RGB',(S,S),(255,190,140)),mask=sun.filter(ImageFilter.GaussianBlur(S*.09)))
        im.paste(Image.new('RGB',(S,S),(120,24,120)),mask=hill(.74,.045,.6,1).point(lambda v:v*200//255))
        im.paste(Image.new('RGB',(S,S),(52,16,92)),mask=hill(.84,.05,3.3,1.0))
    sh=tri(S*.475,S*.515,S*(.2 if not small else .24),S*.05).filter(ImageFilter.GaussianBlur(S*.025))
    im.paste(Image.new('RGB',(S,S),(40,6,60)),mask=sh.point(lambda v:v*110//255))
    t=tri(S*.475,S*.5,S*(.2 if not small else .24),S*.05)
    im.paste(Image.new('RGB',(S,S),(255,255,255)),mask=t)
    # brilho na borda de cima
    a=squircle(S,S*.04); inner=squircle(S,S*.052); ring=ImageChops.subtract(a,inner)
    fade=Image.linear_gradient('L').resize((S,S)).point(lambda v:max(0,170-v))
    if not small: im.paste(Image.new('RGB',(S,S),(255,255,255)),mask=ImageChops.multiply(ring,fade))
    if small: a=squircle(S,S*.015)
    im=im.convert('RGBA'); im.putalpha(a); return im.resize((N,N),Image.LANCZOS)
big,small=make(False),make(True)
big.save(OUT+'/logo-1024.png'); sizes=[256,128,64,48,40,32,24,20,16]
fr=[(big if s>=48 else small).resize((s,s),Image.LANCZOS) for s in sizes]
fr[0].save(OUT+'/../AutoWallPlus.ico',sizes=[(s,s) for s in sizes],append_images=fr[1:])
sheet=Image.new('RGB',(900,320),(32,33,38)); ImageDraw.Draw(sheet).rectangle([0,270,900,320],fill=(240,240,244)); x=20
for s,f in zip(sizes,fr):
    sheet.paste(f,(x,20),f); 
    if s<=48: sheet.paste(f,(x,272),f)
    x+=s+16
sheet.save(OUT+'/folha.png')
