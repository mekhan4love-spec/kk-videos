// ink05 — Edith Macefield: she said no to a million dollars (Ballard, Seattle, 2006-2008).
import * as E from "./core.mjs"; import * as K from "./cast.mjs"; import * as P from "./props.mjs";
const {W,H,PI,M,run,sequence,wall,paint,bgimg,cam,tint,word,pop,shake,flash,shafts,glow,talk,tw,lerp,inv,eio,eo,ei,back,hash,noise,at,op,T,lg,rg,ink,blob,dry,blurred,texo,sm,pth,IK,mix,rgba,clamp,hatch,rain,dust}=E;
const {edith,EDITH,house,walls,crane,check,stampNo,card,will,phone,truck,couch,teacup,hardhat,key,frame,box,RIM,SHD}=P;
const R=(s,a,b,e=eio)=>e(inv(a,b,s));const circ=(r,n=16,x=0,y=0,ry=r)=>Array.from({length:n},(_,i)=>[x+Math.cos(i/n*2*PI)*r,y+Math.sin(i/n*2*PI)*ry]);
const tag=(g,s,x,y,sz,k,rot=-.04,c="#ffd23a",f="Bebas")=>word(g,s,x,y,sz,k,rot,c,f);
const wGold=wall("#ffd873","#e8842e","#5a1f5a",12),wTeal=wall("#5ab8b0","#1f5a78","#0e1a3a",15),wBlue=wall("#5a6ac0","#262a6e","#0e0c30",14),wRose=wall("#ff9aa0","#c2407a","#3a0f3a",16),wNight=wall("#3a3a7a","#1a1a48","#08061e",18);
// Ballard street at rainy dusk (house + walls drawn live on top). ground at y 1500
const street=paint(1600,2400,g=>{g.fillStyle=lg(g,0,0,0,1500,[0,"#2a2a6a"],[.45,"#6a5aa8"],[.8,"#e08a8a"],[1,"#ffc89a"]);g.fillRect(0,0,1600,2400);
 g.fillStyle="#5a6aa0";g.beginPath();g.moveTo(0,1300);for(let i=0;i<=16;i++)g.lineTo(i*100,1180+Math.sin(i*.7)*50+hash(i,2)*40);g.lineTo(1600,1500);g.lineTo(0,1500);g.fill();
 g.fillStyle="#3a3a6a";for(let i=0;i<14;i++){const x=i*120-20,h=80+hash(i,4)*120;g.fillRect(x,1500-h,100,h)}
 g.fillStyle="#3a3450";g.fillRect(0,1500,1600,900);g.fillStyle="#5a5470";g.fillRect(0,1500,1600,70);g.fillStyle="#2a2440";g.fillRect(0,1700,1600,700);
 g.fillStyle="rgba(255,200,140,.35)";for(let i=0;i<30;i++)g.fillRect(hash(i,7)*1600,1740+hash(i,8)*600,60+hash(i,9)*160,6);
 g.strokeStyle="#1a1830";g.lineWidth=5;for(let k=0;k<3;k++){g.beginPath();g.moveTo(0,420+k*40);g.quadraticCurveTo(800,520+k*40,1600,430+k*40);g.stroke()}},1,41);
// Seattle from the water: Olympic-blue hills, skyline, the Needle
const sea=paint(1500,2300,g=>{g.fillStyle=lg(g,0,0,0,1400,[0,"#2a3a8a"],[.5,"#8a6ac0"],[.85,"#ff9a8a"],[1,"#ffd0a0"]);g.fillRect(0,0,1500,2300);
 g.fillStyle="#5a6aa8";g.beginPath();g.moveTo(0,1100);for(let i=0;i<=15;i++)g.lineTo(i*100,980+Math.sin(i*1.3)*60+hash(i,1)*50);g.lineTo(1500,1200);g.lineTo(0,1200);g.fill();
 g.fillStyle="#f2f0ff";for(let i=0;i<15;i++){const x=i*100,y=980+Math.sin(i*1.3)*60+hash(i,1)*50;g.beginPath();g.moveTo(x-30,y+26);g.lineTo(x,y);g.lineTo(x+36,y+30);g.fill()}
 for(let i=0;i<16;i++){const x=200+i*70,h=180+hash(i,3)*380;g.fillStyle=["#2a2a5a","#34306a","#3a2a62"][i%3];g.fillRect(x,1300-h,60,h);g.fillStyle="#ffd98a";for(let r=0;r<h/50-1;r++)if(hash(i*9+r,5)>.45)g.fillRect(x+12+(r%2)*20,1300-h+20+r*50,14,20)}
 g.fillStyle="#1e1a44";g.beginPath();g.moveTo(700,1300);g.lineTo(745,760);g.lineTo(755,760);g.lineTo(800,1300);g.fill();g.beginPath();g.ellipse(750,750,130,34,0,0,7);g.fill();g.beginPath();g.moveTo(640,745);g.lineTo(750,700);g.lineTo(860,745);g.fill();g.fillRect(744,560,12,150);g.fillStyle="#ffb070";g.fillRect(625,752,250,9);
 g.fillStyle="#2a3a7a";g.fillRect(0,1300,1500,1000);g.fillStyle="rgba(255,200,150,.4)";for(let i=0;i<40;i++)g.fillRect(hash(i,6)*1500,1320+hash(i,7)*700,40+hash(i,8)*200,5)},1,42);
// Edith's parlor: floral wallpaper, wainscot, lace window with concrete right outside
const parlor=paint(1300,2300,g=>{g.fillStyle="#c890a8";g.fillRect(0,0,1300,2300);for(let i=0;i<14;i++){g.fillStyle=i%2?"#d8a0b8":"#bc86a0";g.fillRect(i*96,0,48,1500)}
 for(let i=0;i<70;i++){const x=hash(i,1)*1300,y=hash(i,2)*1400;g.fillStyle=["#f6d0e0","#9ad0b0","#ffe08a"][i%3];g.beginPath();g.arc(x,y,12+hash(i,3)*10,0,7);g.fill()}
 g.fillStyle="#6a3a50";g.fillRect(0,1400,1300,40);g.fillStyle="#8a5a6a";g.fillRect(0,1440,1300,560);g.fillStyle="#5a3040";g.fillRect(0,2000,1300,300);
 g.fillStyle="#f6efe6";g.fillRect(820,300,420,700);g.fillStyle="#8a8aa6";g.fillRect(845,325,370,650);g.fillStyle="#6a6a8a";for(let k=0;k<5;k++)g.fillRect(845,325+k*130,370,8);
 g.fillStyle="rgba(255,255,255,.55)";for(let i=0;i<9;i++){g.beginPath();g.arc(870+i*44,340,26,0,7);g.fill()}g.fillRect(845,320,70,660);g.fillRect(1145,320,70,660)},1,43);
const kitchen=paint(1300,2300,g=>{g.fillStyle="#7ab0a0";g.fillRect(0,0,1300,2300);for(let y=0;y<1500;y+=80)for(let x=0;x<1300;x+=80){g.fillStyle=((x+y)/80)%2?"#8ac0b0":"#6aa090";g.fillRect(x,y,78,78)}g.fillStyle="#f2ead8";g.fillRect(0,1500,1300,800)},1,44);
const sk=K.SKIN.pale,VEST="#ff7a1a";
// Barry from behind: hard hat, orange vest, flannel shirt (a stand-in; his face is never shown)
function barryBack(g){blob(g,[[-330,1200],[-300,520],[-200,380],[0,350],[200,380],[300,520],[330,1200]],"#3a5a8a",10,{in:g=>{for(let i=-6;i<7;i++)ink(g,[[i*50,360],[i*54,1200]],5,{seed:i,col:"rgba(200,60,60,.45)"});dry(g,-330,400,200,800,12,1.57,SHD,12,120,3)}});
 blob(g,[[-220,1200],[-210,520],[-130,390],[130,390],[210,520],[220,1200]],VEST,9,{in:g=>{for(const y of[640,860])box(g,-220,y,440,46,"#f2f2ff",0);dry(g,60,400,160,800,9,1.57,RIM,10,100,5)}});
 blob(g,[[-70,380],[-60,260],[60,260],[70,380]],mix(sk,"#6a2a80",.3),7);blob(g,circ(130,16,0,150,140),"#6a4a3a",8,{in:g=>dry(g,-130,40,260,240,10,1.4,"rgba(255,150,90,.4)",8,60,4)});
 blob(g,[[-150,120],[-150,10],[-90,-70],[0,-90],[90,-70],[150,10],[150,120]],"#ffc02e",9,{in:g=>{dry(g,40,-80,100,190,7,1.4,"rgba(255,255,220,.7)",10,80,3);ink(g,[[-4,-88],[-6,20],[-4,120]],7)}});blob(g,[[-190,118],[0,132],[190,118],[150,150],[0,158],[-150,150]],"#ffc02e",8)}
const sleeve=g=>{blob(g,[[150,40],[250,0],[340,60],[420,220],[560,520],[760,900],[420,980],[250,520],[170,300],[120,170]],VEST,10,{in:g=>{box(g,240,300,400,50,"#f2f2ff",0);dry(g,200,60,460,800,20,1,SHD,11,130,4)}});blob(g,circ(95,14,110,60,85),"#8a6a4a",9,{in:g=>dry(g,40,0,140,120,8,.6,"rgba(255,200,140,.5)",8,50,3)})};
/** exterior: street, mall walls (h), house */
function ext(g,s,t,o){const{z=1,x=800,y=1300,h=1,lit=1,rainA=1,warm=0,cr=0,sw=0,door=0}=o;cam(g,x,y,z,g=>{g.fillStyle="#2a2a6a";g.fillRect(-1500,-2500,4600,2600);g.fillStyle="#2a2440";g.fillRect(-1500,2300,4600,2000);g.fillRect(-1500,-100,1500,4400);g.fillRect(1600,-100,1500,4400);g.drawImage(street,0,0);if(cr)at(g,1350,1500,0,1,g=>crane(g,sw,t));at(g,800,1500,0,1,g=>{walls(g,h,{lit:o.wlit||0});house(g,{lit,t,door})})},o.sy||960);
 if(h>.2)op(g,"multiply",.35*clamp(h),g=>{g.fillStyle=rg(g,540,1100,700,[0,"rgba(255,255,255,0)"],[1,"#3a2a6a"]);g.fillRect(0,0,W,H)});
 if(warm)tint(g,"soft-light","#ffb04a",.45*warm);if(rainA)op(g,"source-over",rainA,g=>rain(g,s,80))}
// ---------- scenes
function sHook(g,s,t,D){const k=R(s,0,D,e=>e);ext(g,s,t,{z:lerp(.78,.9,k),x:800,y:1150,h:1,wlit:1,lit:1,sy:1150});
 const p=pop(s,-.25,.35,1.6);at(g,540,560,-.05+Math.sin(t*2)*.02,.82*p,g=>check(g,"$1,000,000"));if(s>1.25)at(g,600,580,0,1,g=>stampNo(g,R(s,1.25,1.5,eo)));flash(g,s,1.27,.08)}
function sMall(g,s,t,D){const h=R(s,0,D*.8,eo);ext(g,s,t,{z:lerp(.62,.72,R(s,0,D)),x:800,y:1050,h:.15+.85*h,lit:1,cr:1,sw:Math.sin(t*.8),sy:1100});for(let i=0;i<10;i++){const q=(s*1.2+i/10)%1;op(g,"lighter",.3*(1-q),g=>{g.fillStyle="#d8d0f0";g.beginPath();g.arc(300+hash(i,1)*480,1450-q*300,20+q*50,0,7);g.fill()})}
 tag(g,"A MALL",540,520,230,pop(s,.95,.3,2),-.05,"#ffd23a");T(g,"AROUND HER HOUSE",540,660,70,"Bebas","#fff0dc",{lw:12,ink:IK,sp:4,max:800})}
function sSea(g,s,t,D){const cut=2.05;if(s<cut){const k=R(s,0,cut,e=>e);bgimg(g,sea,lerp(1.05,1.16,k),lerp(80,0,k),40);rain(g,s,60);tag(g,"SEATTLE",540,460,190,pop(s,.05),-.04,"#fff0dc");tag(g,"2006",540,640,190,pop(s,.75),-.04,"#ffd23a");if(s<.25)tint(g,"source-over","#08041a",.8*(1-s/.25))}
 else{const u=s-cut;bgimg(g,parlor,1.08+.02*u);g.save();g.translate(520,880);const z=lerp(1.35,1.45,R(u,0,D-cut));g.scale(z,z);edith(g,{look:[.4,.1],eye:.9,mouth:.6,tilt:.03*Math.sin(tw(t)*2),brow:.2});g.restore();at(g,830,1560,-.1,1.1,g=>teacup(g,1,t));
  at(g,830,520,.06,pop(u,.65,.3,2),g=>{blob(g,circ(150,18),"#ffd23a",9);T(g,"84",0,50,170,"Bebas",IK)});T(g,"EDITH MACEFIELD",540,330,74,"Bebas","#fff0dc",{lw:12,ink:IK,sp:5})}}
function sDev(g,s,t,D){const k=R(s,0,D,e=>e);ext(g,s,t,{z:lerp(1.05,1.2,k),x:800,y:1150,h:0,lit:.6,rainA:.4,warm:.6,sy:1080});
 const sw=Math.sin(t*2.2)*.08;at(g,300,560,sw,pop(s,.2,.35),g=>{ink(g,[[0,-200],[0,0]],5);blob(g,[[-180,0],[180,0],[180,180],[-180,180]],"#fff6e6",8,{raw:1});T(g,"WORTH",0,60,50,"Bebas","#3a3a5a",{sp:4});T(g,"$120,000",0,150,90,"Bebas","#1c3a2a")});
 T(g,"1900 FARMHOUSE",660,1640,60,"Bebas","#fff0dc",{lw:10,ink:IK,sp:4})}
function sO750(g,s,t,D){const no=2.55;if(s<no){bgimg(g,parlor,1.12);box(g,-60,1200,1200,800,"#6a3a2a",10,{in:g=>{dry(g,0,1200,1100,90,10,0,RIM,9,120,3);for(let i=0;i<10;i++)blob(g,circ(26,10,80+i*110,1230),"#f6efe6",3)}});
  const sl=R(s,.1,.9,eo);at(g,lerp(1300,560,sl),1050,-.05,.95,g=>check(g,"$750,000"));at(g,lerp(1600,900,sl),1180,-.3,.9,g=>K.handHold(g,{skin:"tan",sleeve:"#2a2a40",cuff:"#f0f0ff"}));
  tag(g,"$750,000",540,560,230,pop(s,1.0,.3,2),-.05,"#ffd23a");T(g,"THE OFFER",540,380,70,"Bebas","#fff0dc",{lw:12,ink:IK,sp:6})}
 else{const u=s-no;bgimg(g,parlor,1.15);g.save();g.translate(540,860);g.scale(1.5,1.5);edith(g,{look:[Math.sin(u*14)*.8,0],eye:.85,mouth:.2,brow:-.2,tilt:Math.sin(u*14)*.06});g.restore();at(g,800,400,0,.7,g=>stampNo(g,R(u,.15,.4,eo)));flash(g,u,.17,.07)}}
function sO1m(g,s,t,D){bgimg(g,wGold,1.1);op(g,"lighter",.12,g=>{for(let i=0;i<14;i++){g.save();g.translate(540,900);g.rotate(i/14*2*PI+t*.12);g.fillStyle="#ffd98a";g.beginPath();g.moveTo(0,0);g.lineTo(-90,-1700);g.lineTo(90,-1700);g.fill();g.restore()}});
 at(g,540,560,-.04,.95*pop(s,.55,.35,1.8),g=>check(g,"$1,000,000"));
 at(g,300,1050,.06,pop(s,1.5,.3,2),g=>{box(g,-190,-200,380,360,"#fff6e6",9);at(g,0,130,0,.42,g=>house(g,{lit:1,t}));T(g,"NEW HOME",0,-140,56,"Bebas","#1a3a5a",{sp:3})});
 at(g,780,1060,-.06,pop(s,2.7,.3,2),g=>{box(g,-190,-200,380,360,"#fff6e6",9);box(g,-40,-110,80,220,"#d6243f",0);box(g,-110,-40,220,80,"#d6243f",0);T(g,"CARE FOR LIFE",0,-140,50,"Bebas","#1a3a5a",{sp:2,max:340})});
 T(g,"THEN THEY OFFER",540,330,70,"Bebas","#fff0dc",{lw:12,ink:IK,sp:6})}
function sNo(g,s,t,D){const a=.95,b=2.45;if(s<a){bgimg(g,wRose,1.1);g.save();shake(g,s,10,.06);g.translate(540,900);g.scale(1.6,1.6);edith(g,{look:[0,0],eye:.8,mouth:.1,brow:-.5,tilt:-.03});g.restore();tag(g,"STILL NO",540,470,230,pop(s,.05,.25,2.2),-.05,"#fff0dc")}
 else if(s<b){const u=s-a;bgimg(g,parlor,1.25,-120,0);box(g,-40,1300,800,120,"#5a3040",9);at(g,330,1010,0,lerp(1.1,1.2,R(u,0,b-a)),g=>frame(g));for(const x of[640,40])at(g,x,1300,0,1,g=>{box(g,-18,-160,36,160,"#fff6e6",5);const f=Math.sin(t*18+x)*5;blob(g,[[-14,-166],[f,-216],[14,-166],[0,-156]],"#ffb02a",3);glow(g,0,-190,140,"#ffcf5a",.5)});tag(g,"MOM",820,620,170,pop(u,.3,.3),.05,"#ffd23a");T(g,"DIED IN THIS HOUSE",770,760,52,"Bebas","#fff0dc",{lw:10,ink:IK,sp:3})}
 else{const u=s-b;bgimg(g,parlor,1.1);box(g,140,1040,800,700,"#7a4a7a",10,{in:g=>dry(g,700,1040,240,700,9,1.57,RIM,10,90,3)});g.save();g.translate(540,820);g.scale(1.15,1.15);edith(g,{look:[0,.2],eye:.85,mouth:.3,brow:.3,tilt:.02*Math.sin(t*2)});g.restore();at(g,820,1260,0,1,g=>teacup(g,1,t));tag(g,"NOT MOVING",540,420,170,pop(u,.15,.25,2),-.05,"#ffd23a")}}
function sWalls(g,s,t,D){const h=R(s,0,D*.9,e=>e);ext(g,s,t,{z:lerp(.8,.86,R(s,0,D)),x:800,y:1150,h:.05+.95*h,lit:1,cr:1,sw:Math.sin(t*.9),rainA:.6,sy:1150});const f=Math.min(5,1+Math.floor(h*5));
 at(g,540,500,-.04,pop(s,.3,.3),g=>{T(g,""+f,0,0,260,"Bebas","#ffd23a",{lw:34,ink:IK,sh:16,shc:IK});T(g,f>1?"STORIES":"STORY",0,110,90,"Bebas","#fff0dc",{lw:14,ink:IK,sp:6})});dust(g,t*24,30,"#e0d8f0",.35)}
function sKnock(g,s,t,D){bgimg(g,wNight,1.1);g.save();shake(g,s,8,.9,.2);shake(g,s,8,1.3,.2);shake(g,s,8,1.7,.2);at(g,540,1700,0,1.9,g=>house(g,{lit:1,t}));g.restore();rain(g,s,60);
 const kn=Math.max(0,Math.sin(clamp(inv(.8,2.0,s))*PI*3))*40;at(g,lerp(900,600,R(s,0,.6,eo))+kn,1230+kn*.6,0,1.0,sleeve);
 for(const a of[.9,1.3,1.7]){const q=s-a;if(q>0&&q<.3)op(g,"source-over",1-q/.3,g=>{for(let i=0;i<6;i++){const an=i/6*2*PI;ink(g,[[540+Math.cos(an)*60,1200+Math.sin(an)*60],[540+Math.cos(an)*(100+q*200),1200+Math.sin(an)*(100+q*200)]],8,{col:"#ffd23a",seed:i})}})}
 tag(g,"KNOCK KNOCK",540,460,150,pop(s,.85,.25),-.05,"#fff0dc")}
function sBarry(g,s,t,D){bgimg(g,wNight,1.1);box(g,180,180,720,1400,"#2a1c3a",10);op(g,"lighter",.5,g=>{g.fillStyle=lg(g,540,200,540,1600,[0,"rgba(255,200,120,.7)"],[1,"rgba(255,150,80,.2)"]);g.fillRect(200,200,680,1380)});
 g.save();g.translate(640,820);g.scale(1.15,1.15);edith(g,{look:[-.4,-.6],eye:1,mouth:s>3.2?.6:.15,brow:.5+.2*Math.sin(s*3),tilt:-.04});g.restore();
 at(g,250,1060+Math.sin(tw(t)*4)*6,.04,1.15,g=>barryBack(g));rain(g,s,40);T(g,"THE MAN IN CHARGE",540,330,66,"Bebas","#fff0dc",{lw:12,ink:IK,sp:5})}
function sCard(g,s,t,D){const a=1.15,b=3.0;if(s<a){bgimg(g,wTeal,1.1);box(g,-60,1100,1200,900,"#6a3a2a",10,{in:g=>dry(g,0,1100,1100,90,10,0,RIM,9,120,3)});const sl=R(s,0,.6,eo);at(g,lerp(900,560,sl),lerp(1300,900,sl),-.06,1.2,g=>card(g));tag(g,"HIS CARD",540,460,170,pop(s,.4,.25),-.05,"#ffd23a")}
 else if(s<b){const u=s-a;bgimg(g,wBlue,1.1);at(g,540,1150,0,1.5,g=>phone(g,u>.5?1:0,t));tag(g,"RING!",800,520,180,pop(u,.6,.2,2.4),.1,"#ffd23a");T(g,"ONE DAY",540,360,70,"Bebas","#fff0dc",{lw:12,ink:IK,sp:6})}
 else{const u=s-b;bgimg(g,wRose,1.1);g.save();g.translate(540,900);g.scale(1.3,1.3);edith(g,{look:[.3,-.2],eye:.95,mouth:.8,brow:.4,tilt:.04*Math.sin(t*3)});g.restore();
  const sn=Math.sin(t*16)*.18;at(g,270,760,-.5,1.4*pop(u,.05,.3),g=>{for(const s_ of[-1,1]){g.save();g.rotate(s_*sn);ink(g,[[0,0],[s_*30,-300]],26,{col:"#c8d0f0"});blob(g,circ(50,12,s_*-46,70),"#d6243f",9);blob(g,circ(22,8,s_*-46,70),"#3a1a3a",0);g.restore()}blob(g,circ(14,8),"#ffd23a",4)});tag(g,"HAIR APPOINTMENT",540,400,120,pop(u,.15,.25),-.03,"#ffd23a")}}
function sDrive(g,s,t,D){const cuts=[0,1.2,2.0,3.85];let i=0;while(i<3&&s>=cuts[i+1])i++;const u=s-cuts[i];
 if(i===0){bgimg(g,street,1.1,-u*300,0);rain(g,s,60);at(g,560,1560,0,1.25,g=>truck(g,t,{inside:g=>at(g,140,-330,0,.22,g=>edith(g,{headOnly:1,look:[.6,0],eye:.9,mouth:.6}))}));E.speed(g,t,"#d8d0f0",.25,14);T(g,"SO HE DRIVES HER",540,420,90,"Bebas","#fff0dc",{lw:14,ink:IK,sp:5})}
 else if(i===1){bgimg(g,wTeal,1.1);at(g,540,950,0,pop(u,0,.3,1.8),g=>{box(g,-260,-260,520,520,"#fff6e6",10);box(g,-60,-190,120,380,"#d6243f",0);box(g,-190,-60,380,120,"#d6243f",0)});tag(g,"DOCTOR",540,480,200,pop(u,.1,.25),-.04,"#ffd23a")}
 else if(i===2){bgimg(g,kitchen,1.1);at(g,540,1150,0,1.2,g=>{box(g,-260,-260,520,260,"#c0402a",9,{in:g=>dry(g,100,-260,160,260,6,1.57,RIM,9,80,3)});blob(g,[[-300,-260],[300,-260],[280,-300],[-280,-300]],"#5a5a72",7,{raw:1});ink(g,[[260,-160],[420,-200]],18,{col:"#2a2a40"});for(let k=0;k<3;k++){const q=(t*.8+k/3)%1;op(g,"source-over",.7*(1-q),g=>ink(g,[[-120+k*120,-320-q*60],[-140+k*120+Math.sin(t*4+k)*20,-420-q*80],[-120+k*120,-520-q*100]],14,{col:"#fff",seed:k}))}});glow(g,540,1250,300,"#ff8a3a",.4);tag(g,"DINNER",540,520,220,pop(u,.05,.25),-.04,"#ffd23a")}
 else{bgimg(g,wBlue,1.1);at(g,540,1300,0,1.1,g=>{blob(g,[[-320,-300],[320,-300],[260,0],[-260,0]],"#d8b070",9,{raw:1,in:g=>{for(let k=0;k<8;k++)ink(g,[[-300,-260+k*34],[300,-260+k*34]],4,{seed:k,col:"rgba(120,80,30,.5)"})}});for(let k=0;k<5;k++){const y=-300-((u*600+k*120)%500);blob(g,[[-220+k*90,-300],[-170+k*90,-300],[-160+k*90,y],[-230+k*90,y+20]],["#ff8ab0","#fff6ee","#9a7ac8","#7ad0b0","#ffd23a"][k],6,{raw:1})}});tag(g,"LAUNDRY",540,520,220,pop(u,.05,.25),-.04,"#ffd23a")}}
function sEdith(g,s,t,D){bgimg(g,parlor,1.2,-260,-60);g.save();g.translate(500,880);g.scale(1.55,1.55);edith(g,{talk:talk(tw(t))*.6,look:[.5,-.1],eye:.85,brow:.35+.25*Math.sin(s*2),tilt:.05*Math.sin(tw(t)*2.5)});g.restore();
 tag(g,"20 YEARS",540,420,200,pop(s,1.4,.3,2),-.05,"#ffd23a");if(s>3)T(g,"...THEY'LL TEAR IT DOWN TOO",540,560,58,"Bebas","#fff0dc",{lw:10,ink:IK,sp:3,max:900});T(g,"HER OWN WORDS",540,1640,56,"Bebas","#fff0dc",{lw:10,ink:IK,sp:6})}
function sDie(g,s,t,D){const a=2.2;if(s<a){ext(g,s,t,{z:.85,x:800,y:1150,h:1,lit:1-R(s,.6,2.0),wlit:1,rainA:.5,sy:1150});tint(g,"multiply","#3a3a8a",.4);tag(g,"JUNE 2008",540,480,200,pop(s,.05,.3),-.04,"#fff0dc")}
 else{const u=s-a;bgimg(g,parlor,1.1);at(g,540,1500,0,1.1,g=>couch(g));at(g,800,1110,0,.75,g=>teacup(g,0,t));at(g,140,1500,0,1,g=>{box(g,-14,-520,28,520,"#3a2a2a",5);blob(g,[[-120,-520],[120,-520],[80,-680],[-80,-680]],"#ffe0a0",7,{raw:1})});glow(g,140,900,300,"#ffcf7a",.6*(1-R(u,1.8,3.2)));tint(g,"multiply","#2a2a6a",.45*R(u,1.5,3.2));
  T(g,"1921 – 2008",540,500,110,"Limelight","#fff0dc",{lw:14,ink:IK,max:800});T(g,"AT HOME",540,640,80,"Bebas","#ffd23a",{lw:12,ink:IK,sp:6});if(u<.3)tint(g,"source-over","#08041a",.8*(1-u/.3))}}
function sWill(g,s,t,D){bgimg(g,wNight,1.08);const k=R(s,.1,1.6,eo);glow(g,540,900,600,"#ffd8a0",.25);at(g,540,lerp(1500,980,k),-.02,lerp(.75,1.15,k),g=>will(g,0));
 at(g,540,1520,0,1,g=>{box(g,-380,-120,760,240,"#e8d8b8",9);blob(g,[[-380,-120],[0,40*(1-k)+20],[380,-120]],"#d8c8a8",7,{raw:1})})}
function sLeft(g,s,t,D){bgimg(g,wNight,1.08);glow(g,540,900,600,"#ffd8a0",.3);const z=lerp(1.0,1.1,R(s,0,D));g.save();g.translate(540,820);g.scale(z,z);will(g,1,R(s,.3,1.0));g.restore();flash(g,s,.05,.08);
 at(g,lerp(1300,560,R(s,.6,1.1,eo)),1700,.05,.72,g=>card(g))}
function sMan(g,s,t,D){const k=R(s,0,D,e=>e);ext(g,s,t,{z:lerp(1.5,1.35,k),x:830,y:1360,h:1,lit:1,wlit:1,rainA:.25,warm:.3,sy:1000});at(g,760,1640,-.05,.9,g=>hardhat(g));at(g,420,1680,.2,.6,g=>key(g));glow(g,420,1680,160,"#ffd23a",.4);
 tag(g,"THE BUILDER",540,440,190,pop(s,.4,.3,2),-.05,"#ffd23a")}
function sFin(g,s,t,D){const k=R(s,0,D,e=>e);ext(g,s,t,{z:lerp(.95,.78,k),x:800,y:1150,h:1,wlit:1,lit:1,rainA:clamp(1-s/1.5)*.6,warm:.8,sy:1150});shafts(g,3,.12);
 at(g,540,520,-.05,.8*pop(s,.1,.3),g=>{check(g,"$1,000,000");if(s>.5){g.lineWidth=22;g.strokeStyle="#d6243f";g.beginPath();g.moveTo(-430,-190);g.lineTo(-430+860*R(s,.5,.8),-190+380*R(s,.5,.8));g.stroke()}});
 at(g,540,1000,0,pop(s,2.15,.35,1.8),g=>{blob(g,Array.from({length:20},(_,i)=>{const a=i/20*2*PI,x=16*Math.pow(Math.sin(a),3),y=-(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a));return[x*11,y*11]}),"#ff5a7a",9,{raw:1});T(g,"A FRIEND",0,250,140,"Bebas","#fff0dc",{lw:20,ink:IK,sp:4})})}
const b4=(k,d=.1)=>M[k][0]-d;
const draw=sequence([["hook",0,sHook],["mall",b4("mall"),sMall],["sea",b4("sea",.25),sSea],["dev",b4("dev"),sDev],["o750",b4("o750"),sO750],["o1m",b4("o1m"),sO1m],["no",b4("no"),sNo],["walls",b4("walls"),sWalls],["knock",b4("knock"),sKnock],["barry",b4("barry",.15),sBarry],["card",b4("card"),sCard],["drive",b4("drive"),sDrive],["edith",b4("edith"),sEdith],["die",b4("die",.3),sDie],["will",b4("will"),sWill],["left",b4("left",.15),sLeft],["man",b4("man"),sMan],["fin",b4("fin",.2),sFin]]);
run(draw,{cover:g=>{ext(g,0,0,{z:.86,x:800,y:1150,h:1,wlit:1,lit:1,rainA:0,warm:.4,sy:1250});at(g,540,620,-.04,.62,g=>check(g,"$1,000,000"));at(g,640,640,0,.8,g=>stampNo(g,1))},
 coverText:g=>{word(g,"SHE SAID NO",540,1380,170,1,-.02,"#fff");word(g,"SO THEY BUILT",540,1520,110,1,-.02,"#fff");word(g,"A MALL AROUND HER",540,1650,120,1,-.03,"#ffd23a")}});
