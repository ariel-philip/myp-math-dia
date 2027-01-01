"""Shared canvas, colours and drawing helpers for the header images."""
import math,random
from PIL import Image, ImageDraw, ImageFont, ImageChops
W,H,S=2560,1000,2
w,h=W*S,H*S
FD='C:/Windows/Fonts/'
def fnt(n,s): return ImageFont.truetype(FD+n,int(s*S))
def rad(fn):
    im=Image.new('L',(W//4,H//4)); p=im.load()
    for y in range(H//4):
        for x in range(W//4): p[x,y]=int(255*fn(x*4,y*4))
    return im.resize((w,h),Image.BICUBIC)
bgr=Image.new('RGB',(W//4,H//4)); _p=bgr.load()
for y in range(H//4):
    for x in range(W//4):
        t=min(1,math.hypot((x*4-W/2)/(W*.55),(y*4-H/2)/H)); _p[x,y]=(3,int(58+t*66),int(98+t*94))
BG=bgr.resize((w,h),Image.BICUBIC).convert('RGBA')
MASK=rad(lambda x,y:max(.10,min(1,(math.hypot((x-W/2)/(W*.27),(y-H/2)/(H*.25))-.6)/.7)))
def new():
    l=Image.new('RGBA',(w,h),(255,255,255,0)); return l,ImageDraw.Draw(l)
def save(name,*layers):
    im=BG.copy()
    for l in layers:
        l.putalpha(ImageChops.multiply(l.getchannel('A'),MASK)); im=Image.alpha_composite(im,l)
    im=im.convert('RGB').resize((W,H),Image.LANCZOS); im.save(f'headers/{name}.jpg',quality=92); return im
PALE=(205,232,248)
def grid(d,step,a,major=5):
    for i,x in enumerate(range(0,W+1,step)): d.line((x*S,0,x*S,h),fill=PALE+(a*2 if i%major==0 else a,),width=S)
    for i,y in enumerate(range(0,H+1,step)): d.line((0,y*S,w,y*S),fill=PALE+(a*2 if i%major==0 else a,),width=S)
def curve(d,f,a,wd,x0=0,x1=W,col=(255,255,255)):
    pts=[(x*S,f(x)*S) for x in range(int(x0),int(x1)+1,3)]
    seg=[]
    for p in pts:
        if -200*S<p[1]<h+200*S: seg.append(p)
        else:
            if len(seg)>1: d.line(seg,fill=col+(a,),width=int(wd*S),joint='curve')
            seg=[]
    if len(seg)>1: d.line(seg,fill=col+(a,),width=int(wd*S),joint='curve')
def tx(d,x,y,s,size,a=255,f='cambriai.ttf',col=(255,255,255),anchor='mm'): d.text((x*S,y*S),s,font=fnt(f,size),fill=col+(a,),anchor=anchor)
def dot(d,x,y,r,a=255): d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=(255,255,255,a))
def rot(pts,a,cx,cy,k=1):
    c,s=math.cos(a),math.sin(a); return [((cx+k*(x*c-y*s))*S,(cy+k*(x*s+y*c))*S) for x,y in pts]

