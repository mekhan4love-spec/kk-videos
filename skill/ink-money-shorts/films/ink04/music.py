from musiclib import *
PROG.update(nylon=24,musicbox=10,accordion=21); LV.update(nylon=-24,musicbox=-24,accordion=-27)
# hook: cheeky plink of coins, then big "took out"
tick8('pizz',0,M['took'][0]-.1,'G3 . D4 . B3 . D4 .',.25,82); hold('low',0,3.2,'G1',60)
t=M['took'][0]-.12; hit(t,'G6',('brass','orch','tpt'),112,.5); run_('harp',t,'G4 B4 D5 G5 B5 D6',.05,1,96); groove(t+.4,C['vt']-.05,['G','E7','A7','D7'],80,tuba=True,chop=None)
# Vermont: folk waltz-ish with fiddle + music box (snow)
a=C['vt'];z=C['ida']; groove(a,z-.1,['G','C','D','G','Em','C','D7','G'],60,comp='accordion',chop=None,bass='bass'); tune('fiddle',a+.2,'D5:1 G5:1 B5:1 A5:.5 G5:.5 E5:1 D5:1 .:1 G5:.5 A5:.5 B5:1 D6:1 B5:1 A5:2 .:1 G5:.5 F#5:.5 E5:1 D5:1 E5:1 G5:2',70,z-.3,swing=False)
for i,k in enumerate('D6 B5 G5 D6 B5 G5'.split()): note('musicbox',F(a+.1)+i*6,10,n(k),74)
stab(F(C['sec']+.5),'G6',('brass',),70,6); run_('glock',C['cool']+1.6,'G5 B5 D6 G6',.06,.8,80)
# her own words: gentle
a=C['ida']; hold('strings',a,6.8,'G3 D4 B4',50); tune('musicbox',a+.4,'B5:1 A5:1 G5:1 D5:1 E5:1 G5:2',60,C['form'])
# form + mailbox + the check: rising anticipation
a=C['form']; tick8('pizz',a,C['check']+2.4,'G3 B3 D4 B3',.25,74); hold('strings',C['check'],2.4,'C4 E4 G4',54)
t=C['check']+2.5; hit(t,'C6',('brass','strings'),100,.5); run_('harp',t,'C5 E5 G5 C6 E6',.05,1,92)
a=C['almost']; groove(a,C['num']-.1,['C','A7','D7','G7'],70,comp='honky',chop=None); tune('clar',a+.1,'E5:.5 G5:.5 C6:1 B5:.5 A5:.5 G5:1 E5:.5 F5:.5 G5:2',80,C['num']-.2)
# check number: suspense zoom, then the #1 fanfare
a=C['num']; hold('trem',a,1.7,'G3 B3 D4',60); roll(43,a+.2,a+1.68,30,100); hit(a+1.72,'G6',('brass','orch'),104,.4)
a=C['first']; tune('tpt',a+.05,'G5:.5 G5:.5 D6:1 B5:.5 D6:.5 G6:2',96,a+3.2,dbl='picc'); hold('strings',a,3.3,'G3 D4 B4 G5',70); hit(a+.05,'G6',('brass','tpt'),110,.4)
# how long? clock ticks, then ages each a step up, then silence
a=C['how']; tick8('xylo',a,C['ages'],'G5 . D5 .',.5,66); hold('cello',a,2.5,'G2',64)
for i,o in enumerate((.6,1.44,2.07)): hit(C['ages']+o,['C6','D6','E6'][i],('brass',),88+i*6,.3,False); note('timp',F(C['ages']+o),12,43+i*2,100)
hold('low',C['ages']+2.1,1.9,'A1',72); roll(45,C['ages']+2.5,C['hund']+1.15,24,108)
# 100: party
t=C['hund']+1.2; hit(t,'G6',('brass','orch','tpt','strings'),122,.8); run_('harp',t,'G5 B5 D6 G6 B6 D7',.05,1,100); groove(t+.4,C['total']-.1,['G','C','D7','G'],84,tuba=True,chop='banjo'); tune('tpt',t+.5,'D5:.5 G5:.5 B5:.5 D6:.5 E6:1 D6:.5 B5:.5 G5:1 A5:.5 B5:.5 G5:2',92,C['total']-.2,dbl='picc')
# total + times: build to a cheeky end
a=C['total']; hold('strings',a,4.5,'C3 G3 E4',64); for_=0
for i in range(18): note('pizz',F(a+.4)+i*3.6,4,n('C4')+[0,4,7,12,16,19][i%6],84)
hit(a+2.6,'C6',('brass',),104,.5); a=C['times']; hold('low',a,1.0,'G1',80); hit(a+.9,'G6',('brass','orch'),110,.5); run_('harp',a+.9,'G5 B5 D6 G6',.06,1,90)
t=C['fin']; groove(t,M['end'],['G','D7','G'],70,comp='honky',chop=None); tune('clar',t+.15,'D5:.5 B4:.5 G4:.5 .:.5 A4:.5 B4:.5 G4:1',84,M['end']); hit(M['fin'][1]-.05,'G6',('brass',),92,.4,True)
save()
