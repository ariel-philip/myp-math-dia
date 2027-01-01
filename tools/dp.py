"""DP Math hub, SL and HL headers. Run from the repository root."""
from common import *

# DP hub: area under a curve
l,d=new(); grid(d,64,22)
f=lambda x:560-230*math.sin((x-200)/330)-70*math.sin(x/170)
for i,x in enumerate(range(64,W-64,64)):
    y=f(x+32); d.rectangle((x*S,y*S,(x+64)*S,880*S),fill=(205,232,248,46 if i%2 else 70),outline=(255,255,255,120),width=2*S)
d.line((0,880*S,w,880*S),fill=(255,255,255,190),width=3*S)
curve(d,f,240,6); A=save('dp',l)
# SL: unit circle unrolled into a sine wave
l,d=new(); grid(d,64,22)
cx,cy,r=330,500,230
d.line((0,cy*S,w,cy*S),fill=(255,255,255,170),width=3*S)
d.line((cx*S,(cy-300)*S,cx*S,(cy+300)*S),fill=(255,255,255,120),width=2*S)
d.ellipse(((cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S),outline=(255,255,255,235),width=5*S)
for k in range(12):
    a=k*math.pi/6; px,py=cx+r*math.cos(a),cy-r*math.sin(a)
    d.line((cx*S,cy*S,px*S,py*S),fill=PALE+(90,),width=2*S); dot(d,px,py,9,220)
curve(d,lambda x:cy-r*math.sin((x-620)/195),240,6,620,W)
curve(d,lambda x:cy-r*math.cos((x-620)/195),110,3,620,W)
for k in range(1,20):
    x=620+k*195*math.pi/6
    if x<W: dot(d,x,cy-r*math.sin(k*math.pi/6),8,220)
B=save('dpsl',l)
# HL: wireframe surface
l,d=new()
def P(u,v):
    q=math.hypot(u,v)*1.9; z=math.sin(q)/q if q>1e-6 else 1
    return ((W/2+(u-v)*150)*S,(560+(u+v)*52-z*330)*S)
R=[i/5 for i in range(-42,43)]
for a in R:
    for g in (lambda t,a=a:P(a,t),lambda t,a=a:P(t,a)):
        d.line([g(t/5) for t in range(-42,43)],fill=(215,238,250,150),width=2*S,joint='curve')
C=save('dphl',l)
