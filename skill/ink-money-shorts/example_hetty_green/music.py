from musiclib import *
# the older local helpers below count in frames (30/s); new scores should use musiclib's helpers, which use seconds
PROG.update(harp=46,cello=42,horn=60,choir=52,low=43,cel=8)
F=lambda t:t*30
def hold(inst,t,d,ks,v=64):
    for k in ks.split(): note(inst,F(t),d*30,n(k),v)
def tick8(inst,t0,t1,seq,step=7.5,v=80):
    i=0;f=F(t0)
    while f<F(t1)-3: 
        k=seq.split()[i%len(seq.split())]
        if k!='.': note(inst,f,step*.7,n(k),v-(8 if i%2 else 0))
        f+=step;i+=1
def roll(k,t0,t1,v0,v1,st=2.2,inst=None):
    m=int((F(t1)-F(t0))/st)
    for i in range(m): 
        v=v0+(v1-v0)*i/max(1,m)
        note('timp',F(t0)+i*st,st*1.5,k,v) if inst is None else drum(F(t0)+i*st,k,v)
def hit(t,c,ins=('brass','orch'),v=108,d=10,cy=1):
    stab(F(t),c,ins,v,d,57)
    if cy: drum(F(t),49,v); drum(F(t),36,122)
# 1 hook: ticking dread
hold('low',0,6.2,'A1 E2',86); hold('strings',.0,2.5,'A2 E3 C4',58); hold('trem',2.4,1.5,'F3 A3 D4',62); hold('trem',3.9,2.3,'E3 G#3 D4 B4',80); tick8('pizz',0,5.35,'A2 . E3 C3 A2 . E3 D#3',7.5,92)
hold('cel',.05,.6,'A5'); hold('cel',.95,.6,'E5'); note('timp',F(5.42),30,33,122); hold('orch',5.42,.5,'A3 C4 E4',84); roll(38,5.7,6.25,34,88,2,1)
# 2 the banker: pompous oom-pah
f=F(6.42);b=0
while f+b*11<F(9.05):
    note('tuba',f+b*11,7,n(['F2','C2'][(b//2)%2]),98) if b%2==0 else [note('bassoon',f+b*11,5,n(k),80) for k in('A3','C4')]+[note('honky',f+b*11,5,n(k),58) for k in('F4','A4','C5')]; b+=1
mel('clar',F(6.5),'C5:.5 F5:.5 A5:.5 G5:.5 F5:.5 D5:.5 C5:.5 A4:.5 Bb4:.5 C5:.5',74,F(8.95))
for i,k in enumerate('F4 A4 C5 F5 A5 C6 F6'.split()): note('harp',F(9.12)+i*1.6,26,n(k),92)
# 3 she kept it
for t,k in((10.42,'A3'),(10.72,'C4'),(11.0,'G#3')): note('pizz',F(t),8,n(k),108); 
hold('low',11.3,.8,'A1',90)
# 4 sly walk: dress, stamp, office
a,z=C['dress'],C['notice']
stride(F(a),F(z)-4,['Am','Am','E7','Am','Dm','Am','E7','Am','F','E7'],70,bass='bass',comp='pizz',chop='gtr'); brush(F(a)+15,F(z)-4,52)
mel('clar',F(a),'.:.5 E5:.5 A5:.5 G#5:.5 A5:1 C6:.5 B5:.5 A5:1 .:.5 E5:.5 G#5:.5 B5:.5 D6:.5 C6:.5 A5:1 .:1 F5:.5 A5:.5 D6:1 C6:.5 A5:.5 E5:1 .:.5 D#5:.5 E5:.5 G#5:.5 B5:.5 G#5:.5 A5:1',86,F(z)-6)
mel('cel',F(a)+37,'E6:.5 C6:.5 A5:.5 E6:.5 D6:.5 B5:.5',84,F(14.7)); hold('glock',17.2,.8,'A6',84); stab(F(M['office'][0]+1.05),'E7',('brass',),92,5)
# 5 noticed
hold('trem',z,1.7,'A3 C4 D#4 F#4',70); hold('low',z,1.7,'A1',90); hold('piano',z+.9,.9,'D#5',50)
# 6 sellers: nervous comedy
a=C['rich'];f=F(a);i=0
while f+i*7.5<F(M['cars'][1]):
    note('pizz' if i%2==0 else 'xylo',f+i*7.5,4,n('D3 A4 F4 A4 A2 G4 C#5 G4'.split()[i%8])+(12 if i%2 else 0),84); i+=1
mel('bassoon',f+15,'D3:.5 F3:.5 A3:.5 F3:.5 E3:.5 G3:.5 C#4:.5 A3:.5 D4:.5 A3:.5 F3:.5 D3:.5',86,F(26.2)); brush(f,F(M['cars'][1]),50)
hit(M['rich'][0]+2.58,'D6',('brass','tpt'),92,9,0); hit(M['cars'][0]+.05,'G6',('brass','tpt'),94,9,0)
for i,k in enumerate('D5 F#5 A5 D6'.split()): note('harp',F(M['rich'][0]+2.5)+i*1.6,22,n(k),84); note('harp',F(M['cars'][0])+i*1.6,22,n(k)+5,84)
# 7 why
a=C['why']; hold('cello',a,2.5,'A2',80); tick8('pizz',a+.1,a+2.3,'A2 . C3 . D#3 . E3 .',7.5,86); hold('trem',a+1.4,1.1,'D#4 A4',58)
# 8 piling up: build
a=C['pile'];L=C['oct']-a
for i in range(int(L*4)): note('strings',F(a)+i*7.5,6,n('C3')+[0,4,7,12,4,7,12,16,7,12,16,19][min(11,i)],62+i*4); note('harp',F(a)+i*7.5+3.7,14,n('C5')+[0,4,7,12][i%4],70)
hold('horn',a+.5,1.0,'C4 G4',74); hold('horn',a+1.5,1.1,'E4 C5',88); hold('cello',a,2.6,'C2 G2',84); hit(a+1.9,'C6',('brass',),94,12,0); drum(F(a+1.9),49,84)
# 9 October
a=C['oct']; hold('low',a,2.2,'E1 E2',96); tick8('xylo',a,a+2.0,'E6 .',7.5,60); roll(33,a+.8,C['panic'],40,120); hit(a+.82,'E7',('orch',),104,6,1)
# 10 panic → crash → doors
a=C['panic'];z=M['banks'][0]+.5; hit(a+.02,'E7',('brass','orch','tpt'),120,10,1)
f=F(a)+6;i=0
while f+i*3.75<F(z): 
    note('strings',f+i*3.75,3,n('A4 C5 E5 D#5 E5 C5 B4 G#4'.split()[i%8]),98); 
    if i%2==0: drum(f+i*3.75,38,60+(i%8==0)*34); note('low',f+i*3.75,5,n('A1' if (i//8)%2==0 else 'E1'),100)
    i+=1
for i in range(16): note('tbn',F(M['stocks'][0]+.35)+i*3.2,3.4,64-i,104); note('tuba',F(M['stocks'][0]+.35)+i*3.2,3.4,52-i,90)
hit(M['stocks'][0]+.02,'Am',('brass',),104,6,0); hit(M['banks'][0]+.53,'Dm',('brass','orch','strings'),122,16,1); note('timp',F(M['banks'][0]+.53),30,33,124)
# 11 the dark city
a=C['city']; hold('low',a,2.4,'D2 A1',88); hold('trem',a,2.4,'D3 F3 A3',56)
for i in range(6): note('timp',F(a+.1)+i*12,8,38,86-(i%2)*24)
# 12 she had it
a=C['had']; hold('strings',a,1.25,'D3 A3 D4 F#4',78); hold('horn',a+.2,1.05,'A4 D5',74)
for i,k in enumerate('D5 F#5 A5 D6 F#6 A6'.split()): note('cel',F(a+.35)+i*2.4,20,n(k),84)
# 13 silence … the number
a=M['one'][0]; hold('low',a,1.35,'D2',76); roll(38,a+.55,a+1.35,30,112); hit(a+1.38,'D6',('brass','orch','tpt','strings'),122,34,1); note('timp',F(a+1.38),40,38,124)
for i,k in enumerate('D5 F#5 A5 D6 F#6 A6 D7'.split()): note('harp',F(a+1.4)+i*1.5,30,n(k),100); note('glock',F(a+1.46)+i*1.9,18,n(k),76)
a=C['today'];z=C['loan']; stride(F(a),F(z)-5,['D','B7','E7','A7','D'],82,tuba=True); brush(F(a),F(z)-5,70); mel('tpt',F(a),'F#5:.5 A5:.5 D6:1 .:.5 D#6:.5 B5:1 E5:.5 G#5:.5 B5:.5 A5:.5 C#6:.5 D6:1',92,F(z)-5,dbl='picc')
# 14 deflated banker
a=C['loan'];f=F(a)+10;b=0
while f+b*17<F(M['ban2'][1]): 
    note('tuba',f+b*17,9,n('D2 A1 D2 C#2'.split()[(b//2)%4]),90) if b%2==0 else [note('bassoon',f+b*17,6,n(k),72) for k in('F3','A3')]; b+=1
mel('mute',f+17,'D5:1 C#5:1 C5:1 B4:1.5',66,F(M['ban2'][1]))
# 15 same nickel
a=M['back'][0]; tick8('pizz',C['back'],M['back'][1]-.5,'A2 . C3 . E3 . D#3 .',7.5,88); hold('cello',C['back'],3.2,'A2',66)
for i,k in enumerate('A5 E5 C5 A4'.split()): note('cel',F(a+.1)+i*4,16,n(k),76)
for t,k in((-.42,'E3'),(-.2,'G#3'),(.02,'A3')): note('pizz',F(M['back'][1]+t),8,n(k),112)
note('low',F(M['back'][1]+.02),12,n('A1'),104)
# 16 noble
a=C['died'];z=C['end']; hold('strings',a,1.4,'C3 G3 E4',72); hold('strings',a+1.35,1.3,'F3 A3 C4 F4',78); hold('choir',a,2.6,'G4 C5',58); mel('horn',F(a)+8,'G4:1 C5:1 E5:1.5 D5:.5 C5:1',92,F(z)+4,swing=False); hold('low',a,1.4,'C2',80); hold('low',a+1.35,1.3,'F1',80); hit(M['died'][0]+1.12,'F6',('brass',),76,16,0)
hold('trem',z,2.4,'A3 C4 E4',62); hold('low',z,2.4,'A1',84); hold('choir',z+.6,1.9,'E4 A4',62); hold('cel',M['witch'][0]+1.25,.9,'D#6 A5',70)
a=M['name'][0]; hold('strings',a-.05,1.2,'F3 C4 A4',74); roll(43,a+.35,a+1.12,28,108)
t=a+1.14; hit(t,'C6',('brass','tpt','strings'),112,40,1); hold('choir',t,1.6,'G4 C5 E5',84); hold('low',t,1.5,'C2',100)
for i,k in enumerate('C5 E5 G5 C6 E6 G6 C7'.split()): note('harp',F(t)+i*1.5,34,n(k),100)
save()
