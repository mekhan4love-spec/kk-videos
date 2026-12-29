from musiclib import *
# hook: elegant waltz-ish glow on the gown, question sting at the back door
hold('strings',0,3.3,'F3 C4 A4',58); tune('harp',.1,'F5:.5 A5:.5 C6:.5 F6:1 E6:.5 C6:.5 A5:2',72,C['door'],swing=False); hit(1.3,'F6',('glock',),70,.4,False)
a=C['door']; hold('low',a,2.4,'D1',60); hold('trem',a,2.4,'D3 A3 F4',58); hit(a+1.5,'D6',('brass','orch'),104,.4)
# New York 1953: jazzy walking stride, then the studio
a=C['nyc']; stride(F(a),F(C['secret']),['F6','D7','Gm7','C7'],66,comp='piano',chop=None); tune('clar',a+.2,'C5:.5 D5:.5 F5:1 A5:.5 G5:.5 F5:1 D5:.5 F5:.5 C5:2',70,C['secret'])
# best-kept secret: cheeky pizz, bargain sting
a=C['secret']; tick8('pizz',a,C['order'],'F3 . A3 . C4 . A3 .',.25,78); hit(a+2.0,'C6',('brass',),92,.35,False); run_('xylo',a+2.1,'C6 A5 F5',.07,.4,80)
# the order: rising harp, joy, the gowns pop
a=C['order']; run_('harp',a+.9,'F4 A4 C5 F5 A5 C6',.06,1,90); hold('strings',a,6.4,'F3 C4 A4 F5',66); tune('vibes',a+2.6,'A5:.5 C6:.5 F6:1 E6:.5 D6:.5 C6:1',70,a+4.4,swing=False)
run_('glock',a+4.45,'F5 A5 C6 F6 A6',.12,.4,78)
# silk & weeks: busy sewing ostinato
a=C['silk']; tick8('pizz',a,C['pipe'],'F3 C4 A3 C4',.25,74); run_('harp',a+.1,'C5 D5 F5 A5 C6',.08,.8,80); hold('strings',a,4,'F3 A3 D4',54)
# ticking clock, then the burst: dread
a=C['pipe']; tick8('timp',a,a+2.35,'D2 . A1 .',.25,70); hold('trem',a,2.4,'D3 F3 A3',56); b=a+2.38; hit(b,'D6',('brass','orch'),118,.6); hold('low',b,4.4,'D1 A1',76); hold('trem',b,4.4,'D3 Ab3 D4',70)
a=C['ruin']; hold('strings',a+1.7,1.5,'D4 F4 Bb4',58); tune('cello',a+.2,'A3:1 G3:.5 F3:.5 E3:2',64,C['tell'],swing=False)
# she tells no one: near quiet, single piano
a=C['tell']; tune('piano',a+.1,'D5:1 C5:.5 A4:1.5',56,C['sew'],swing=False); hold('low',a,1.6,'D1',44)
# rebuild montage: driving build, accelerating
a=C['sew']; tick8('timp',a,C['mansion']-.1,'D2 . D2 A1',.25,84); hold('strings',a,6.3,'D3 A3 F4',62); hold('trem',a+3.0,3.3,'A3 D4 F4',64)
for i in range(8): stab(F(a+.2+i*.75),'Dm' if i<6 else 'A7',('brass',),74+i*4,5)
# Newport: open, bright
a=C['mansion']; hold('strings',a,2.4,'F3 C4 A4 F5',66); tune('tpt',a+.15,'C5:.5 F5:.5 A5:1 G5:.5 A5:.5 C6:2',72,C['butler'],swing=False); run_('harp',a,'F5 A5 C6 F6',.06,.8,84)
# the butler: cold low chord; Ann: firm, rising
a=C['butler']; hold('low',a,3,'Bb0',62); hold('bassoon',a+.1,2.7,'Bb2',60); hold('trem',a,3,'Db4 F4',46); hold('mute',a+1.3,.5,'E4 Bb4',70)
a=C['ann']; hold('strings',a,4,'F3 C4 A4',60); hold('horn',a+1.6,2.4,'F3 C4',64); hold('choir',a+2.4,1.6,'F4 A4 C5',56)
a=C['does']; hit(a+.05,'F6',('brass','strings'),104,.6,False); run_('harp',a,'F4 A4 C5 F5 A5 C6 F6',.05,1,92)
# the wedding: bells & glow
a=C['wed']; hold('strings',a,1.8,'F3 C4 A4 F5',70); hold('choir',a,1.8,'F4 A4 C5',60); run_('glock',a+.1,'F6 C6 A5 F5',.12,.8,84)
# the bill: near silence before the number, then the drop
a=C['hope']; hold('low',a,3.2,'F1',42); tune('cel',a+.2,'C6:1 A5:1',50,a+1.8,swing=False)
a=C['lost']; hit(a+.75,'D6',('brass','orch'),116,.6); hold('low',a+.75,2.6,'D1',70); hold('trem',a+.75,2.6,'D3 F3 Bb3',62); run_('xylo',a+1.2,'F6 D6 Bb5 A5 F5 D5',.08,.4,74)
a=C['paper']; hold('strings',a,2.9,'D3 F3 A3',56); tune('clar',a+.6,'A4:1 G4:.5 F4:.5 E4:2',58,C['reveal'],swing=False)
# reveal and warm end
a=C['reveal']; hit(a+.55,'F6',('strings','brass'),96,.6,False); run_('harp',a+.5,'F4 A4 C5 F5 A5 C6',.06,1,92); hold('strings',a+.5,END-a-.5,'F3 C4 A4 F5',70); hold('choir',a+.5,END-a-.5,'F4 A4 C5',58)
a=C['fin']; tune('tpt',a+.2,'C5:1 F5:1 A5:2 G5:1 F5:1 C6:2 A5:2',70,END,swing=False); hit(a+1.9,'F6',('brass','orch'),94,.6); run_('harp',a+1.9,'F5 A5 C6 F6',.06,1,88)
save()
