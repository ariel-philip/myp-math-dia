"""Number spiral with the primes highlighted. Run from the repository root."""
import math
from PIL import Image, ImageDraw, ImageFont
W,H,S=2560,1000,2
w,h=W*S,H*S
bg=Image.new('RGB',(W//4,H//4)); p=bg.load()
for y in range(H//4):
    for x in range(W//4):
        t=min(1,math.hypot((x*4-W/2)/(W*.55),(y*4-H/2)/(H*1.0)))
        p[x,y]=(int(3+t*0),int(58+t*66),int(98+t*94))
im=bg.resize((w,h),Image.BICUBIC).convert('RGBA')
ly=Image.new('RGBA',(w,h),(255,255,255,0)); d=ImageDraw.Draw(ly)
prime=lambda n:n>1 and all(n%i for i in range(2,int(n**.5)+1))
G=math.pi*(3-math.sqrt(5)); c=66*S
for n in range(1,560):
    r=c*math.sqrt(n); a=n*G
    x=w/2+r*math.cos(a); y=h/2-r*math.sin(a)
    if not(-80<x<w+80 and -80<y<h+80): continue
    q=math.hypot((x-w/2)/(w*.27),(y-h/2)/(h*.27)); f=max(.10,min(1,(q-.6)/.75))
    R=46*S
    if prime(n):
        d.ellipse((x-R,y-R,x+R,y+R),fill=(255,255,255,int(240*f)))
        F=ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',38*S); col=(0,84,138,int(255*f))
    else:
        d.ellipse((x-R,y-R,x+R,y+R),outline=(190,225,245,int(70*f)),width=2*S)
        F=ImageFont.truetype('C:/Windows/Fonts/georgia.ttf',34*S); col=(205,232,248,int(150*f))
    d.text((x,y),str(n),font=F,fill=col,anchor='mm')
im=Image.alpha_composite(im,ly).convert('RGB').resize((W,H),Image.LANCZOS)
im.save('headers/number-theory.jpg',quality=92); print(im.size)
