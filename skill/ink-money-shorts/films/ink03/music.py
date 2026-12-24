from musiclib import *
PROG.update(organ=19,nylon=24); LV.update(organ=-27,nylon=-24)
# hook: soft gospel piano, then a shimmer on the billion
hold('organ',0,2.4,'F3 A3 C4',58); tick8('piano',0,2.35,'F3 C4 A4 C4',.32,64); hold('low',0,2.4,'F2',70)
run_('harp',2.38,'F4 A4 C5 F5 A5 C6',.05,1,90); hold('strings',2.4,2.9,'F3 C4 A4 F5',66); hit(M['hook'][0]+3.4,'F6',('brass',),82,.6,False)
# Hattiesburg + the girl: warm, a little sad
a=C['town']; groove(a,C['girl']-.1,['Bb','F','Gm','F'],62,comp='piano',chop=None,bass='bass'); tune('clar',a+.2,'D5:1 F5:1 G5:1 F5:1 D5:2',72,C['girl'])
a=C['girl']; hold('strings',a,2.7,'D3 F3 A3',58); hold('cello',a,2.7,'D2',70); tune('piano',a+.2,'A4:1 G4:.5 F4:.5 D4:2',60,C['work'])
# work: steady washing rhythm
a=C['work']; tick8('nylon',a,C['hands']-.05,'F3 C4 F4 A4 C4 F4 G4 C4',.25,72); hold('strings',a,3.6,'F3 A3 C4',50)
# boil scrub hang iron: four hits, then 75 years swell
for i,o in enumerate((0,.9,1.6,2.32)): hit(C['hands']+o+.02,['F6','Bb6','C6','D6'][i],('orch',),86,.25,False); note('timp',F(C['hands']+o),10,41,100)
a=C['hands']+3.0; hold('strings',a,2.6,'F3 C4 A4 F5',72); hold('choir',a+.2,2.4,'A4 C5 F5',64); run_('harp',a,'F4 A4 C5 F5 A5',.07,1,84)
# paid, saved, walking: light ragtime-ish walk
a=C['paid']; groove(a,C['arth']-.1,['F','D7','G7','C7'],66,comp='honky',chop=None); tune('clar',a+.1,'A4:.5 C5:.5 F5:.5 A5:.5 G5:1 F5:.5 D5:.5 C5:1 .:1 A4:.5 Bb4:.5 C5:.5 D5:.5 F5:1 E5:1',74,C['arth']-.2)
for t in (C['save']+.9,): stab(F(t),'F6',('brass',),70,6)
hold('organ',C['cheap']+2.1,2.2,'F3 A3 C4 F4',60)
# arthritis: slow, quiet
a=C['arth']; hold('strings',a,3.8,'D3 F3 A3',60); hold('cello',a,3.8,'D2',66); tune('piano',a+.3,'A4:1 F4:1 E4:1 D4:2',58,C['bank'])
# banker + silence
a=C['bank']; hold('trem',a,3.2,'A3 C4 E4',54); hold('low',a,4.4,'A1',70); roll(45,C['hush']+.3,C['amount']-.02,24,104)
# the number: big warm hit
t=C['amount']+.03; hit(t,'F6',('brass','orch','strings'),118,.8); run_('harp',t,'F5 A5 C6 F6 A6 C7',.05,1,100); hold('choir',t,2.4,'A4 C5 F5',74)
# dimes: music-box counting, split, six
a=C['dimes']; 
for i in range(10): note('cel',F(a+i*.16),8,n(['F5','G5','A5','C6','D6','F6','A5','C6','D6','F6'][i]),82)
hold('strings',a,2.2,'F3 C4',50)
a=C['split']; hold('organ',a+.3,1.0,'F3 A3 C4',62); hold('piano',a+1.0,1.0,'C5 E5 G5',56); hold('strings',a,2.6,'C3 G3',48)
a=C['six']; groove(a,C['gift']-.05,['Bb','F','C','F'],70,comp='piano',chop=None); tune('horn',a+.2,'F4:1 A4:1 C5:1 F5:2 E5:1 F5:2',84,C['gift'])
t=C['gift']+.02; hit(t,'F6',('brass','strings'),108,.6); run_('harp',t,'F5 A5 C6 F6',.06,1,90)
# Turner: news fanfare
a=C['turner']; hold('strings',a,6.0,'Bb2 F3 D4',62); tune('tpt',a+.3,'F5:.5 F5:.5 Bb5:1 .:.5 C6:.5 D6:1 C6:1 Bb5:2',80,a+4); hold('horn',a+4.2,1.8,'D4 F4 Bb4',74); hit(a+4.25,'Bb6',('brass',),94,.5)
# still working: gospel swell to the end
a=C['still']; groove(a,C['name']-.1,['F','Bb','F','C7'],74,comp='piano',chop=None); hold('organ',a,5.8,'F3 A3 C4',58); hold('choir',a+1.5,4.2,'A4 C5 F5',70); tune('fiddle',a+.4,'C5:1 F5:1 A5:1.5 G5:.5 F5:1 D5:1 F5:2',74,C['name'])
t=C['name']+.2; hit(t,'F6',('brass','strings'),100,1.2,True); hold('choir',t,2.4,'A4 C5 F5',78); hold('organ',t,2.4,'F3 C4 F4',66); run_('harp',t,'F5 A5 C6 F6 A6',.07,1.2,96)
save()
