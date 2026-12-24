from musiclib import *
PROG.update(nylon=24); LV.update(nylon=-24)
# 1 hook: sitcom bounce under the laugh track
groove(0,3.62,['C','A7','Dm','G7'],78,comp='honky',chop=None); tune('clar',.1,'E5:.5 G5:.5 C6:.5 A5:.5 F5:.5 D5:.5 G5:.5 B4:.5 C5:1',84,3.6)
# record stop -> wrong
hit(3.68,'Bbdim',('brass','orch'),104,.4); hold('low',3.7,2.1,'A1 E2',88); hold('trem',3.9,1.9,'A3 C4 D#4',66); note('timp',F(4.15),20,33,118)
# 2 Albuquerque: warm desert guitar walk
a=C['city'];z=C['spill']
tick8('nylon',a,z-.05,'A3 E4 A4 C5 E4 A4 B4 E4 G3 D4 G4 B4 D4 G4 A4 D4',.25,78); hold('strings',a,5.5,'A3 E4',50); hold('strings',a+5.5,5.6,'F3 C4 A4',52)
tune('fiddle',a+.4,'E5:1 A5:1 G5:.5 E5:.5 D5:1 .:1 C5:.5 D5:.5 E5:1 G5:1 A5:2 .:1 E5:.5 F5:.5 G5:1 F5:1 E5:1 D5:1 E5:2',70,z-1.2,swing=False)
for i,k in enumerate('A5 C6 E6'.split()): note('glock',F(C['stella']+.05)+i*2,18,n(k),70)
hold('vibes',C['parked']+1.3,.6,'E5 B5',70); run_('harp',C['packets']+.05,'A4 C5 E5 A5',.06,.8,74)
tick8('pizz',C['knees'],z-.05,'A2 . A2 . A2 A2 . .',.125,70); hold('trem',C['knees'],3.2,'E4 A4 C5',54)
# 3 the spill: hit, then dread (temp, skin, hospital)
hit(M['spill'][0]+.05,'Dm',('brass','orch','strings'),118,.5); note('timp',F(M['spill'][0]+.05),30,38,124)
a=C['temp']; hold('low',a,9.2,'D2 A1',90); hold('trem',a,3.6,'D4 F4 A4',62); hold('trem',a+3.6,2.9,'D4 F4 G#4 B4',70)
for i in range(14): note('pizz',F(a+.1)+i*7.5,5,n('D3')+[0,1,0,1,3,1,0,6][i%8],88)
tick8('xylo',C['skin'],C['hosp']-.05,'A5 .',.375,64)
a=C['hosp']; hold('cello',a,2.8,'D3 A3',70); hold('strings',a,2.8,'F3 A3 D4',54); hold('piano',a+.2,.8,'A5'); hold('piano',a+1.0,.8,'F5'); hold('piano',a+1.8,1.0,'D5')
# 4 letter: hopeful little piano, then the $800 -> sad trombone
a=C['letter']; tune('piano',a,'C5:.5 E5:.5 G5:1 F5:.5 E5:.5 D5:1 C5:.5 D5:.5 E5:1.5',62,C['offer']); hold('strings',a,3.1,'C3 G3 E4',48)
a=C['offer']; hold('low',a,2.9,'C2',70)
for i,k in enumerate('A3 G#3 G3 F#3'.split()): note('tbn',F(M['offer'][0]+.95)+i*11,10 if i<3 else 28,n(k),96)
# 5 court: pulse builds
a=C['court'];z=C['exec']
for i in range(int((z-a)/.5)): note('timp',F(a+i*.5),8,33+(5 if i%4==3 else 0),70+i*2); note('low',F(a+i*.5),10,n('A1'),78)
tick8('strings',C['seven'],z-.05,'A3 C4 E4 A4 E4 C4',.125,58+0); hold('horn',C['seven']+1,3,'A3 E4',66); hold('trem',C['court']+1.45,2.4,'A3 C4 E4',58)
# 6 the executive: pompous oom-pah
oompah(C['exec']+.05,M['exec'][1]+.1,'F2 C2','A3 C4',.37,92); tune('mute',C['exec']+.2,'C5:.5 F5:.5 A5:.5 G5:.5 F5:.5 D5:.5 C5:1',70,M['exec'][1])
# 7 jury: stop. silence with a low drone, then the verdict
a=C['jury']; hold('low',a,2.8,'A1',76); hold('trem',a+.2,1.5,'E4 A4',50); roll(45,M['jury'][1]+.2,M['verdict'][0]-.02,26,110)
t=M['verdict'][0]; hit(t,'D6',('brass','orch','tpt','strings'),124,.9); note('timp',F(t),40,38,126); run_('harp',t+.03,'D5 F#5 A5 D6 F#6 A6',.05,1,100)
a=C['days']; groove(M['verdict'][1]+.12,C['cut']-.1,['D','B7','E7','A7'],84,tuba=True); tune('tpt',M['verdict'][1]+.2,'F#5:.5 A5:.5 D6:1 .:.5 D#6:.5 B5:1 E5:.5 G#5:.5 B5:.5 A5:.5 C#6:1',92,C['cut']-.15,dbl='picc'); hit(a+2.3,'A6',('brass',),96,.3)
# 8 the cut: deflate, then secret
a=C['cut']
for i in range(8): note('tuba',F(a+1.1)+i*4,4,n('D3')-i,92); note('bassoon',F(a+1.1)+i*4,4,n('D4')-i,74)
hold('low',a,2.6,'D2',70); hold('trem',a+1.5,1.3,'D4 F4',50)
a=C['secret']; hold('low',a,2.7,'B1',86); hold('trem',a,2.7,'B3 D4 F4',60); hit(a+1.15,'Bdim',('orch',),100,.3,True)
# 9 the plant returns, the meaning flips: warm swell to the name
a=C['remember']; for_k=None
for i,k in enumerate('A5 E5 C5 A4'.split()): note('cel',F(a+.1)+i*5,16,n(k),82)
hold('strings',a,1.9,'A2 E3 C4',60)
a=C['never']; hold('strings',a,4.0,'F2 C3 A3 C4',72); hold('choir',a+.6,3.4,'A3 C4 F4',58); tune('horn',a+.3,'C5:1 F5:1 A5:1.5 G5:.5 F5:1 E5:1 C5:2',80,C['name']-.1,swing=False); hold('low',a,4.0,'F1',74)
t=C['name']+.2; hit(t,'C6',('brass','strings'),104,1.2,True); hold('choir',t,1.7,'E4 G4 C5',76); hold('strings',t,1.7,'C3 G3 E4 C5',76); run_('harp',t,'C5 E5 G5 C6 E6 G6',.06,1.2,96)
save()
