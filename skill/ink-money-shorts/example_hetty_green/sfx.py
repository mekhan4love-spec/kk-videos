from sfxlib import *
T0=Tm
P=lambda x,t,db=-12,pan=0: put(x,t*30,db,pan)
R=rng.uniform
def scratch(d): t=T0(d); return hp(nz(d),2600)*(.25+.75*np.abs(np.sin(2*np.pi*(5.5*t+.6*np.sin(9*t)))))**1.5
def horn(): t=T0(.55); e=np.minimum(1,t*40)*np.exp(-np.maximum(0,t-.36)*22); return bp(sum(np.sign(np.sin(2*np.pi*f*t)) for f in(233,294)),200,2600)*e*(1+.4*np.sin(2*np.pi*24*t))
def slam(): t=T0(1.3); return thud(46,1.3)*1.3+lp(nz(1.3),420)*np.exp(-t*4.2)*.9+bp(nz(1.3),700,4000)*np.exp(-t*34)
def heart(): x=np.zeros(int(.5*SR)); a=thud(52,.24); x[:len(a)]+=a; k=int(.17*SR); b=thud(46,.22)*.7; x[k:k+len(b)]+=b; return x
def powerdown(d=1.3): t=T0(d); return np.sin(2*np.pi*(190*t-62*t*t))*np.exp(-t*1.2)*np.minimum(1,t*30)
# hook
P(thud(58,.6),.02,-9); P(powerdown(),.12,-17)
for i in range(30): P(tick(.45+(i%5)*.05),.35+i*.047+R(0,.03),-16-R(0,6),R(-.8,.8))
P(whoosh(.6,200,6000),1.75,-9); P(thud(70,.4),2.36,-12)
for i in range(8): P(thud(92,.16),2.75+i*.436,-15+min(5,i*.7))
P(thud(46,1.0),5.41,-5); P(whoosh(.5,300,7000),5.72,-8); P(whoosh(.25,500,6000),6.2,-14)
bed(192,288,bp(nz(4),250,900)*(1+.5*np.sin(2*np.pi*4*np.arange(4*SR)/SR)),-31)
P(whoosh(.25),8.22,-15); P(coin(1.0),9.10,-7); P(whoosh(.55,300,8000),9.15,-8); P(bell(),9.7,-18); P(paper(.25),10.4,-22); P(whoosh(.45,150,2600),11.35,-11); P(thud(66,.5),11.98,-9); P(coin(.8),11.98,-13)
# dress: seasons
d=C['dress']
for i,o in enumerate((.62,1.05,1.42,1.82,2.18)): P(whoosh(.2,500,6000),d+o-.07,-13,(-1)**i*.4); P(tick(.7),d+o,-15)
P(bell(),d+1.05,-22); bed((d+1.42)*30,(d+1.82)*30,rain(1),-22)
for i in range(6): P(thud(100,.13),d+.1+i*.42,-19)
# stamp
s=C['stamp']
for i in range(17): P(tick(.55 if i%2 else .75),s+.02+i*.125,-20)
P(whoosh(.3,300,5000),s+2.08,-11); P(ding(93),s+2.5,-11); P(ding(100),s+2.58,-13); P(whoosh(.6,200,6500),s+2.72,-10)
# office
o=C['office']; P(thud(110,.2),o+.05,-12); P(rip(),M['office'][0]+1.05,-10); P(stamp(),M['office'][0]+1.12,-9); P(whoosh(.5,200,4000),M['office'][0]+1.4,-11); t=T0(.5); P(np.sin(2*np.pi*(240*t+70*np.sin(17*t)))*np.exp(-t*4)*bp(nz(.5),200,900),M['office'][0]+1.45,-22)
bed((M['office'][0]+1.6)*30,C['notice']*30,murmur(3),-29)
for i in range(4): P(paper(.2),M['office'][0]+1.8+i*.35,-19,R(-.6,.6))
P(scratch(.7),M['office'][0]+2.2,-24)
# noticed
P(whoosh(1.4,90,1400),C['notice'],-15); P(heart(),C['notice']+.55,-9); P(heart(),C['notice']+1.15,-7)
# sellers
r=C['rich']; P(whoosh(.4,250,5000),r-.22,-9); P(coin(),r-.1,-13)
for a in(.05,.95,1.55): P(bloop(300+a*120),r+a+.05,-12); P(whoosh(.2,400,3000),r+a,-17)
m=M['rich'][0]+2.42; P(whoosh(.35,200,4500),m,-11); P(stamp(),m+.32,-13); P(bell(),m+.34,-14)
k=M['cars'][0]; P(whoosh(.35,300,6000),k-.16,-10); P(horn(),k+.10,-11); P(horn(),k+.72,-15); t=T0(1.1); bed(k*30,(k+1.1)*30,lp(np.sign(np.sin(2*np.pi*27*t))*(nz(1.1)*.3+1),500),-24)
# why
w=C['why']; P(whoosh(.25),w-.05,-15)
for i in range(5): P(coin(1.5),w+.35+i*.42,-25,.3)
# piling
p=C['pile']; P(whoosh(.4),p-.12,-13)
q=0
while q<2.35: P(coin(R(.8,1.5)),p+.1+q,-15-R(0,6)-(0 if q<1.6 else 3),R(-.7,.7)); q+=.13-.035*q
P(chaching(),p+1.9,-9)
# october
c=C['oct']; 
for i in range(3): P(paper(.22),c+.05+i*.16,-10,R(-.5,.5)); P(whoosh(.18,600,6000),c+.08+i*.16,-14)
P(stamp(),c+.82,-4); 
for i in range(4): P(tick(.6),c+.95+i*.24,-13)
P(whoosh(.45,150,8000),C['panic']-.36,-9)
# panic
a=C['panic']; P(slam(),a+.02,-6); t=T0(.9); 
for f0,pn in((620,-.3),(760,.3),(540,0)): P(bp(sum(np.sin(2*np.pi*h*(f0*t+30*np.sin(2*np.pi*6*t)/6))/h for h in(1,2,3,4)),500,3200)*np.minimum(1,t*25)*np.exp(-np.maximum(0,t-.5)*7),a+.03,-21,pn)
bed(a*30,(M['banks'][0]+.5)*30,murmur(5),-22)
st=M['stocks'][0]; t=T0(1.6); P(np.sin(2*np.pi*(980*t-270*t*t))*np.exp(-t*.7)*np.minimum(1,t*25),st+.35,-19); P(thud(60,.6),st+.92,-9)
for i in range(6): P(boing(200-i*18),st+.5+i*.24,-24,R(-.5,.5))
b=M['banks'][0]; P(whoosh(.5,120,2400),b+.02,-9); P(slam(),b+.52,-1); P(stamp(),b+.62,-12); 
# city
y=C['city']; bed(y*30,(y+2.4)*30,lp(nz(3),500)*(1+.5*np.sin(2*np.pi*.7*T0(3))),-28)
for i in range(16): P(tick(.4),y+.05+i*.06,-20-R(0,4),R(-.8,.8))
for i in range(4): P(heart(),y+.2+i*.56,-10+i)
for i in range(14): P(thud(130,.09),y+.1+i*.16,-24,R(-.6,.6))
h=C['had']; P(whoosh(.8,150,5000),h+.02,-10); P(ding(86),h+.6,-14); P(ding(93),h+.68,-15)
# pen, alone
e=C['pen']; 
for a0,dd in((.12,.30),(.45,.26),(.74,.34),(1.12,.34)): P(scratch(dd),e+a0,-9,.15)
P(whoosh(.6,150,3500),M['one'][0]-.05,-15); g=M['one'][0]+1.38; P(slam(),g,-4); P(chaching(),g+.02,-3); P(bell(),g+.05,-10)
for i in range(18): P(coin(R(.8,1.5)),g+.1+i*.055,-15-R(0,6),R(-.8,.8))
u=C['today']; P(whoosh(.35),u-.1,-13)
for i in range(26): P(tick(1+i*.05),u+.2+i*.05,-19)
for i in range(16): P(tick(.5),u+.2+i*.09,-20,R(-.8,.8))
P(chaching(),u+1.6,-9)
l=C['loan']; P(whoosh(.4,250,5000),l-.22,-9); P(coin(.8),l-.1,-13); P(bloop(180,.5),l+.55,-13)
for i in range(3): P(bloop(900,1.4),l+1.2+i*1.3,-24,.4)
n_=M['back'][0]; t=T0(.6); P(bp(nz(.6),900,3800)*np.sin(np.pi*t/.6)**.7,n_-.12,-15); P(coin(.9),n_+.46,-8); P(coin(.9),n_+.6,-14); P(stamp(),M['back'][1]+.02,-12)
v=C['died']; P(whoosh(.5,120,2000),v-.1,-15)
for i in range(6): P(thud(88,.18),v+.1+i*.5,-18)
P(bell(),M['died'][0]+1.12,-13); P(whoosh(.7,100,1800),C['end']-.15,-13); t=T0(2.2); P(sum(np.sin(2*np.pi*f*t*(1+.004*np.sin(5*t))) for f in(311,466,622))*np.sin(np.pi*t/2.2)**2,C['end']+.1,-27)
j=M['name'][0]+1.14; P(whoosh(.7,150,7000),j-.6,-11); P(slam(),j,-5); P(bell(),j+.02,-9)
for i in range(24): P(tick(.6+(i%5)*.06),M['name'][0]+.2+i*.07,-19-R(0,4),R(-.8,.8))
P(whoosh(.5,150,3000),END-.55,-17)
save()
