// ink06 — Ann Lowe: she made the most famous wedding dress in America (New York & Newport, 1953).
import * as E from "./core.mjs"; import * as K from "./cast.mjs"; import * as P from "./props.mjs";
const {W,H,PI,M,run,sequence,wall,paint,bgimg,cam,tint,word,pop,shake,flash,shafts,glow,talk,tw,lerp,inv,eio,eo,ei,back,hash,noise,at,op,T,lg,rg,ink,blob,dry,blurred,texo,sm,pth,IK,mix,rgba,clamp,hatch,rain,dust}=E;
const {ann,annFull,butler,lady,gown,maid,bolt,machine,pipe,calendar,mansion,door,sign,dbox,letter,ledger,paper,church,brideBack,wagon,purse,phone,clock,rose,box,circ,RIM,SHD}=P;
const R=(s,a,b,e=eio)=>e(inv(a,b,s));
const tag=(g,s,x,y,sz,k,rot=-.04,c="#ffd23a",f="Bebas")=>word(g,s,x,y,sz,k,rot,c,f);
const sub=(g,s,y=330)=>T(g,s,540,y,68,"Bebas","#fff0dc",{lw:12,ink:IK,sp:5,max:880});
// ---------- painted places
const wGold=wall("#ffe0a0","#e8903a","#5a1f5a",21),wRose=wall("#ffb0b8","#c84a7a","#3a0f3a",22),wTeal=wall("#7ac8c0","#2a6a88","#0e1a3a",23),wNight=wall("#4a4a8a","#1e1e52","#08061e",24),wPlum=wall("#c890d0","#6a3a9a","#1a0e3a",25),wRed=wall("#ff9a7a","#c02a3a","#2a0618",26);
const studioP=paint(1400,2400,P.studio,1,31);
// Lexington Avenue 1953: brownstones, the Chrysler-style spire up the avenue, streetlamps
const lex=paint(1500,2500,g=>{g.fillStyle=lg(g,0,0,0,1500,[0,"#2a2a7a"],[.5,"#a06ab0"],[.85,"#ff9a7a"],[1,"#ffcf9a"]);g.fillRect(0,0,1500,2500);
 g.fillStyle="#e6e0f0";g.fillRect(690,520,120,900);for(let k=0;k<7;k++){g.beginPath();g.ellipse(750,520-k*44,80-k*11,58-k*6,0,PI,0);g.fill()}g.fillRect(746,160,8,110);
 g.fillStyle="#4a3a80";for(let k=0;k<7;k++)for(let i=-3;i<=3;i++){g.beginPath();g.moveTo(750+i*(18-k*2.4),510-k*44);g.lineTo(750+i*(13-k*2),460-k*44);g.lineTo(756+i*(13-k*2),460-k*44);g.fill()}
 for(let i=0;i<7;i++){const x=i*230-60,h=700+hash(i,3)*400;g.fillStyle=["#4a2a5a","#5a2a4a","#3a2a6a"][i%3];if(x>520&&x<900)continue;g.fillRect(x,1500-h,200,h);g.fillStyle="#ffd98a";for(let r=0;r<h/90-1;r++)for(let q=0;q<3;q++)if(hash(i*40+r*3+q,4)>.35)g.fillRect(x+20+q*60,1520-h+r*90,34,52);g.fillStyle="#2a1a3a";g.fillRect(x,1500-h,200,24)}
 g.fillStyle="#3a3050";g.fillRect(0,1500,1500,1000);g.fillStyle="#5a4a6a";g.fillRect(0,1500,1500,60);g.fillStyle="#2a2440";g.fillRect(0,1700,1500,800);g.fillStyle="rgba(255,200,140,.3)";for(let i=0;i<24;i++)g.fillRect(hash(i,7)*1500,1760+hash(i,8)*600,80+hash(i,9)*200,6);
 for(const x of[160,1340]){g.fillStyle="#1a1428";g.fillRect(x-6,1100,12,420);g.beginPath();g.ellipse(x,1090,26,36,0,0,7);g.fill();g.fillStyle="#ffe6a0";g.beginPath();g.ellipse(x,1094,16,24,0,0,7);g.fill()}},1,32);
// Newport: the bay, green lawn, the mansion's hill
const bay=paint(1600,2400,g=>{g.fillStyle=lg(g,0,0,0,1300,[0,"#4a6ac0"],[.6,"#b08ad0"],[1,"#ffd0a0"]);g.fillRect(0,0,1600,2400);g.fillStyle="#2a6a9a";g.fillRect(0,1150,1600,300);g.fillStyle="rgba(255,240,210,.5)";for(let i=0;i<30;i++)g.fillRect(hash(i,2)*1600,1170+hash(i,3)*260,40+hash(i,4)*120,5);
 g.fillStyle="#5aa060";g.beginPath();g.moveTo(0,1500);g.quadraticCurveTo(800,1180,1600,1460);g.lineTo(1600,2400);g.lineTo(0,2400);g.fill();g.fillStyle="#3a8050";g.fillRect(0,1800,1600,600);
 g.fillStyle="#c8b090";g.beginPath();g.moveTo(-100,2150);g.quadraticCurveTo(800,1880,1700,2050);g.lineTo(1700,2150);g.quadraticCurveTo(800,1990,-100,2260);g.fill()},1,33);
const sk="#a8623f";
const billP=g=>blob(g,[[-90,-44],[90,-44],[90,44],[-90,44]],"#9ad08a",5,{raw:1,in:g=>{blob(g,circ(22,10),"#c8e8b0",3);T(g,"$",0,14,40,"Abril","#2a5a3a")}});
// ---------- scenes
function sHook(g,s,t,D){const k=R(s,0,D,e=>e);bgimg(g,wGold,1.05+.05*k);op(g,"lighter",.14,g=>{for(let i=0;i<12;i++){g.save();g.translate(540,820);g.rotate(i/12*2*PI+t*.15);g.fillStyle="#ffe6b0";g.beginPath();g.moveTo(0,0);g.lineTo(-80,-1700);g.lineTo(80,-1700);g.fill();g.restore()}});
 glow(g,540,1000,700,"#fff0c0",.45);at(g,540,1790,Math.sin(t*1.6)*.015,lerp(.9,1.0,k),g=>gown(g,{sw:Math.sin(t*2.2)}));dust(g,t*24,40,"#fff2c8",.6);
 tag(g,"THE MOST FAMOUS",540,420,120,pop(s,.55,.3),-.04,"#fff0dc");tag(g,"WEDDING DRESS",540,560,150,pop(s,1.35,.3,2),-.04,"#ffd23a")}
function sDoor(g,s,t,D){const k=R(s,0,D,e=>e);bgimg(g,wTeal,1.1);at(g,540,1740,0,lerp(.95,1.02,k),g=>door(g,0));
 at(g,540,1700,0,.62,g=>annFull(g,{L:[-30,120,40,250],R:[30,120,-40,250],hold:g=>at(g,-70,-10,0,.6,g=>dbox(g)),look:[-.6,-.3]}));
 const sp=pop(s,.6,.35,2);if(sp>0)at(g,lerp(1300,760,clamp(sp)),1020,Math.sin(t*3)*.06,.9,g=>sign(g));
 tag(g,"THE BACK DOOR?",540,500,170,pop(s,1.5,.3,2),-.04,"#ffd23a")}
function sNyc(g,s,t,D){const cut=2.7;if(s<cut){const k=R(s,0,cut,e=>e);const z=lerp(1.0,1.15,k)+R(s,cut-.6,cut,ei)*1.6;bgimg(g,lex,z,0,lerp(60,0,k)*z);
  const cx=lerp(-300,1400,R(s,0,cut,e=>e));at(g,cx,1640,0,1,g=>{blob(g,[[-260,-60],[-250,-200],[-170,-280],[150,-280],[220,-200],[300,-180],[300,-60]],"#ffc52e",8,{raw:1,in:g=>{for(let i=0;i<8;i++)box(g,-250+i*60,-150,30,30,i%2?"#1a1428":"#ffc52e",0);dry(g,-260,-280,560,90,8,0,RIM,8,100,3)}});box(g,-150,-260,120,80,"#a8c8e8",5);box(g,0,-260,120,80,"#a8c8e8",5);for(const x of[-170,200])at(g,x,-50,t*18,1,g=>{blob(g,circ(54,14),"#1a1428",7);blob(g,circ(24,8),"#c8c8e0",4)})});
  tag(g,"NEW YORK",540,430,190,pop(s,.1,.3),-.04,"#fff0dc");tag(g,"1953",540,600,170,pop(s,.75,.3),-.04,"#ffd23a");if(s<.2)tint(g,"source-over","#08041a",.7*(1-s/.2))}
 else{const u=s-cut,k=R(u,0,D-cut,e=>e);bgimg(g,studioP,1.12+.03*k,-80,0);at(g,180,1720,0,.9,g=>gown(g,{sw:Math.sin(t*2)*.5}));at(g,1000,1760,0,.7,g=>maid(g));g.save();g.translate(560,880);g.scale(1.25,1.25);ann(g,{look:[-.3,0],eye:.95,mouth:.5,tilt:.03*Math.sin(tw(t)*2),brow:.15});g.restore();
  T(g,"ANN LOWE",540,340,96,"Bebas","#fff0dc",{lw:14,ink:IK,sp:8});T(g,"DRESSMAKER · LEXINGTON AVE",540,420,46,"Bebas","#ffd23a",{lw:9,ink:IK,sp:3});if(u<.18)tint(g,"screen","#fff0d8",.6*(1-u/.18))}}
function sSecret(g,s,t,D){const cut=1.95;if(s<cut){bgimg(g,wRose,1.1);for(let i=0;i<3;i++)at(g,200+i*340,1800,0,.6,g=>gown(g,{c:["#c8e0ff","#ffe0a0","#e0c8ff"][i],sw:Math.sin(t*2+i)*.6}));
  g.save();g.translate(540,860);g.scale(1.2,1.2);lady(g,{look:[.4,0],eye:.7,mouth:.7,brow:.3,tilt:-.04});g.restore();
  const sl=R(s,.1,.5,eo);at(g,560,lerp(1500,1135,sl),0,1,g=>{blob(g,[[-40,600],[-70,150],[90,140],[160,600]],"#2a1a3a",8);blob(g,circ(58,12,10,110,66),"#f6b79a",7);E.finger(g,[[0,70],[-6,-10],[-14,-100]],32,"#f6b79a","#c07a7a",{nail:1})});
  tag(g,"SHHH...",300,480,150,pop(s,.45,.3),-.1,"#fff0dc")}
 else{const u=s-cut;bgimg(g,wGold,1.1);const sw=Math.sin(u*5)*.25*Math.exp(-u*1.3);at(g,540,620,sw,1,g=>{ink(g,[[0,-300],[0,0]],6);blob(g,[[-260,0],[200,0],[300,170],[200,340],[-260,340]],"#fff6e6",9,{raw:1,in:g=>dry(g,100,0,200,340,8,1.57,RIM,9,80,3)});blob(g,circ(24,10,220,170),"#5a3a2a",5);T(g,"PRICE",-40,110,64,"Bebas","#5a3a5a",{sp:5});T(g,"A BARGAIN",-30,250,104,"Bebas","#d6243f")});
  at(g,540,1170,0,1,g=>{for(let i=0;i<5;i++)at(g,(i-2)*170,0,(i-2)*.1,1,g=>rose(g,70,["#fbf1dc","#f6a8b8","#fbf1dc","#ffd0a0","#fbf1dc"][i],i))});dust(g,t*24,24,"#fff2c8",.4)}}
function sOrder(g,s,t,D){const c1=2.45,c2=4.4;if(s<c1){bgimg(g,wPlum,1.1);const fl=R(s,0,.6,eo);at(g,lerp(1400,540,fl),lerp(1300,960,fl),lerp(.6,-.05,fl),1.1,g=>letter(g,R(s,.9,1.6,eo)));flash(g,s,.9,.1);tag(g,"THE ORDER OF HER LIFE",540,430,110,pop(s,.2,.3),-.04,"#ffd23a")}
 else if(s<c2){const u=s-c1;bgimg(g,studioP,1.2,-40,40);glow(g,540,900,700,"#ffe0a0",.4);g.save();g.translate(540,860);g.scale(1.45,1.45);ann(g,{look:[0,-.2],eye:1.12,mouth:.9,brow:.75,tilt:.04*Math.sin(tw(t)*3)});g.restore();tag(g,"NEWPORT",540,420,190,pop(u,.3,.3,2),-.04,"#ffd23a");sub(g,"A SENATOR'S WEDDING",560)}
 else{const u=s-c2;bgimg(g,wRose,1.1);for(let i=0;i<5;i++){const x=110+i*215,p=pop(u,.05+i*.12,.3,1.8);if(i!==2)at(g,x,1720,0,.72*p,g=>maid(g,{sw:Math.sin(t*2+i)*.6}))}at(g,540,1760,0,.78*pop(u,.35,.3,1.8),g=>gown(g,{sw:Math.sin(t*2)*.4}));tag(g,"15 GOWNS",540,460,210,pop(u,.6,.3,2),-.05,"#ffd23a");sub(g,"THE BRIDE + HER WHOLE PARTY",620)}}
function sSilk(g,s,t,D){const cut=2.0;if(s<cut){bgimg(g,wGold,1.12);const u=R(s,0,1.6,eo);at(g,150,1150,0,1,g=>bolt(g,u,900));const n=Math.round(50*u);at(g,540,560,-.04,pop(s,.1,.3),g=>{T(g,""+n,0,0,300,"Bebas","#ffd23a",{lw:40,ink:IK,sh:18,shc:IK});T(g,"YARDS OF SILK",0,110,90,"Bebas","#fff0dc",{lw:14,ink:IK,sp:6})})}
 else{const u=s-cut;bgimg(g,wTeal,1.1);at(g,540,1550,0,1.2,g=>machine(g,Math.abs(Math.sin(t*20))));const wk=Math.min(8,1+Math.floor(R(u,0,1.5,e=>e)*8));at(g,540,620,-.03,1,g=>calendar(g,wk,"WEEK"));tag(g,"8 WEEKS",540,1050,170,pop(u,1.4,.3),-.04,"#ffd23a")}}
function sPipe(g,s,t,D){const b=2.38;bgimg(g,studioP,1.1);tint(g,"multiply","#2a2a7a",.55);for(let i=0;i<3;i++)at(g,230+i*300,1760,0,.62,g=>i===1?gown(g):maid(g));
 if(s<b){at(g,820,880,.04,.62*pop(s,.2,.3),g=>calendar(g,10,"DAYS LEFT"));at(g,540,520,0,1,g=>pipe(g,0,t));tag(g,"10 DAYS TO GO",400,720,120,pop(s,.45,.3),-.04,"#fff0dc")}
 else{const u=s-b;g.save();shake(g,u,26,0,.4);at(g,540,520,0,1.25,g=>pipe(g,R(u,0,.25,eo),t));g.restore();flash(g,u,0,.08,"#cfe8ff",.7);rain(g,u,70,2400);tag(g,"BURST!",540,1050,240,pop(u,0,.25,2.4),.06,"#8fd0ff")}}
function sRuin(g,s,t,D){const cut=1.75,lv=R(s,0,cut,eo);if(s<cut){bgimg(g,studioP,1.1);tint(g,"multiply","#2a3a7a",.55);for(let i=0;i<4;i++)at(g,160+i*250,1760,0,.56,g=>i===1?gown(g,{wet:lv,t}):maid(g,{wet:lv,sw:Math.sin(t+i)*.2}));
  op(g,"source-over",.55,g=>{g.fillStyle="#4a7ab0";const y=1900-lv*320;g.beginPath();g.moveTo(0,y);for(let x=0;x<=1080;x+=60)g.lineTo(x,y+Math.sin(x*.02+t*4)*14);g.lineTo(1080,1920);g.lineTo(0,1920);g.fill()});rain(g,s,40);
  at(g,540,520,-.04,pop(s,.05,.3),g=>{T(g,"10",0,0,300,"Bebas","#8fd0ff",{lw:40,ink:IK,sh:18,shc:IK});T(g,"DRESSES SOAKED",0,110,90,"Bebas","#fff0dc",{lw:14,ink:IK,sp:6})})}
 else{const u=s-cut;bgimg(g,wNight,1.1);at(g,540,1840,0,lerp(1.1,1.2,R(u,0,D-cut)),g=>gown(g,{wet:1,t}));tag(g,"THE BRIDE'S TOO",540,420,150,pop(u,.6,.3),-.04,"#8fd0ff")}}
function sTell(g,s,t,D){bgimg(g,studioP,1.25,-60,40);tint(g,"multiply","#3a2a7a",.4);g.save();g.translate(560,840);g.scale(1.5,1.5);ann(g,{look:[-.8,.5],eye:.8,mouth:-.2,brow:-.4,tilt:-.03});g.restore();
 at(g,250,1640,0,.9,g=>phone(g,Math.max(0,Math.sin(clamp(inv(.2,1.2,s))*PI))*.35));tag(g,"SHE TELLS NO ONE",540,420,140,pop(s,.25,.3),-.04,"#fff0dc")}
function sSew(g,s,t,D){const c=[0,1.55,3.05,4.6];let i=0;while(i<3&&s>=c[i+1])i++;const u=s-c[i];
 if(i===0){bgimg(g,wGold,1.1);at(g,540,1350,0,1.4,g=>purse(g));for(let k=0;k<7;k++){const q=R(u,.1+k*.08,.9+k*.08);if(q>0)at(g,540+(hash(k,1)-.5)*700*q,1150-q*520+q*q*200,q*4+k,1.1,billP)}tag(g,"HER OWN MONEY",540,460,150,pop(u,.1,.3),-.04,"#ffd23a")}
 else if(i===1){bgimg(g,wPlum,1.1);at(g,80,1000,0,1.05,g=>bolt(g,R(u,0,1.2,eo),1100));at(g,80,1350,0,.8,g=>bolt(g,R(u,.2,1.3,eo),1300));tag(g,"NEW SILK",540,520,210,pop(u,.1,.3),-.04,"#fff0dc")}
 else if(i===2){bgimg(g,studioP,1.15);const SW=[{skin:"brown",coat:"#3a5a8a",hair:{k:"bun",c:"#1e1218"}},{skin:"tan",coat:"#8a3a5a",hair:{k:"bun",c:"#3a2018"}},{skin:"dark",coat:"#3a7a5a",hair:{k:"bob",c:"#140a10"}}];for(let k=0;k<3;k++){const x=190+k*350,y=1420+(k%2)*90,n=Math.abs(Math.sin(t*22+k));at(g,x,y,0,.5,g=>K.figure(g,{...SW[k],fem:1,face:"soft",wear:"dress",skirt:1,L:[-20,150,60,300+n*14],R:[20,150,-60,300-n*14],look:[0,.8],eye:.7}));at(g,x,y+60,0,.6,g=>machine(g,n))}E.speed(g,t,"#fff0dc",.25,16);tag(g,"MORE HANDS",540,460,190,pop(u,.05,.3),-.04,"#ffd23a")}
 else{bgimg(g,wRed,1.1);const d=Math.max(1,10-Math.floor(R(u,0,1.4,e=>e)*9));at(g,330,900,0,1,g=>calendar(g,d,"DAYS LEFT"));at(g,800,900,0,.85,g=>clock(g,t,3));tag(g,"IN 10 DAYS",540,470,190,pop(u,.7,.3),-.04,"#ffd23a")}}
function sMansion(g,s,t,D){const k=R(s,0,D,e=>e);bgimg(g,bay,1.05+.05*k);at(g,lerp(600,540,k),1400,0,.62,g=>mansion(g,{lit:.7}));at(g,lerp(-200,700,k),1760,0,.55,g=>wagon(g,t));tag(g,"NEWPORT, R.I.",540,430,170,pop(s,.15,.3),-.04,"#fff0dc");sub(g,"THE BRIDE'S FAMILY HOME",580)}
function sButler(g,s,t,D){bgimg(g,wTeal,1.15);at(g,540,1900,0,.95,g=>door(g,0));g.save();g.translate(520,880);g.scale(1.45,1.45);butler(g,{talk:talk(tw(t))*.35,look:[.6,.3],eye:.6,brow:-.6,tilt:-.05});g.restore();
 const sp=pop(s,1.3,.3,2);if(sp>0)at(g,780,1660,Math.sin(t*3)*.05,.8*sp,g=>sign(g))}
function sAnn(g,s,t,D){const k=R(s,0,D,e=>e);bgimg(g,wGold,1.1);glow(g,540,880,800,"#ffd8a0",.25+.3*k);shafts(g,3,.08+.08*k);g.save();g.translate(540,880);g.scale(lerp(1.45,1.6,k),lerp(1.45,1.6,k));ann(g,{talk:talk(tw(t))*.6,look:[-.2,0],eye:.9,brow:-.25+.3*k,tilt:.02*Math.sin(tw(t)*2)});g.restore();
 at(g,540,1750,0,1.25,g=>{dbox(g,"#fbf1dc");at(g,-120,-250,0,1,g=>rose(g,44,"#f6a8b8",2))})}
function sDoes(g,s,t,D){bgimg(g,wTeal,1.1);const o=R(s,0,.7,eo);at(g,540,1760,0,lerp(.95,1.06,R(s,0,D)),g=>door(g,o));glow(g,540,1100,700,"#ffe0a0",.5*o);
 at(g,540,1740,0,lerp(.75,.6,R(s,.3,D)),g=>annFull(g,{walk:tw(t)*1.4,L:[-30,120,40,250],R:[30,120,-40,250],hold:g=>at(g,-70,-10,0,.6,g=>dbox(g)),look:[0,-.4],brow:-.2}));
 tag(g,"FRONT DOOR",540,420,190,pop(s,.4,.3,2),-.04,"#ffd23a")}
function sWed(g,s,t,D){bgimg(g,wPlum,1.1);at(g,540,1600,0,lerp(.82,.9,R(s,0,D)),g=>church(g));const sw=Math.sin(t*6)*.3;at(g,540,560,sw,.6,g=>{blob(g,[[-90,0],[-80,-120],[0,-170],[80,-120],[90,0]],"#e0b040",7);blob(g,circ(20,8,0,10),"#c08a20",4)});
 for(let i=0;i<26;i++){const y=((hash(i,1)*2000+s*260)%2000)-60,x=hash(i,2)*1080+Math.sin(s*2+i)*40;at(g,x,y,s*2+i,.5,g=>blob(g,[[-20,-10],[0,-24],[20,-10],[0,20]],["#ffd0e0","#fff6ee","#ffb0c8"][i%3],3))}
 tag(g,"SEPT 12, 1953",540,420,150,pop(s,.15,.3),-.04,"#fff0dc")}
function sHope(g,s,t,D){const k=R(s,0,D,e=>e);bgimg(g,wNight,1.08);glow(g,540,900,600,"#ffe0a0",.25);at(g,540,960,-.02,lerp(1.0,1.12,k),g=>ledger(g,R(s,.5,1.4),0));at(g,880,1470,-.6,.8,g=>{ink(g,[[0,0],[0,-300]],22,{col:"#e0b040"});blob(g,[[-11,0],[11,0],[0,40]],"#2a1a2a",3,{raw:1})})}
function sLost(g,s,t,D){bgimg(g,wRed,1.08);g.save();shake(g,s,22,.75,.35);at(g,540,960,-.02,1.12,g=>ledger(g,1,R(s,.15,1.1)));g.restore();flash(g,s,.78,.08,"#ffd0d0",.5);
 for(let i=0;i<10;i++){const q=R(s,1.2+i*.06,2.2+i*.06,ei);if(q>0)at(g,300+hash(i,1)*480,1500+q*700,q*6,1,g=>K.coinX(g,40,"$",q*8))}}
function sPaper(g,s,t,D){bgimg(g,wPlum,1.08);const fl=R(s,0,.5,eo);at(g,540,lerp(1900,980,fl),lerp(.4,-.03,fl),lerp(.6,1.02,fl)+.03*R(s,.5,D),g=>paper(g,R(s,.9,D)));tag(g,"NO NAME",540,1240,170,pop(s,1.3,.3,2),-.04,"#ffd23a")}
function sReveal(g,s,t,D){const k=R(s,0,D,e=>e);bgimg(g,wGold,1.1);shafts(g,3,.16);glow(g,540,900,800,"#fff0c0",.4);at(g,540,1900,0,lerp(.78,.86,k),g=>brideBack(g,{sw:Math.sin(t*1.6)}));
 at(g,540,400,-.03,pop(s,.55,.35,1.6),g=>{T(g,"JACQUELINE",0,0,130,"Limelight","#fff6e6",{lw:20,ink:IK,max:900});T(g,"KENNEDY",0,160,170,"Limelight","#ffd23a",{lw:24,ink:IK,max:880})})}
function sFin(g,s,t,D){const c=1.9;if(s<c){bgimg(g,wTeal,1.1);at(g,540,1760,0,1,g=>door(g,1));glow(g,540,1000,700,"#ffe0a0",.55);at(g,330,1800,0,.8,g=>annFull(g,{L:[-30,120,40,250],R:[60,80,160,40],look:[.5,-.3],brow:.2,mouth:.6}));at(g,790,1800,0,.68,g=>gown(g,{sw:Math.sin(t*2)*.5}));tag(g,"ANN LOWE",540,420,200,pop(s,.2,.3,2),-.04,"#ffd23a");sub(g,"1898 – 1981",580)}
 else{const u=s-c;sHook(g,1.4+u*.6,t,3.25);if(u<.2)tint(g,"screen","#fff0d8",.6*(1-u/.2))}}
const b4=(k,d=.12)=>M[k][0]-d;
const draw=sequence([["hook",0,sHook],["door",b4("door"),sDoor],["nyc",b4("nyc"),sNyc],["secret",b4("secret"),sSecret],["order",b4("order"),sOrder],["silk",b4("silk"),sSilk],["pipe",b4("pipe"),sPipe],["ruin",b4("ruin"),sRuin],["tell",b4("tell"),sTell],["sew",b4("sew"),sSew],["mansion",b4("mansion"),sMansion],["butler",b4("butler"),sButler],["ann",b4("ann"),sAnn],["does",b4("does"),sDoes],["wed",b4("wed"),sWed],["hope",b4("hope"),sHope],["lost",b4("lost",.05),sLost],["paper",b4("paper"),sPaper],["reveal",b4("reveal"),sReveal],["fin",b4("fin"),sFin]]);
run(draw,{cover:g=>{bgimg(g,wGold,1.1);shafts(g,3,.12);glow(g,700,1000,700,"#fff0c0",.4);at(g,770,1760,0,.85,g=>gown(g));g.save();g.translate(330,820);g.scale(1.05,1.05);ann(g,{look:[.6,-.1],eye:.95,mouth:.6,brow:.2});g.restore()},
 coverText:g=>{word(g,"SHE MADE THIS DRESS",540,1330,120,1,-.02,"#fff");word(g,"THEY SENT HER",540,1480,120,1,-.02,"#fff");word(g,"TO THE BACK DOOR",540,1630,140,1,-.03,"#ffd23a")}});
