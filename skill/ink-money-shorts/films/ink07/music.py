from musiclib import *
# hook: cocky brass vamp under the contract, NO = hit
hold('low',0,3.1,'Bb1',58); tick8('pizz',0,C['no'],'Bb2 . F3 . Bb2 . D3 .',.25,70); hit(1.3,'Bb6',('brass',),84,.3,False)
a=C['no']; hit(a+.35,'Dbdim',('brass','orch'),112,.45)
# New York 1930: crash sting, then cold, sad bread line (minor, clarinet)
a=C['nyc']; hold('strings',a,3.2,'G3 D4 Bb4',60); hit(a+.65,'Dbdim',('brass',),90,.3,False); run_('xylo',a+.7,'G6 Eb6 C6 G5 Eb5 C5',.07,.4,74)
b=a+3.2; hold('low',b,C['brew']-b,'G1',52); hold('strings',b,C['brew']-b,'G3 Bb3 D4',52); tune('clar',b+.2,'D5:1 C5:.5 Bb4:.5 A4:1 G4:2 Bb4:1 A4:1.5',58,C['brew'],swing=False)
# brewery: warm cheeky stride starts — Babe wants a raise
a=C['brew']; run_('harp',a,'G4 Bb4 D5 G5',.07,.6,70); stride(F(a+1.5),F(C['rupp']),['Bb6','G7','Cm7','F7'],70,comp='piano',chop=None); tune('clar',a+1.7,'F5:.5 G5:.5 Bb5:1 D6:.5 C6:.5 Bb5:1 G5:.5 F5:1.5',72,C['rupp'])
a=C['ask']; run_('xylo',a+2.15,'Bb5 C6 D6 F6',.06,.4,80)
# Ruppert: stern low brass, the number
a=C['rupp']; hold('low',a,4.2,'Eb1',64); hold('bassoon',a+.1,4,'Eb2 Bb2',62); hold('mute',a+.5,.6,'Eb4 Gb4',70); hit(a+.45,'Ebm',('brass',),88,.35,False)
# the President's pay: stately, then plant: soft glock motif (the number)
a=C['plant']; hold('strings',a,2.6,'Bb3 F4 D5',62); tune('tpt',a+.2,'F5:1 Bb5:1 D6:1.5',62,a+2.5,swing=False); b=a+2.55; hold('low',b,2.9,'Bb1',44); tune('glock',b+.1,'D6:.5 F6:.5 Bb6:1',62,b+1.5,swing=False); tune('glock',b+1.6,'D6:.5 F6:.5 Bb6:1.5',70,b+2.9,swing=False)
# walks out: defiant brass, then off to Florida — bright train groove
a=C['walk']; hit(a+.5,'Bb6',('brass','strings'),96,.4,False); b=a+2.4; groove(b,C['press'],['F6','D7','Gm7','C7'],72,chop='banjo'); tune('tpt',b+.1,'C5:.5 F5:.5 A5:1 C6:.5 A5:.5 F5:1',74,C['train'])
a=C['train']; run_('harp',a+1.05,'F5 A5 C6 F6 A6',.04,.6,90); tune('clar',a+1.4,'A5:.5 C6:.5 A5:.5 F5:.5 G5:1',70,C['press'])
# sportswriter: grumpy minor, newspaper hit
a=C['press']; hold('low',a,4.2,'D1',56); hold('trem',a,4.2,'D3 F3 A3',54); hit(a+1.9,'D6',('brass',),92,.35,False)
# but Babe knows: swagger build, 46 home runs, cash
a=C['know']; hold('strings',a,1.4,'F3 C4 A4',56); b=a+1.4; groove(b,C['come'],['F6','Bb7','F6','C7'],78); run_('xylo',b+.1,'F5 A5 C6 F6 A6 C7',.06,.4,84); hit(b+1.65,'F6',('brass',),94,.35,False)
# the boss comes: comic tuba march
a=C['come']; oompah(a,C['hotel'],bass='Bb1 F1',ch_='D3 F3',step=.36,v=88)
# hotel room: ticking, near silence, then the reveal
a=C['hotel']; hold('low',a,C['reveal']-a,'Bb0',46); tick8('timp',a+1.1,C['reveal']-.4,'F2 . . .',.25,58)
a=C['reveal']; hit(a+.05,'Bb6',('brass','orch'),118,.6); run_('harp',a,'Bb3 D4 F4 Bb4 D5 F5 Bb5',.04,1,96); groove(a+.3,C['ruth'],['Bb6','G7','Eb6','F7'],80,chop='banjo'); tune('tpt',a+.4,'F5:.5 Bb5:.5 D6:1 F6:1 D6:.5 Bb5:.5 C6:2',82,C['more'])
a=C['more']; hit(a+2.25,'F6',('brass',),86,.3,False)
# Why not? cheeky, light; then warm end, motif returns (D F Bb) bigger
a=C['ruth']; tick8('pizz',a,C['fin'],'Bb2 . F3 . D3 . F3 .',.25,66); run_('xylo',a+.9,'Bb5 D6 F6',.07,.4,74)
a=C['fin']; hold('strings',a,END-a,'Bb3 F4 D5',68); hold('choir',a+.3,END-a-.3,'Bb4 D5 F5',54); tune('tpt',a+2.1,'D5:.5 F5:.5',60,a+3.0,swing=False); run_('harp',a+3.55,'Bb4 D5 F5 Bb5',.04,.6,80)
save()
