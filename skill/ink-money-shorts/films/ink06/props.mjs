// props.mjs — ink06 Ann Lowe, New York & Newport 1953: ivory gown, pink bridesmaid gowns, Lexington Ave studio, burst pipe, Newport mansion door, butler, ledger, society page.
import * as X from "./lib.mjs"; import {IK,ink,blob,mir,hatch,dry,freck,finger,sm,pth} from "./ink.mjs"; import * as K from "./cast.mjs";
const {hash,noise,lerp,clamp,mix,rgba,lg,rg,op,at,T,glow,PI}=X;
export const box=(g,x,y,w,h,c,lw=7,o={})=>{const p=(ax,ay,bx,by)=>[0,.25,.5,.75].map(k=>[lerp(ax,bx,k),lerp(ay,by,k)]);return blob(g,[...p(x,y,x+w,y),...p(x+w,y,x+w,y+h),...p(x+w,y+h,x,y+h),...p(x,y+h,x,y)],c,lw,{raw:1,...o})};
export const RIM="rgba(255,140,80,.6)",SHD="rgba(70,50,170,.5)";export const circ=(r,n=16,x=0,y=0,ry=r)=>Array.from({length:n},(_,i)=>[x+Math.cos(i/n*2*PI)*r,y+Math.sin(i/n*2*PI)*ry]);
const IVORY="#fbf1dc",IV2="#efdcb8",PINK="#f6a8b8";
/** fabric rose (Ann Lowe's signature flower), r radius */
export function rose(g,r=40,c=IVORY,seed=1){blob(g,circ(r,12),c,Math.max(3,r*.1),{seed,in:g=>{dry(g,-r,-r,2*r,2*r,4,-.6,"rgba(160,90,140,.35)",r*.12,r*.8,seed)}});for(let k=0;k<3;k++){const a=k*2.1+seed;ink(g,sm(Array.from({length:8},(_,i)=>{const q=a+i*.75,rr=r*(.18+i*.08);return[Math.cos(q)*rr,Math.sin(q)*rr]})),Math.max(2,r*.07),{raw:1,col:"rgba(120,60,90,.6)",seed:k})}}
// ANN LOWE (b. Clayton, Alabama ~1898; 1953 ~55): brown skin, short dark waved hair, pearl studs, tape measure round her neck, a fabric rose pinned at her collar, navy work dress
export const ANN={skin:"brown",fem:1,face:"soft",hair:{k:"bob",c:"#1e1218"},wear:"dress",coat:"#26346e",collar:"#f6ead2",lips:"#8a2a3a",iris:"#3a2018",blush:.5,ear:"#fff6ee",brows:10};
export function ann(g,o={}){K.person(g,{...ANN,...o});if(o.headOnly)return;
 // tape measure draped round the neck
 for(const s of[-1,1])blob(g,[[s*70,300],[s*100,310],[s*118,700],[s*96,1100],[s*66,1100],[s*84,700],[s*58,330]],"#ffd23a",5,{seed:s+3,in:g=>{for(let i=0;i<22;i++)ink(g,[[s*62+s*(i*1.5),340+i*36],[s*(78+i*1.4),342+i*36]],3,{seed:i,col:"rgba(60,30,20,.75)"})}});
 at(g,-150,420,0,1,g=>rose(g,46,IVORY,3));at(g,-112,470,0,1,g=>rose(g,30,PINK,5));
 // pins on the dress
 for(let i=0;i<4;i++){const y=560+i*26;ink(g,[[150,y],[210,y-14]],4,{col:"#c8c8e0"});blob(g,circ(8,8,150,y),"#d6243f",2)}}
/** Ann whole figure: o.walk, o.R arm, o.hold */
export function annFull(g,o={}){K.figure(g,{...ANN,skirt:1,...o})}
// THE BUTLER (invented stand-in): white tie and tails, slick grey hair, cold stare
export const BUT={skin:"pale",face:"long",hair:{k:"slick",c:"#b8b4c8"},wear:"suit",coat:"#16121f",tie:"#fff6ee",bow:1,brows:14,iris:"#5a6a8a",nose:1.15};
export function butler(g,o={}){K.person(g,{...BUT,...o})}
// SOCIETY LADY (invented stand-in): blonde set curls, pearls, fur stole
export const LADY={skin:"pale",fem:1,face:"soft",hair:{k:"bob",c:"#e8c070"},wear:"fur",coat:"#2a1a3a",collar:"#d8d0e0",lips:"#d6243f",iris:"#4a6aa8"};
export function lady(g,o={}){K.person(g,{...LADY,...o});if(o.headOnly)return;for(let i=0;i<9;i++){const a=.35+i/8*(PI-.7);blob(g,circ(13,8,Math.cos(a)*120,300+Math.sin(a)*70),"#fff8ee",3,{seed:i})}}
/** the ivory wedding gown on a dress form. origin floor centre, ~1400 tall. o.wet 0..1, o.sw skirt sway, o.glow */
export function gown(g,o={}){const{wet=0,sw=0,form=1,c=IVORY}=o;const cc=mix(c,"#c8c0b0",wet*.55),dk=mix(cc,"#8a6aa8",.35);
 if(form){ink(g,[[0,0],[0,-240]],22,{col:"#3a2a2a"});ink(g,[[-160,0],[0,-30],[160,0]],16,{col:"#3a2a2a"})}
 const dr=wet*60;
 // skirt: bouffant, tiers of tucked bands with little rosettes
 blob(g,[[-125,-760],[125,-760],[330+sw*20-dr,-480+dr],[470+sw*30-dr*1.6,-120],[520+sw*36-dr*2,-40],[0,-20],[-520+sw*36+dr*2,-40],[-470+sw*30+dr*1.6,-120],[-330+sw*20+dr,-480+dr]],cc,10,{in:g=>{
  for(let k=0;k<5;k++){const y=-660+k*130,w=200+k*72-dr*k*.2;ink(g,[[-w+sw*6,y],[-w*.4,y+16],[w*.4,y+16],[w+sw*6,y]],7,{seed:k+2,col:rgba(dk,.8)});for(let i=-3;i<=3;i++)at(g,i*w*.27+sw*5,y+30,0,1,g2=>rose(g2,15,mix(cc,"#ffffff",.2),i+k*7))}
  dry(g,140,-760,400,760,16,1.45,"rgba(255,150,90,.45)",14,160,3);dry(g,-540,-760,300,760,18,1.65,"rgba(70,50,170,.4)",14,160,5);
  if(wet>0){op(g,"source-over",wet,g=>{for(let i=0;i<14;i++){const x=(hash(i,3)-.5)*800,y=-700+hash(i,4)*640;g.fillStyle=i%3?"rgba(150,110,60,.5)":"rgba(90,70,110,.45)";g.beginPath();g.ellipse(x,y,40+hash(i,5)*60,24+hash(i,6)*40,0,0,7);g.fill()};for(let i=0;i<12;i++){const x=(hash(i,7)-.5)*700;ink(g,[[x,-700+hash(i,8)*200],[x+4,-300],[x+2,-40]],5,{seed:i,col:"rgba(120,90,60,.45)"})}})}}});
 // bodice with bands of tucking and a wide portrait neckline
 blob(g,[[-118,-770],[-178,-985],[-232,-1110],[-120,-1150],[0,-1120],[120,-1150],[232,-1110],[178,-985],[118,-770],[0,-745]],cc,9,{in:g=>{for(let k=0;k<9;k++){const y=-1080+k*36;ink(g,[[-190,y],[0,y+18-k],[190,y]],4,{seed:k,col:rgba(dk,.75)})}dry(g,60,-1150,140,400,8,1.5,"rgba(255,150,90,.5)",10,100,3);dry(g,-200,-1150,110,400,8,1.6,"rgba(70,50,170,.45)",10,100,5)}});
 blob(g,[[-232,-1112],[-120,-1160],[0,-1132],[120,-1160],[232,-1112],[210,-1090],[120,-1130],[0,-1100],[-120,-1130],[-210,-1090]],mix(cc,"#ffffff",.3),6,{raw:0});
 if(form){blob(g,[[-60,-1150],[-40,-1210],[0,-1220],[40,-1210],[60,-1150]],"#5a3a3a",6)}
 if(wet>0)for(let i=0;i<6;i++){const q=((o.t||0)*1.4+i/6)%1,x=(hash(i,9)-.5)*900;op(g,"source-over",wet*(1-q),g=>blob(g,[[x,-40+q*60-14],[x+9,-40+q*60],[x,-40+q*60+10],[x-9,-40+q*60]],"#bfe0ff",3))}}
/** pink silk bridesmaid gown on form, origin floor, ~1000 tall */
export function maid(g,o={}){const{wet=0,c=PINK,sw=0}=o;const cc=mix(c,"#9a8a8a",wet*.5);ink(g,[[0,0],[0,-160]],16,{col:"#3a2a2a"});
 blob(g,[[-110,-560],[110,-560],[300+sw*14,-120],[340+sw*20,-30],[0,-20],[-340+sw*20,-30],[-300+sw*14,-120]],cc,9,{in:g=>{for(let k=0;k<4;k++)ink(g,[[-120-k*50,-500+k*120],[0,-480+k*120],[120+k*50,-500+k*120]],5,{seed:k,col:rgba(mix(cc,"#6a2a5a",.4),.6)});dry(g,80,-560,260,540,10,1.45,RIM,12,120,3);dry(g,-340,-560,200,540,12,1.65,SHD,12,120,5);if(wet)op(g,"source-over",wet,g=>{for(let i=0;i<8;i++){g.fillStyle="rgba(120,90,60,.45)";g.beginPath();g.ellipse((hash(i,3)-.5)*500,-500+hash(i,4)*440,30+hash(i,5)*40,20+hash(i,6)*30,0,0,7);g.fill()}})}});
 blob(g,[[-110,-560],[-130,-760],[-160,-820],[0,-800],[160,-820],[130,-760],[110,-560]],cc,8,{in:g=>dry(g,40,-820,100,260,6,1.5,RIM,9,70,3)});blob(g,[[-120,-600],[120,-600],[116,-560],[-116,-560]],"#d6243f",6,{raw:1});blob(g,[[-40,-820],[-28,-860],[0,-866],[28,-860],[40,-820]],"#5a3a3a",5)}
/** bolt of ivory silk; u 0..1 unroll length along +x */
export function bolt(g,u=0,len=900){if(u>0)blob(g,[[0,-90],[len*u,-90+Math.sin(u*6)*10],[len*u+20,90],[0,90]],IVORY,7,{raw:1,in:g=>{for(let i=0;i<5;i++)ink(g,[[0,-60+i*30],[len*u,-60+i*30+Math.sin(i+u*5)*8]],3,{seed:i,col:"rgba(160,130,90,.4)"});dry(g,0,40,len*u,50,10,0,"rgba(110,80,170,.35)",9,100,3)}});
 blob(g,circ(100,16,0,0,100),IV2,8,{in:g=>{for(let k=1;k<5;k++)ink(g,sm(circ(100-k*18,14),true),3,{raw:1,closed:1,col:"rgba(140,110,70,.6)",seed:k});dry(g,-100,-100,200,200,6,-.7,"rgba(255,255,240,.6)",9,70,3)}});blob(g,circ(26,10),"#6a4a2a",5)}
/** black treadle sewing machine head with gold scrolls (no brand); needle bob n */
export function machine(g,n=0){blob(g,[[-300,0],[300,0],[300,-60],[-300,-60]],"#6a3a22",7,{raw:1,in:g=>dry(g,-300,-60,600,60,8,0,RIM,8,120,3)});
 blob(g,[[-240,-60],[-240,-300],[-200,-340],[200,-340],[230,-300],[230,-200],[150,-200],[150,-260],[-150,-260],[-150,-60]],"#18141e",8,{in:g=>{for(let i=0;i<6;i++)ink(g,sm([[-210+i*60,-310],[-190+i*60,-326],[-170+i*60,-306]]),5,{raw:1,col:"#e0b040",seed:i});dry(g,-240,-340,480,60,8,0,"rgba(255,200,120,.4)",8,80,3)}});
 const y=-200+n*40;ink(g,[[190,-200],[190,y],[190,y+40]],7,{col:"#c8c8e0"});blob(g,circ(40,12,-260,-200),"#3a3448",6,{in:g=>ink(g,[[-290,-200],[-230,-200]],5,{col:"#e0b040"})})}
/** Lexington Ave studio: wall, window with Chrysler-style spire, shelves of fabric bolts; built as a paint fn (1400x2400) */
export function studio(g){g.fillStyle="#e8b8b0";g.fillRect(0,0,1400,2400);for(let i=0;i<16;i++){g.fillStyle=i%2?"#f0c4b8":"#dcaaa6";g.fillRect(i*90,0,45,1600)}
 for(let i=0;i<60;i++){g.fillStyle=["#fff0e0","#c87890","#8ab0a0"][i%3];g.beginPath();g.arc(hash(i,1)*1400,hash(i,2)*1500,8+hash(i,3)*8,0,7);g.fill()}
 // window, NYC dusk with the spire
 g.fillStyle="#f6eee0";g.fillRect(760,180,520,820);g.fillStyle=lg(g,0,200,0,980,[0,"#3a3a8a"],[.6,"#c07aa8"],[1,"#ffb88a"]);g.fillRect(790,210,460,760);
 g.fillStyle="#4a3a7a";for(let i=0;i<8;i++){const h=200+hash(i,5)*300;g.fillRect(790+i*60,970-h,52,h)}
 g.fillStyle="#d8d0e8";g.fillRect(990,520,90,450);for(let k=0;k<6;k++){g.beginPath();g.ellipse(1035,520-k*38,60-k*9,46-k*4,0,PI,0);g.fill()}g.fillRect(1031,250,8,80);
 g.fillStyle="#3a3070";for(let k=0;k<6;k++)for(let i=-2;i<=2;i++){g.beginPath();g.moveTo(1035+i*(14-k*2),510-k*38);g.lineTo(1035+i*(10-k*2),470-k*38);g.lineTo(1035+i*(12-k*2)+4,470-k*38);g.fill()}
 g.fillStyle="#ffd98a";for(let i=0;i<40;i++)if(hash(i,9)>.4)g.fillRect(800+hash(i,6)*440,700+hash(i,7)*260,10,14);
 g.fillStyle="#f6eee0";g.fillRect(1010,180,20,820);g.fillRect(760,580,520,20);
 // shelves of bolts at left
 g.fillStyle="#7a4a2a";for(let k=0;k<4;k++)g.fillRect(40,300+k*230,560,26);for(let k=0;k<4;k++)for(let i=0;i<5;i++){g.fillStyle=["#fbf1dc","#f6a8b8","#b8d0f0","#e8c070","#c890d0"][(i+k)%5];g.fillRect(60+i*106,300+k*230-170,90,170)}
 g.fillStyle="#9a5a3a";g.fillRect(0,1600,1400,40);g.fillStyle="#7a4a3a";g.fillRect(0,1640,1400,760);g.fillStyle="rgba(255,210,160,.25)";for(let i=0;i<12;i++)g.fillRect(0,1700+i*60,1400,6)}
/** ceiling pipe, crack 0..1 spray */
export function pipe(g,cr=0,t=0){ink(g,[[-700,0],[700,0]],70,{col:"#6a6a86"});for(const x of[-400,0,400])box(g,x-50,-50,100,100,"#8a8aa6",7);ink(g,[[-700,-26],[700,-26]],8,{col:"rgba(255,200,160,.6)"});
 if(cr>0){ink(g,[[180,20],[200,36],[188,50],[210,64]],6);for(let i=0;i<60;i++){const q=((t*2.6+i/60)%1),a=PI/2+(hash(i,3)-.5)*2.2*cr,l=q*1100*cr;op(g,"source-over",.9*(1-q*.5),g2=>blob(g2,circ(14+q*26,8,200+Math.cos(a)*l,40+Math.sin(a)*l+q*q*300),"#bfe6ff",3))}}}
/** wall calendar: month, big day n */
export function calendar(g,n,lbl="SEPT 1953"){box(g,-220,-280,440,560,"#fffaf0",9,{in:g=>{g.fillStyle="#d6243f";g.fillRect(-220,-280,440,120);dry(g,120,-280,100,560,6,1.57,RIM,8,80,3)}});T(g,lbl,0,-200,62,"Bebas","#fff",{sp:4});T(g,""+n,0,130,260,"Bebas","#1a1a3a");for(const x of[-120,120])blob(g,circ(16,8,x,-280),"#3a3a5a",4)}
/** Newport shingle mansion, base centre, ~1500 wide, 1100 tall */
export function mansion(g,o={}){const{lit=.6}=o;const SH="#8a8aa0",TR="#f8f2e6";
 box(g,-760,-520,1520,520,SH,9,{in:g=>{for(let r=0;r<18;r++)for(let i=0;i<40;i++)ink(g,[[-760+i*40+(r%2)*20,-500+r*28],[-740+i*40+(r%2)*20,-498+r*28]],2.5,{seed:i+r,col:"rgba(50,40,80,.35)"});dry(g,300,-520,460,520,14,1.57,RIM,12,140,3);dry(g,-760,-520,300,520,14,1.57,SHD,12,140,5)}});
 for(const[x,w,h]of[[-560,380,420],[0,460,520],[520,360,380]]){blob(g,[[x-w/2-30,-500],[x,-500-h],[x+w/2+30,-500]],"#5a4a6a",9,{raw:1,in:g=>{for(let i=0;i<8;i++)ink(g,[[x-w/2,-520-i*h/9],[x+w/2,-520-i*h/9]],3,{seed:i,col:"rgba(30,20,50,.4)"});dry(g,x,-500-h,w/2,h,8,.9,RIM,10,90,3)}});box(g,x-w*.18,-500-h*.55,w*.36,h*.34,lit?mix("#3a3a5a","#ffcf6a",lit):"#3a3a5a",6)}
 box(g,-90,-1120,70,260,"#8a4a3a",7);box(g,440,-1000,60,200,"#8a4a3a",7);
 for(const x of[-650,-470,-300,300,470,650])box(g,x-40,-420,80,130,lit?mix("#3a3a5a","#ffcf6a",lit*.8):"#3a3a5a",6,{in:g=>ink(g,[[x,-420],[x,-290]],4,{col:TR})});
 // porch + front door
 box(g,-260,-260,520,40,TR,7);for(const x of[-240,-80,80,240])box(g,x-14,-220,28,220,TR,5);box(g,-80,-230,160,230,"#f2ece0",7,{in:g=>{box(g,-60,-200,55,180,"#e6dccb",4);box(g,5,-200,55,180,"#e6dccb",4)}});blob(g,circ(10,8,40,-110),"#e0b040",3)}
/** big front door close-up, origin centre bottom, 700 wide 1500 tall; open 0..1 */
export function door(g,open=0,o={}){const{light=1}=o;box(g,-440,-1700,880,1700,"#e8e0d4",10,{in:g=>{dry(g,200,-1700,240,1700,14,1.57,RIM,12,140,3);dry(g,-440,-1700,200,1700,14,1.57,SHD,12,140,5)}});
 // fanlight
 blob(g,[[-330,-1380],[-300,-1520],[-160,-1620],[0,-1650],[160,-1620],[300,-1520],[330,-1380]],"#ffd98a",8,{raw:1,in:g=>{for(let i=0;i<9;i++){const a=PI+i/8*PI;ink(g,[[0,-1380],[Math.cos(a)*330,-1380+Math.sin(a)*260]],5,{seed:i})}}});
 box(g,-330,-1370,660,1370,"#20141c",8);if(open>0)op(g,"lighter",open*light,g=>{g.fillStyle=lg(g,0,-1370,0,0,"rgba(255,220,150,.95)","rgba(255,160,90,.7)");g.fillRect(-326,-1366,652,1366)});
 for(const s of[-1,1]){g.save();g.translate(s*330,0);g.scale(1-open*.85,1);box(g,s<0?0:-330,-1370,330,1370,"#f8f4ec",8,{in:g=>{const x0=s<0?0:-330;box(g,x0+50,-1300,230,560,"#efe8dc",5);box(g,x0+50,-680,230,600,"#efe8dc",5);dry(g,x0,-1370,330,1370,8,1.57,s>0?RIM:SHD,10,120,s+4)}});if(s<0){blob(g,circ(22,10,280,-700),"#e0b040",5);blob(g,circ(48,12,165,-1000,56),"#e0b040",6,{in:g=>blob(g,circ(30,10,165,-990,36),"#20141c",0)})}g.restore()}
 box(g,-520,-40,1040,60,"#c8c0b8",7)}
/** "SERVICE ENTRANCE" sign with arrow */
export function sign(g){box(g,-300,-80,600,160,"#2a3a2a",8,{in:g=>dry(g,150,-80,150,160,6,1.57,RIM,8,80,3)});T(g,"SERVICE ENTRANCE",-30,22,62,"Bebas","#f6eee0",{sp:3,max:440});blob(g,[[230,-40],[290,0],[230,40],[230,16],[190,16],[190,-16],[230,-16]],"#ffd23a",4,{raw:1})}
/** dress box tied with ribbon */
export function dbox(g,c="#f6f0e6"){box(g,-220,-130,440,130,c,8,{in:g=>dry(g,80,-130,140,130,6,1.57,RIM,8,60,3)});box(g,-232,-150,464,40,mix(c,"#ffffff",.3),7);box(g,-16,-150,32,150,"#d6243f",0);blob(g,[[0,-150],[-60,-200],[-70,-160]],"#d6243f",5,{raw:1});blob(g,[[0,-150],[60,-200],[70,-160]],"#d6243f",5,{raw:1})}
/** envelope with wax seal; open 0..1, card text */
export function letter(g,open=0){if(open>0){const y=-260*open;box(g,-300,-180+y,600,400,"#fffaf0",7,{in:g=>{T(g,"A WEDDING",0,-80+y,66,"Limelight","#2a1c3a",{max:520});T(g,"NEWPORT, R.I.",0,0+y,52,"Elite","#2a1c3a");T(g,"SEPT. 12, 1953",0,70+y,48,"Elite","#8a1a2a")}})}
 box(g,-360,-200,720,440,"#f4e6cc",9,{in:g=>{ink(g,[[-360,-200],[0,40],[360,-200]],6);dry(g,200,-200,160,440,8,1.57,RIM,9,80,3)}});if(open<.5)blob(g,circ(46,12,0,30),"#b01a2a",6,{in:g=>blob(g,circ(20,8,0,30),"#8a0a1a",0)})}
/** ledger page: rows; a: +$700 written 0..1; b: -$2,200 struck 0..1 */
export function ledger(g,a=0,b=0){box(g,-400,-560,800,1120,"#f6f0dc",9,{in:g=>{for(let i=0;i<20;i++)ink(g,[[-400,-460+i*52],[400,-460+i*52]],2,{seed:i,col:"rgba(90,120,170,.4)"});ink(g,[[110,-560],[110,560]],3,{col:"rgba(200,60,60,.5)"});dry(g,250,-560,150,1120,8,1.57,RIM,9,90,3)}});
 T(g,"NEWPORT WEDDING, SEPT. 1953",0,-490,46,"Elite","#2a1c3a",{max:720});T(g,"GOWNS",-360,-380,44,"Elite","#3a2a4a",{al:"left"});T(g,"PROFIT",-360,-120,60,"Elite","#3a2a4a",{al:"left"});
 if(a>0)op(g,"source-over",clamp(a*2),g=>T(g,"+$700",250,-110,80,"Elite","#1c5a2a",{max:250}));
 if(b>0){g.lineWidth=14;g.strokeStyle="#d6243f";g.beginPath();g.moveTo(120,-170);g.lineTo(120+260*clamp(b*2),-170+80*clamp(b*2));g.stroke();if(b>.4)at(g,0,180,-.12,lerp(2,1,clamp((b-.4)*3)),g=>{T(g,"–$2,200",0,0,200,"Bebas","#d6243f",{lw:24,ink:"#fff6ee"})})}}
/** society page: headline, gown sketch, credit line blank */
export function paper(g,u=1){box(g,-440,-620,880,1240,"#efe6d2",9,{in:g=>{dry(g,250,-620,190,1240,10,1.57,RIM,9,90,3);for(let c=0;c<3;c++)for(let i=0;i<26;i++)ink(g,[[-400+c*290,40+i*20],[-150+c*290-hash(i+c,3)*60,40+i*20]],3,{seed:i+c*30,col:"rgba(40,30,50,.45)"})}});
 T(g,"SOCIETY",0,-520,110,"Abril","#1a1424",{max:760});ink(g,[[-420,-490],[420,-490]],5);T(g,"SENATOR WEDS IN NEWPORT",0,-420,60,"Bebas","#1a1424",{sp:2,max:780});
 box(g,-380,-380,320,400,"#d8cfbc",6,{in:g=>at(g,-220,10,0,.28,g=>gown(g,{form:0}))});for(let i=0;i<9;i++)ink(g,[[-20,-360+i*42],[390,-360+i*42]],3,{seed:i,col:"rgba(40,30,50,.45)"});
 T(g,"BRIDE IN IVORY SILK",190,-300,40,"Elite","#1a1424",{max:380});T(g,"GOWN BY:",120,-40,52,"Elite","#1a1424",{al:"right"});
 if(u>0){op(g,"source-over",.7+.3*Math.sin(u*20),g=>{g.lineWidth=7;g.strokeStyle="#d6243f";g.setLineDash([18,14]);g.strokeRect(140,-90,260,66);g.setLineDash([])});T(g,"?",270,-38,64,"Bebas","#d6243f")}}
/** St. Mary's, Newport: Gothic brownstone church, base centre */
export function church(g){const ST="#8a5a4a";box(g,-420,-560,840,560,ST,9,{in:g=>{for(let r=0;r<12;r++)ink(g,[[-420,-520+r*44],[420,-518+r*44]],3,{seed:r,col:"rgba(40,20,30,.35)"});dry(g,200,-560,220,560,12,1.57,RIM,11,120,3)}});
 blob(g,[[-460,-560],[0,-860],[460,-560]],"#5a3a3a",9,{raw:1});box(g,-140,-1150,280,600,ST,9,{in:g=>dry(g,40,-1150,100,600,8,1.57,RIM,10,100,5)});blob(g,[[-160,-1150],[0,-1700],[160,-1150]],"#5a3a4a",9,{raw:1,in:g=>dry(g,0,-1700,160,550,8,1.3,RIM,10,100,3)});
 blob(g,[[-90,0],[-90,-260],[0,-360],[90,-260],[90,0]],"#3a1c2a",7);blob(g,[[-60,-760],[-60,-900],[0,-980],[60,-900],[60,-760]],"#ffcf6a",6);for(const x of[-300,300])blob(g,[[x-50,-200],[x-50,-380],[x,-450],[x+50,-380],[x+50,-200]],"#ffcf6a",6,{in:g=>{ink(g,[[x,-450],[x,-200]],4);ink(g,[[x-50,-320],[x+50,-320]],4)}})}
/** bride seen from behind: dark hair, long tulle veil, the gown */
export function brideBack(g,o={}){const{sw=0}=o;gown(g,{form:0,sw});blob(g,circ(70,14,0,-1230,82),"#2a1a1a",7,{in:g=>dry(g,-70,-1300,140,160,6,1.3,"rgba(255,170,110,.4)",8,60,3)});
 op(g,"source-over",.62,g=>blob(g,[[-60,-1300],[60,-1300],[300+sw*40,-500],[460+sw*60,0],[-460+sw*60,0],[-300+sw*40,-500]],"#fffaf2",5,{in:g=>{for(let i=0;i<10;i++)ink(g,[[-50+i*11,-1290],[-360+i*80+sw*50,-10]],2,{seed:i,col:"rgba(170,150,190,.5)"})}}));
 blob(g,[[-70,-1300],[0,-1330],[70,-1300],[60,-1270],[-60,-1270]],"#f6e8c8",5)}
/** 1950s woodie station wagon side view facing right, base centre */
export function wagon(g,t){const bob=Math.abs(Math.sin(t*12))*4;g.save();g.translate(0,-bob);blob(g,[[-470,-90],[-470,-300],[-380,-420],[160,-420],[260,-300],[460,-260],[480,-90]],"#6a8ab0",9,{raw:1,in:g=>{box(g,-470,-300,560,190,"#b07a40",5,{in:g=>{for(let i=0;i<5;i++)box(g,-450+i*110,-280,90,150,"#d8a060",4)}});dry(g,-470,-420,950,120,10,0,RIM,9,120,3)}});
 box(g,-360,-400,190,110,"#a8c8e8",6);box(g,-150,-400,190,110,"#a8c8e8",6,{in:g=>at(g,-60,-300,0,.5,g=>dbox(g))});box(g,60,-400,120,110,"#a8c8e8",6);box(g,430,-200,50,30,"#ffe8a0",4);ink(g,[[-470,-100],[480,-100]],10,{col:"#d8d8e8"});g.restore();
 for(const x of[-290,300])at(g,x,-80,t*20,1,g=>{blob(g,circ(80,16),"#1a1428",8);blob(g,circ(46,12),"#f6f2ea",5);blob(g,circ(22,10),"#9a9ab4",4)})}
/** a hand dropping bills: the money she spends */
export function purse(g){blob(g,[[-200,0],[-220,-220],[0,-260],[220,-220],[200,0]],"#3a2a5a",8,{in:g=>dry(g,60,-260,140,260,7,1.57,RIM,9,70,3)});ink(g,[[-120,-240],[0,-360],[120,-240]],10,{col:"#e0b040"});blob(g,circ(18,8,0,-250),"#e0b040",4)}
export function phone(g,lift=0){box(g,-200,-60,400,160,"#18141e",8,{in:g=>dry(g,60,-60,140,160,6,1.57,RIM,8,60,3)});blob(g,circ(90,16,0,20,60),"#2a2632",6,{in:g=>{for(let i=0;i<10;i++){const a=i/10*2*PI;blob(g,circ(12,8,Math.cos(a)*60,20+Math.sin(a)*40),"#e8e0d0",3)}}});
 g.save();g.translate(0,-80-lift*120);g.rotate(-lift*.2);ink(g,[[-180,0],[-120,-40],[120,-40],[180,0]],46,{col:"#18141e"});g.restore()}
/** a clock face; hands spin with t */
export function clock(g,t,sp=1){blob(g,circ(170,20),"#fff6e6",9,{in:g=>dry(g,40,-170,130,340,6,1.57,RIM,8,80,3)});for(let i=0;i<12;i++){const a=i/12*2*PI;ink(g,[[Math.cos(a)*130,Math.sin(a)*130],[Math.cos(a)*150,Math.sin(a)*150]],6)}
 const a=t*sp*2*PI,b=t*sp*2*PI/12;ink(g,[[0,0],[Math.cos(a-PI/2)*130,Math.sin(a-PI/2)*130]],8);ink(g,[[0,0],[Math.cos(b-PI/2)*90,Math.sin(b-PI/2)*90]],12);blob(g,circ(14,8),"#d6243f",4)}
