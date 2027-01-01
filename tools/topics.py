"""Topic, home and audience headers. Run from the repository root."""
from common import *

# algebra: graphs on axes
l,d=new(); grid(d,64,26)
for k,a in [(1,235),(.45,120),(2.2,120)]:
    curve(d,lambda x,k=k:720-k*((x-448)/20)**2,a,5 if a>200 else 3)
curve(d,lambda x:500-75*(((x-2080)/160)**3-3*((x-2080)/160)),235,5,1500,W)
curve(d,lambda x:500-.4*(x-2080),120,3,1500,W)
for X in(448,2080):
    d.line((X*S,0,X*S,h),fill=(255,255,255,170),width=3*S)
d.line((0,720*S,w,720*S),fill=(255,255,255,170),width=3*S)
dot(d,448,720,13); dot(d,2080,500,13)
tx(d,2330,790,'y = x³ − 3x',46,235)
save('algebra',l)

# geometry: compass-and-straightedge lattice
l,d=new(); R=150
def C(i,j): return (W/2+i*R+(j%2)*R/2, H/2+j*R*math.sqrt(3)/2)
for i in range(-10,11):
    for j in range(-5,6):
        x,y=C(i,j); d.ellipse(((x-R)*S,(y-R)*S,(x+R)*S,(y+R)*S),outline=PALE+(80,),width=2*S)
def poly(cx,cy,r,n,a0,fill,line=5):
    p=[((cx+r*math.cos(a0+2*math.pi*k/n))*S,(cy+r*math.sin(a0+2*math.pi*k/n))*S) for k in range(n)]
    m,md=new(); md.polygon(p,fill=(255,255,255,fill)); md.line(p+[p[0],p[1]],fill=(255,255,255,245),width=line*S,joint='curve'); return m,p
ls=[l]
for i,j,n,a0 in[(-5,-1,6,0),(-7,2,3,-math.pi/2),(-4,3,3,math.pi/2),(5,-1,6,0),(6,2,3,-math.pi/2),(4,-4,3,math.pi/2),(-7,-3,3,math.pi/2),(7,-3,6,0)]:
    m,p=poly(*C(i,j),R,n,a0,40); md=ImageDraw.Draw(m)
    for q in p: dot(md,q[0]/S,q[1]/S,9)
    ls.append(m)
save('geometry',*ls)

# statistics: histogram, normal curve, scatter
l,d=new(); bw=64
g=lambda x:760-520*math.exp(-((x-W/2)/560)**2/2)
random.seed(4)
for i in range(W//bw+1):
    x=i*bw; t=g(x+bw/2)+random.uniform(-34,34)*(1-math.exp(-((x-W/2)/700)**2)*.4); t=min(t,750)
    d.rectangle(((x+5)*S,t*S,(x+bw-5)*S,760*S),fill=(255,255,255,70))
d.line((0,760*S,w,760*S),fill=(255,255,255,200),width=3*S)
curve(d,g,245,6)
for i in range(46):
    x=random.uniform(60,760); y=520-.4*x+random.gauss(0,48); 
    if 20<y<620: dot(d,x,y,9,225)
    x=random.uniform(1820,2520); y=210+.4*(x-1820)+random.gauss(0,48)
    if 20<y<640: dot(d,x,y,9,225)
d.line((60*S,496*S,760*S,216*S),fill=(255,255,255,130),width=3*S); d.line((1820*S,210*S,2520*S,490*S),fill=(255,255,255,130),width=3*S)
save('statistics',l)

# probability: tumbling dice
random.seed(11); ls=[]; placed=[]
pip={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,1),(-1,1),(1,-1)],5:[(-1,-1),(1,1),(-1,1),(1,-1),(0,0)],6:[(-1,-1),(-1,0),(-1,1),(1,-1),(1,0),(1,1)]}
t=0
while len(placed)<44 and t<20000:
    t+=1; x,y=random.uniform(0,W),random.uniform(0,H); s=random.choice([54,66,80,96])
    if any(math.hypot(x-a,y-b)<(s+c)*1.45 for a,b,c in placed): continue
    placed.append((x,y,s)); n=len(placed)%6+1; solid=random.random()<.5; a=random.uniform(0,math.pi)
    k=int(s*2.9*S); m=Image.new('RGBA',(k,k),(255,255,255,0)); q=ImageDraw.Draw(m); c=k/2; e=s*S
    if solid: q.rounded_rectangle((c-e,c-e,c+e,c+e),radius=e*.3,fill=(255,255,255,240)); pc=(0,84,138,255)
    else: q.rounded_rectangle((c-e,c-e,c+e,c+e),radius=e*.3,outline=PALE+(150,),width=3*S); pc=PALE+(170,)
    for u,v in pip[n]: r=e*.17; X,Y=c+u*e*.52,c+v*e*.52; q.ellipse((X-r,Y-r,X+r,Y+r),fill=pc)
    m=m.rotate(math.degrees(a),Image.BICUBIC); L=Image.new('RGBA',(w,h),(255,255,255,0)); L.paste(m,(int(x*S-c),int(y*S-c))); ls.append(L)
base=ls[0]
for L in ls[1:]: base=Image.alpha_composite(base,L)
save('probability',base)

# home: a wall of famous results
l,d=new()
F=[('a² + b² = c²',330,170,84),('e^iπ',0,0,0),('A = πr²',250,480,76),('V − E + F = 2',420,800,72),('sin²θ + cos²θ = 1',2140,160,72),('y = mx + c',2290,450,80),('1, 1, 2, 3, 5, 8, 13, …',2120,810,70),('π = 3.14159…',1000,110,60),('√2',1640,120,92),('Σ',820,860,130),('∞',1660,880,130),('φ',90,300,100),('∫',2480,640,140),('n!',700,330,64),('x²',1880,330,72),('θ',130,680,90),('½bh',1240,900,64),('≈',1980,620,90)]
for s,x,y,z in F:
    if z: tx(d,x,500+(y-500)*.66,s,z,240 if z in(84,76,72,80,70) else 120)
save('home',l)

# student resources: ruler, protractor, set square on squared paper
l,d=new(); grid(d,50,30)
cx,cy,r=2110,700,420
for rr,a in((r,245),(r*.72,120)): d.arc(((cx-rr)*S,(cy-rr)*S,(cx+rr)*S,(cy+rr)*S),180,360,fill=(255,255,255,a),width=5*S)
d.line(((cx-r)*S,cy*S,(cx+r)*S,cy*S),fill=(255,255,255,245),width=5*S)
for t in range(0,181,2):
    a=math.radians(t); L=58 if t%10==0 else 26; d.line(((cx-r*math.cos(a))*S,(cy-r*math.sin(a))*S,(cx-(r-L)*math.cos(a))*S,(cy-(r-L)*math.sin(a))*S),fill=(255,255,255,210),width=2*S)
    if t%30==0 and 0<t<180: tx(d,cx-(r-92)*math.cos(a),cy-(r-92)*math.sin(a),str(t),34,235,'georgia.ttf')
dot(d,cx,cy,10)
for o,wd in((0,5),(1,4)):
    k=1-o*.5; bx,by=130+o*65,650-o*65; d.line([(bx*S,by*S),((bx+440*k)*S,by*S),(bx*S,(by-440*k)*S),(bx*S,by*S),((bx+20)*S,by*S)],fill=(255,255,255,245 if not o else 150),width=wd*S,joint='curve')
d.rectangle((0,680*S,900*S,780*S),outline=(255,255,255,245),width=5*S)
for i in range(0,90): L=46 if i%10==0 else(32 if i%5==0 else 20); d.line((i*10*S,680*S,i*10*S,(680+L)*S),fill=(255,255,255,210),width=2*S)
for i in range(1,9): tx(d,i*100,748,str(i),32,235,'georgia.ttf')
save('students',l)

# teacher resources: lesson-board proof of Pythagoras and a unit circle
l,d=new()
a,b,ox,oy=138,184,330,520
P=[(ox,oy),(ox+b,oy),(ox,oy-a)]
def pg(p,al=245,f=40):
    d.polygon([(x*S,y*S) for x,y in p],fill=(255,255,255,f)); d.line([(x*S,y*S) for x,y in p+[p[0],p[1]]],fill=(255,255,255,al),width=5*S,joint='curve')
pg(P,245,110); pg([(ox,oy),(ox+b,oy),(ox+b,oy+b),(ox,oy+b)]); pg([(ox,oy),(ox,oy-a),(ox-a,oy-a),(ox-a,oy)]); pg([(ox+b,oy),(ox,oy-a),(ox+a,oy-a-b),(ox+b+a,oy-b)])
tx(d,ox+b/2,oy+b/2,'b²',64); tx(d,ox-a/2,oy-a/2,'a²',56); tx(d,ox+(b+a)/2,oy-(a+b)/2,'c²',72); tx(d,690,650,'a² + b² = c²',62)
cx,cy,r=2010,500,230
d.line(((cx-r-90)*S,cy*S,(cx+r+90)*S,cy*S),fill=PALE+(170,),width=3*S); d.line((cx*S,(cy-r-60)*S,cx*S,(cy+r+60)*S),fill=PALE+(170,),width=3*S)
d.ellipse(((cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S),outline=(255,255,255,245),width=5*S)
t=math.radians(50); X,Y=cx+r*math.cos(t),cy-r*math.sin(t); pg([(cx,cy),(X,cy),(X,Y)],245,60); dot(d,X,Y,14)
d.arc(((cx-70)*S,(cy-70)*S,(cx+70)*S,(cy+70)*S),310,360,fill=(255,255,255,245),width=4*S); tx(d,cx+100,cy-36,'θ',48); tx(d,X+20,Y-55,'(cos θ, sin θ)',50,anchor='lm'); 
save('teachers',l)

# tangram pieces (unit square side 4)
TG=[[(0,0),(4,0),(2,2)],[(0,0),(2,2),(0,4)],[(4,0),(4,2),(3,1)],[(2,2),(3,1),(4,2),(3,3)],[(2,2),(3,3),(1,3)] ,[(0,4),(1,3),(3,3),(2,4)] ,[(4,2),(4,4),(2,4)]]
# middle school: tangram, scattered
random.seed(5); ls=[]
def tri(cx,cy,k,a,f,line=True,p=None):
    m,md=new(); q=rot([(x-sum(u for u,_ in p)/len(p),y-sum(v for _,v in p)/len(p)) for x,y in p],a,cx,cy,k); md.polygon(q,fill=(255,255,255,f)); md.line(q+[q[0],q[1]],fill=(255,255,255,240),width=5*S,joint='curve'); ls.append(m)
def square(ox,oy,k,fs):
    for p,f in zip(TG,fs):
        m,md=new(); q=[((ox+x*k)*S,(oy+y*k)*S) for x,y in p]; md.polygon(q,fill=(255,255,255,f)); md.line(q+[q[0],q[1]],fill=(255,255,255,240),width=5*S,joint='curve'); ls.append(m)
square(190,280,110,[120,40,200,70,220,150,90])
for i,(x,y,a) in enumerate([(1900,250,.5),(2330,230,2.3),(2010,560,1.1),(2280,520,.2),(2440,760,2),(1880,840,.9),(2180,830,2.8)]): tri(x,y,115,a,[120,60,200,90,220,150,80][i],p=TG[i])
base=ls[0]
for L in ls[1:]: base=Image.alpha_composite(base,L)
save('middle',base)

# high school: unit circle unrolling into sine waves
l,d=new(); grid(d,64,18)
for k in range(7): curve(d,lambda x,k=k:500-(330-k*38)*math.sin((x-330)/150-k*.16),245 if k==0 else 150-k*18,6 if k==0 else 3)
d.line((0,500*S,w,500*S),fill=(255,255,255,150),width=3*S)
for i,s in((1,'π'),(2,'2π'),(3,'3π'),(4,'4π')): x=330+150*math.pi*i; dot(d,x,500,10); tx(d,x+34,548,s,48)
save('high',l)

# parents: tangram house and family of similar triangles growing
ls=[]
def P2(pts,f):
    m,md=new(); q=[(x*S,y*S) for x,y in pts]; md.polygon(q,fill=(255,255,255,f)); md.line(q+[q[0],q[1]],fill=(255,255,255,240),width=5*S,joint='curve'); ls.append(m)
for ox,oy,k in((200,730,.85),(1980,730,.7),(2330,730,.4)):
    q=lambda x,y:(ox+x*k,oy-y*k)
    P2([q(0,0),q(400,0),q(400,300),q(0,300)],50); P2([q(-60,300),q(460,300),q(200,560)],130); P2([q(150,0),q(250,0),q(250,170),q(150,170)],215); P2([q(40,190),q(110,190),q(110,260),q(40,260)],190); P2([q(290,190),q(360,190),q(360,260),q(290,260)],190); P2([q(320,440),q(320,560),q(370,560),q(370,390)],70)
m,md=new(); md.line((0,730*S,w,730*S),fill=(255,255,255,200),width=4*S)
random.seed(2)
for i in range(60): dot(md,random.uniform(0,W),random.uniform(20,330),random.choice([4,6,8]),random.choice([110,180,240]))
ls.append(m); base=ls[0]
for L in ls[1:]: base=Image.alpha_composite(base,L)
save('parents',base)

