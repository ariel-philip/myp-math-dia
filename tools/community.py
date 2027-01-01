"""Network-graph header. Run from the repository root."""
from common import *

random.seed(11)
l,d=new(); grid(d,64,16)
P=[]
t=0
while len(P)<62 and t<20000:
    t+=1; p=(random.uniform(20,W-20),random.uniform(20,H-20))
    if all(math.hypot(p[0]-q[0],p[1]-q[1])>150 for q in P): P.append(p)
E=set()
for i,p in enumerate(P):
    for j in sorted(range(len(P)),key=lambda j:math.hypot(P[j][0]-p[0],P[j][1]-p[1]))[1:4]: E.add((min(i,j),max(i,j)))
for i,j in E: d.line((P[i][0]*S,P[i][1]*S,P[j][0]*S,P[j][1]*S),fill=(215,238,250,130),width=3*S)
deg=[sum(i in e for e in E) for i in range(len(P))]
for (x,y),k in zip(P,deg):
    dot(d,x,y,8+k*2.6,245)
    if k>=5: d.ellipse(((x-38)*S,(y-38)*S,(x+38)*S,(y+38)*S),outline=(255,255,255,150),width=3*S)
save('community',l)
