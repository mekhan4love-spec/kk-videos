from musiclib import *
# hook: cheeky pizz in D minor, hit on the NO stamp, build for the mall
tick8('pizz',0,C['mall'],'D3 . A3 . F3 . A3 .',.25,84); hold('low',0,5.4,'D1',62)
hit(1.27,'D6',('brass','orch'),110,.4); t=C['mall']; hit(t+.95,'F6',('brass','orch','tpt'),112,.5); roll(38,t+.1,t+.9,40,100); hold('strings',t,2.6,'D3 A3 F4',66)
# Seattle in the rain: music box + soft strings
a=C['sea']; hold('strings',a,7.3,'F3 C4 A4',50); tune('glock',a+.2,'A5:1 C6:1 F6:2 E6:1 C6:1 D6:2 A5:2 .:1 C6:1 F6:1 G6:2 E6:2',62,C['o750'],swing=False); hold('cello',C['dev'],3,'F2',56)
# the offers: comic tension, stings on each no / offer
a=C['o750']; tick8('pizz',a,C['no'],'F3 A3 C4 A3',.25,76); hit(a+1.0,'C6',('brass',),96,.35,False); hit(a+2.72,'D6',('brass','orch'),108,.4)
a=C['o1m']; hit(a+.55,'F6',('brass','tpt'),106,.4); run_('harp',a+1.5,'C5 F5 A5 C6',.05,.8,86); run_('glock',a+2.7,'F5 A5 C6 F6',.05,.8,86); hold('strings',a,4.6,'F3 C4 A4',60)
a=C['no']; hit(a+.05,'D6',('brass','orch'),112,.4); hold('strings',a+.95,1.5,'D4 F4 A4',54); tune('clar',a+1.0,'A5:1 G5:.5 F5:.5 E5:1',62,a+2.4,swing=False); tick8('bassoon',a+2.45,C['walls'],'D3 . D3 A2',.25,80)
# walls go up: heavy build
a=C['walls']; hold('low',a,4.4,'D1 A1',76); tick8('timp',a,C['knock']-.2,'D2 . . . A1 . . .',.25,92); hold('trem',a,4.3,'D3 A3 F4',66); for_=0
for i in range(5): stab(F(a+.4+i*.8),'Dm',('brass',),78+i*6,6)
# knock + Barry: curious, light
a=C['knock']; hold('cello',a,2.6,'A2',50); a=C['barry']; tune('clar',a+.2,'C5:.5 F5:.5 A5:1 G5:.5 F5:.5 G5:2 .:1 A5:.5 C6:.5 Bb5:1 A5:1 G5:2',70,C['card'],swing=False); hold('strings',a,5.2,'F3 C4 A4',48)
# friendship: warm groove
a=C['card']; groove(a,C['edith']-.05,['F','Dm','Bb','C7','F','Dm','Gm','C7'],64,comp='piano',chop=None,bass='bass'); tune('vibes',a+.3,'A5:.5 C6:.5 F6:1 E6:.5 D6:.5 C6:1 A5:.5 Bb5:.5 C6:2 .:1 D6:.5 E6:.5 F6:1 G6:1 A6:2',66,C['edith']-.2)
P_=C['card']+1.65; run_('glock',P_,'C6 F6 A6',.05,.6,80)
# her own words: just piano
a=C['edith']; tune('piano',a,'F4:1 A4:1 C5:1 A4:1 G4:1 Bb4:1 D5:2 C5:2',58,C['die'],swing=False); hold('strings',a,4.8,'F3 C4',42)
# her death: tender minor
a=C['die']; hold('strings',a,6.3,'D3 A3 F4',58); tune('cello',a+.3,'A3:2 F3:1 G3:1 A3:2 D3:2 E3:2 F3:3',60,C['will'],swing=False); tune('glock',a+2.5,'A5:2 F5:2 D5:4',46,C['will'],swing=False)
# will: near silence, then the reveal
a=C['will']; hold('low',a,2.6,'D1',46); hold('trem',a+.4,2.0,'A3',40)
t=C['left']+.12; hit(t,'F6',('strings','brass'),92,.6,False); run_('harp',t,'F4 A4 C5 F5 A5 C6',.06,1,92); hold('strings',t,4.4,'F3 C4 A4 F5',66); hold('choir',C['man'],2.7,'F4 A4 C5',58)
# ending: warm swell
a=C['fin']; hold('strings',a,END-a,'F3 C4 A4 F5',72); tune('tpt',a+.3,'C5:1 F5:1 A5:2 G5:1 F5:1 G5:2 F5:2',72,END,swing=False); hold('choir',a,END-a,'F4 A4 C5',60); hit(a+2.2,'F6',('brass','orch'),100,.6); run_('harp',a+2.2,'F5 A5 C6 F6',.06,1,90)
save()
