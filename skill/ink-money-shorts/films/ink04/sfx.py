from sfxlib import *
for i in range(6): P(coin(U(.9,1.3)),.1+i*.3+.35,-12,U(-.4,.4))
t=M['took'][0]-.12; P(slam(),t,-8); P(chaching(),t+.05,-9)
for i in range(16): P(paper(.2),t+.2+i*.1,-19,U(-.7,.7))
bed(C['vt']*30,C['sec']*30,wind(2.6),-24); P(whoosh(.4,200,5000),C['vt'],-15)
for i in range(14): P(typewriter(),C['sec']+.1+i*.1,-17)
P(bell(),C['sec']+1.45,-16); P(stamp(),C['sec']+1.6,-11)
P(bell(),C['cool']+.1,-19); P(ding(96),C['cool']+1.6,-12)
e=C['errand']; bed(e*30,(e+5)*30,wind(5.2),-26)
for i in range(7): P(thud(150,.12),e+.1+i*.36,-21)
P(bell(),e+2.5,-20)
P(thud(110,.2),C['ida']+.05,-20)
f=C['form']
for i in range(5): P(scratch(.25),f+.3+i*.26,-13,.15)
P(stamp(),f+1.8,-9)
c=C['check']; bed(c*30,(c+2.5)*30,wind(2.6),-25); P(tick(.6),c+.4,-13); P(slide(.4),c+1.25,-15); P(paper(.4),c+1.8,-14); P(whoosh(.5,200,6000),c+2.45,-11); P(chaching(),c+4.5,-9)
a=C['almost']
for i in range(8): P(coin(1.2),a+.1+i*.08,-17)
P(thud(90,.3),a+.5,-14); P(bell(),a+1.05,-15)
n_=C['num']; P(whoosh(1.4,100,2500),n_,-16); P(stamp(),n_+1.72,-8)
P(chaching(),C['first']+.05,-10); P(bell(),C['first']+.1,-12)
h=C['how']
for i in range(5): P(tick(.5),h+i*.5,-14)
for i,o in enumerate((.6,1.44,2.07)): P(whoosh(.25,400,6000),C['ages']+o-.1,-14); P(thud(80,.3),C['ages']+o,-12)
P(heart(),C['ages']+2.3,-10); P(heart(),C['ages']+2.85,-9)
u=C['hund']
for i in range(24): P(bloop(700+i*20,1.3),u+.05+i*.04,-25)
P(slam(),u+1.2,-6); P(bell(),u+1.22,-10)
for i in range(30): P(popc(1.2) if False else tick(1.4),u+1.3+i*.04,-22,U(-.8,.8))
y=C['years']
for i in range(35): P(paper(.08),y+i*.05,-20,U(-.5,.5))
P(chaching(),y+1.85,-12)
tt=C['total']
for i in range(40): P(paper(.07),tt+.35+i*.055,-21,U(-.6,.6))
P(chaching(),tt+2.6,-9)
x=C['times']; P(slide(.6),x+.2,-14); P(thud(60,.5),x+.95,-7); P(coin(1.0),x+.95,-14)
P(whoosh(.5,150,5000),C['fin']-.1,-14); P(bell(),M['fin'][1]-.05,-12)
bed(C['fin']*30,M['end']*30,wind(2.2),-28)
save()
