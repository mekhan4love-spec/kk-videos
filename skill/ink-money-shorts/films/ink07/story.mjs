// ink07 — Babe Ruth's 1930 holdout: his boss offered him the President's pay, and he said no (New York, Jan 1930 → St. Petersburg, Fla., March 1930).
import * as E from "./core.mjs"; import * as K from "./cast.mjs"; import * as P from "./props.mjs";
const {W,H,PI,M,run,sequence,wall,paint,bgimg,cam,tint,word,pop,shake,flash,shafts,glow,talk,tw,lerp,inv,eio,eo,ei,back,hash,noise,at,op,T,lg,rg,ink,blob,dry,blurred,texo,sm,pth,IK,mix,rgba,clamp,hatch,rain,dust,snow}=E;
const {ruth,ruthFull,ruthUni,rupp,ruppFull,claireFull,writer,REP,cigar,contract,pen,barrel,paper,card,tag,ball,bat,palm,train,typewriter,clock,camera,booth,odoor,envelope,box,circ,RIM,SHD}=P;
const R=(s,a,b,e=eio)=>e(inv(a,b,s));
const big=(g,s,x,y,sz,k,rot=-.04,c="#ffd23a",f="Bebas")=>word(g,s,x,y,sz,k,rot,c,f);
const sub=(g,s,y=330,c="#fff0dc")=>T(g,s,540,y,68,"Bebas",c,{lw:12,ink:IK,sp:5,max:880});
// ---------- painted places (built once)
const wGold=wall("#ffe0a0","#e8903a","#5a1f5a",71),wIce=wall("#c8e0ff","#5a7ac0","#1a1a4a",72),wRed=wall("#ff9a7a","#c02a3a","#2a0618",73),wPlum=wall("#c890d0","#6a3a9a","#1a0e3a",74),wSun=wall("#fff0b0","#ff9a4a","#8a2a5a",75);
// New York street, January 1930: snowy brownstones, elevated railway, lamps
const nyc=paint(1500,2500,g=>{g.fillStyle=lg(g,0,0,0,1500,[0,"#2a2a6a"],[.55,"#7a6ab0"],[1,"#d0b8d8"]);g.fillRect(0,0,1500,2500);
 for(let i=0;i<8;i++){const x=i*200-50,h=800+hash(i,3)*450;g.fillStyle=["#5a2a3a","#4a2a4a","#6a3030"][i%3];g.fillRect(x,1550-h,190,h);g.fillStyle="#f6f0ff";g.fillRect(x-4,1550-h-14,198,22);
  for(let r=0;r<h/110-1;r++)for(let q=0;q<3;q++){g.fillStyle=hash(i*40+r*3+q,4)>.4?"#ffd98a":"#2a2040";g.fillRect(x+22+q*58,1580-h+r*110,34,60);g.fillStyle="#f0f0ff";g.fillRect(x+18+q*58,1576-h+r*110+60,42,8)}}
 g.fillStyle="#2a2238";g.fillRect(0,900,1500,70);for(let i=0;i<16;i++)g.fillRect(i*100,970,14,580);g.strokeStyle="#2a2238";g.lineWidth=8;for(let i=0;i<15;i++){g.beginPath();g.moveTo(i*100,900);g.lineTo(i*100+100,970);g.moveTo(i*100+100,900);g.lineTo(i*100,970);g.stroke()}
 g.fillStyle="#e8ecff";g.fillRect(0,1550,1500,950);g.fillStyle="#b8c0e0";g.fillRect(0,1720,1500,40);g.fillStyle="#8a90b8";for(let i=0;i<30;i++)g.fillRect(hash(i,7)*1500,1800+hash(i,8)*600,60+hash(i,9)*200,6);
 for(const x of[160,1340]){g.fillStyle="#1a1428";g.fillRect(x-6,1150,12,420);g.beginPath();g.ellipse(x,1140,26,36,0,0,7);g.fill();g.fillStyle="#ffe6a0";g.beginPath();g.ellipse(x,1144,16,24,0,0,7);g.fill()}},1,81);
// brick wall for the bread line
const brick=paint(1400,2400,g=>{g.fillStyle="#7a3a3a";g.fillRect(0,0,1400,2400);for(let r=0;r<60;r++)for(let i=0;i<20;i++){g.fillStyle=["#8a4040","#6a3030","#9a4a3a"][(i+r)%3];g.fillRect(i*80+(r%2)*40,r*30,74,26)}
 g.fillStyle="#d8d8f0";g.fillRect(0,1700,1400,700);g.fillStyle="rgba(255,255,255,.7)";for(let i=0;i<40;i++)g.fillRect(hash(i,2)*1400,hash(i,3)*1600,30,6)},1,82);
// Ruppert's brewery on the Upper East Side, snow, smokestack
const brew=paint(1500,2500,g=>{g.fillStyle=lg(g,0,0,0,1400,[0,"#1e2058"],[.6,"#5a4a90"],[1,"#c0a0c8"]);g.fillRect(0,0,1500,2500);
 g.fillStyle="#6a2a2a";g.fillRect(1080,300,130,900);for(let i=0;i<30;i++){g.fillStyle="#5a2222";g.fillRect(1080,300+i*30,130,4)}
 g.fillStyle="#8a3a30";g.fillRect(150,600,1200,1000);g.fillStyle="#7a3028";for(let r=0;r<33;r++)for(let i=0;i<30;i++)if(hash(i*33+r,5)>.6)g.fillRect(150+i*40+(r%2)*20,600+r*30,36,4);
 g.fillStyle="#6a2a24";g.beginPath();g.moveTo(130,620);g.lineTo(750,420);g.lineTo(1370,620);g.fill();
 for(let r=0;r<3;r++)for(let i=0;i<6;i++){g.fillStyle="#f6f0ff";g.beginPath();g.arc(300+i*180,800+r*260,62,PI,0);g.fill();g.fillStyle=(r===1&&i===2)?"#ffc860":hash(i+r*7,2)>.35?"#ffd98a":"#2a1a2a";g.fillRect(244+i*180,800+r*260,112,150);g.beginPath();g.arc(300+i*180,800+r*260,56,PI,0);g.fill()}
 g.fillStyle="#f6f0ff";g.fillRect(130,600,1240,24);
 g.fillStyle="#e8ecff";g.fillRect(0,1600,1500,900);g.fillStyle="#b8c0e0";for(let i=0;i<20;i++)g.fillRect(hash(i,7)*1500,1680+hash(i,8)*700,60+hash(i,9)*200,6)},1,83);
// brewery office: dark wood panels, copper kettle, snowy window
const office=paint(1400,2400,g=>{g.fillStyle="#5a2a1c";g.fillRect(0,0,1400,2400);for(let i=0;i<10;i++){g.fillStyle=i%2?"#6a3420":"#4e2416";g.fillRect(i*140,0,140,1700);g.fillStyle="#3a180e";g.fillRect(i*140+8,200,124,600);g.fillRect(i*140+8,900,124,600)}
 g.fillStyle="#f0e6d0";g.fillRect(820,260,440,640);g.fillStyle=lg(g,0,280,0,880,[0,"#3a3a7a"],[1,"#b8a8d8"]);g.fillRect(845,285,390,590);g.fillStyle="#fff";for(let i=0;i<40;i++){g.beginPath();g.arc(850+hash(i,3)*380,290+hash(i,4)*580,4+hash(i,5)*6,0,7);g.fill()}g.fillStyle="#4a3a6a";for(let i=0;i<5;i++){const h=150+hash(i,6)*200;g.fillRect(850+i*78,875-h,70,h)}g.fillStyle="#f0e6d0";g.fillRect(1030,260,22,640);g.fillRect(820,570,440,20);
 g.fillStyle="#c87a3a";g.beginPath();g.ellipse(250,620,190,230,0,0,7);g.fill();g.fillStyle="#e8a060";g.beginPath();g.ellipse(200,560,60,140,0,0,7);g.fill();g.fillStyle="#8a4a22";g.fillRect(140,380,220,30);
 g.fillStyle="#3a1a10";g.fillRect(0,1700,1400,700);g.fillStyle="#2a120a";for(let i=0;i<14;i++)g.fillRect(0,1700+i*50,1400,6)},1,84);
// White House at dusk, snow on the lawn
const whouse=paint(1500,2400,g=>{g.fillStyle=lg(g,0,0,0,1400,[0,"#2a2a6a"],[.6,"#a07ab8"],[1,"#ffc8a0"]);g.fillRect(0,0,1500,2400);
 g.fillStyle="#f4f0f8";g.fillRect(250,820,1000,520);g.fillStyle="#e4e0ee";g.fillRect(540,700,420,640);g.beginPath();g.moveTo(520,710);g.lineTo(750,600);g.lineTo(980,710);g.fill();
 g.fillStyle="#fff";for(let i=0;i<6;i++)g.fillRect(570+i*70,740,26,600);g.fillStyle="#ffd98a";for(let r=0;r<2;r++)for(let i=0;i<8;i++)if(i<3||i>4)g.fillRect(290+i*125,880+r*220,56,110);
 g.fillStyle="#d8d0e8";g.fillRect(250,800,1000,24);g.fillStyle="#b8b0c8";g.fillRect(250,1330,1000,30);
 g.fillStyle="#e8ecff";g.fillRect(0,1360,1500,1040);g.fillStyle="#9aa0c8";g.beginPath();g.moveTo(560,2400);g.lineTo(700,1360);g.lineTo(800,1360);g.lineTo(940,2400);g.fill();
 g.fillStyle="#2a3a5a";for(const x of[100,1400]){g.beginPath();g.moveTo(x,1400);g.lineTo(x-120,1400);g.lineTo(x,900);g.lineTo(x+120,1400);g.fill()}},1,85);
// St. Petersburg spring training field
const field=paint(1600,2400,g=>{g.fillStyle=lg(g,0,0,0,1300,[0,"#2aa0d0"],[.7,"#9ae0e0"],[1,"#fff0c0"]);g.fillRect(0,0,1600,2400);g.fillStyle="#fff2b0";g.beginPath();g.arc(1200,420,140,0,7);g.fill();
 g.fillStyle="#f6f0e6";for(let i=0;i<5;i++){g.beginPath();g.ellipse(200+i*330,300+hash(i,3)*200,140,40,0,0,7);g.fill()}
 g.fillStyle="#7a5a3a";g.fillRect(0,1050,1600,220);g.fillStyle="#9a7048";for(let r=0;r<5;r++)g.fillRect(0,1060+r*42,1600,10);g.fillStyle="#f6f0e6";g.fillRect(0,1020,1600,40);for(let i=0;i<60;i++){g.fillStyle=["#d6243f","#2a5aa8","#ffd23a","#f6e6d2"][i%4];g.beginPath();g.arc(hash(i,4)*1600,1100+hash(i,5)*150,14,0,7);g.fill()}
 g.fillStyle="#3aa050";g.fillRect(0,1270,1600,1130);g.fillStyle="#48b05c";for(let i=0;i<14;i++)g.fillRect(0,1290+i*80,1600,36);
 g.fillStyle="#d89a5a";g.beginPath();g.moveTo(200,2400);g.lineTo(800,1600);g.lineTo(1400,2400);g.fill();g.fillStyle="#fff";g.fillRect(780,1980,60,40)},1,86);
// Princess Martha Hotel, St. Petersburg
const hotel=paint(1500,2500,g=>{g.fillStyle=lg(g,0,0,0,1400,[0,"#2a8ac8"],[.8,"#a8e0e8"],[1,"#ffe0b0"]);g.fillRect(0,0,1500,2500);
 g.fillStyle="#b8603a";g.fillRect(250,300,1000,1350);g.fillStyle="#a04e2e";for(let r=0;r<45;r++)for(let i=0;i<26;i++)if(hash(i*45+r,5)>.65)g.fillRect(250+i*40+(r%2)*20,300+r*30,36,4);
 g.fillStyle="#f6eadc";g.fillRect(230,280,1040,40);g.fillRect(230,1180,1040,30);for(let r=0;r<7;r++)for(let i=0;i<7;i++){g.fillStyle="#f6eadc";g.fillRect(300+i*135,360+r*115,78,90);g.fillStyle=hash(i+r*9,3)>.45?"#ffd98a":"#3a4a6a";g.fillRect(308+i*135,368+r*115,62,74)}
 for(let i=0;i<5;i++){g.fillStyle="#f6eadc";g.beginPath();g.arc(370+i*190,1360,80,PI,0);g.fill();g.fillRect(290+i*190,1360,160,290);g.fillStyle="#2a1a2a";g.beginPath();g.arc(370+i*190,1370,62,PI,0);g.fill();g.fillRect(308+i*190,1370,124,280)}
 g.fillStyle="#2a6a4a";for(let i=0;i<6;i++){g.beginPath();g.moveTo(320+i*175,1220);g.lineTo(400+i*175,1220);g.lineTo(420+i*175,1270);g.lineTo(300+i*175,1270);g.fill()}
 g.fillStyle="#e8d8b0";g.fillRect(0,1650,1500,850);g.fillStyle="#c8b890";for(let i=0;i<20;i++)g.fillRect(hash(i,7)*1500,1700+hash(i,8)*700,60+hash(i,9)*200,6)},1,87);
// ---------- reusable bits
const ruthClose=(g,o={},x=540,y=860,s=1.4)=>{g.save();g.translate(x,y);g.scale(s,s);ruth(g,o);g.restore()};
const ruppClose=(g,o={},x=540,y=860,s=1.4)=>{g.save();g.translate(x,y);g.scale(s,s);rupp(g,o);g.restore()};
const lineMen=(g,t,n=6,x0=80,dx=190,y=1700,s=.62)=>{const C=["#3a3a5a","#4a3a2a","#2a3a4a","#5a4a3a","#3a2a3a","#4a4a4a"];for(let i=0;i<n;i++)at(g,x0+i*dx,y+(i%2)*18,0,s,g=>K.figure(g,{skin:["pale","rosy","tan","brown","pale","olive"][i],coat:C[i],legs:"#1a1424",face:["long","gaunt","square","long","round","gaunt"][i],hair:{k:"short",c:"#2a1a12"},hat:{k:i%2?"cap":"fedora",c:["#3a3040","#2a2030"][i%2],band:"#1a1424"},must:i===2?"thin":undefined,beard:i%3===1?"stubble":undefined,tie:"#2a2030",look:[-.7,.2],eye:.7,brow:-.3,mouth:-.2,L:[-30,130,-10,250],R:[30,130,10,250],tilt:Math.sin(tw(t)*1.5+i)*.02}))};
// ---------- scenes
function sHook(g,s,t,D){const k=R(s,0,D,e=>e);bgimg(g,wGold,1.05+.04*k);shafts(g,3,.1);glow(g,540,820,700,"#fff0c0",.35);
 const amt=D>3.3?"$80,000":"$75,000",hap=D>3.3;ruthClose(g,{look:[.7,.3],eye:.9,brow:hap?.4:-.15,mouth:hap?.8:.15,cig:1,t,tilt:.02*Math.sin(tw(t)*2)},400,lerp(1010,995,k),lerp(1.2,1.25,k));
 const up=R(s,-.4,.35,eo);at(g,lerp(1300,790,up),1000,lerp(.5,.06,up),.62,g=>contract(g,amt,hap?{sig:"G.H. Ruth"}:{}));
 if(hap)big(g,"MORE THAN THE PRESIDENT",540,420,100,pop(s,.9,.3),-.04,"#ffd23a");else{big(g,"$75,000",540,560,150,pop(s,-.3,.3),-.04,"#ffd23a");big(g,"THE PRESIDENT'S PAY",540,410,110,pop(s,1.3,.3),-.04,"#fff0dc")}}
function sNo(g,s,t,D){bgimg(g,wRed,1.1);g.save();shake(g,s,22,.35,.35);ruthClose(g,{look:[.7,.1],eye:1,brow:-.5,mouth:-.3,cig:1,t},400,995,1.25);
 const bk=R(s,.0,.4,ei);at(g,lerp(790,830,bk),1000,lerp(.06,.14,bk),.62,g=>contract(g,"$75,000",{stamp:R(s,.3,.55,eo)}));g.restore();flash(g,s,.35,.08,"#ffd0d0",.5);big(g,"NO.",540,470,240,pop(s,.4,.3,2.4),-.06,"#ffd23a")}
function sNyc(g,s,t,D){const c1=3.2;if(s<c1){const k=R(s,0,c1,e=>e);bgimg(g,nyc,lerp(1.02,1.1,k),0,lerp(40,-20,k));snow(g,s,60,300);
  const fl=R(s,.6,2.0,eo);at(g,lerp(1400,560,fl),lerp(500,1020,fl),lerp(1.2,-.08,fl)+Math.sin(s*3)*.03,lerp(.3,.78,fl),g=>paper(g,"STOCKS CRASH","BILLIONS LOST",{chart:1}));
  big(g,"NEW YORK",540,430,190,pop(s,.1,.3),-.04,"#fff0dc");big(g,"JANUARY 1930",540,580,120,pop(s,.7,.3),-.04,"#ffd23a");if(s<.2)tint(g,"source-over","#08041a",.6*(1-s/.2))}
 else{const u=s-c1,k=R(u,0,D-c1,e=>e);bgimg(g,brick,lerp(1.08,1.16,k),lerp(-30,30,k),0);tint(g,"multiply","#4a4a9a",.3);
  at(g,840,1000,-.03,.9,g=>{box(g,-200,-110,400,220,"#f6f0e0",8);T(g,"FREE SOUP",0,22,92,"Bebas","#d6243f",{sp:4})});
  lineMen(g,t,6,lerp(60,20,k),190,1760,.64);
  op(g,"lighter",.35,g=>{for(let i=0;i<6;i++){const q=(u*.4+i/6)%1;blob(g,circ(50+q*90,10,980-q*40+Math.sin(q*6+i)*30,1560-q*500),"rgba(255,240,230,"+(.6*(1-q))+")",0)}});snow(g,u,50,260);
  const zz=R(u,D-c1-.55,D-c1,ei);if(zz>0)tint(g,"screen","#fff0e6",.8*zz);
  big(g,"BREAD LINES",540,470,180,pop(u,.15,.3),-.04,"#fff0dc")}}
function sBrew(g,s,t,D){const c1=1.55;if(s<c1){const k=R(s,0,c1,ei);bgimg(g,brew,lerp(1.02,2.6,k),0,lerp(0,140,k));snow(g,s,50,260);
  sub(g,"THE YANKEES OWNER'S BREWERY",330);if(s<.25)tint(g,"screen","#fff0e6",.8*(1-s/.25))}
 else{const u=s-c1,k=R(u,0,D-c1,e=>e);bgimg(g,office,1.1+.03*k,-40,0);for(let i=0;i<3;i++)at(g,140+i*210,1470-(i===1?280:0),0,.8,g=>barrel(g));at(g,140,1190,0,.8,g=>barrel(g));
  ruthClose(g,{look:[-.3,-.1],eye:1,mouth:.8,brow:.35,cig:1,t,tilt:.04*Math.sin(tw(t)*2.2)},620,1010,1.25);
  if(u<.18)tint(g,"screen","#fff0d8",.6*(1-u/.18));big(g,"BABE RUTH",540,400,170,pop(u,.1,.3),-.04,"#fff0dc");big(g,"WANTS A RAISE",540,540,130,pop(u,.9,.3),-.04,"#ffd23a")}}
function sAsk(g,s,t,D){const c1=2.05;if(s<c1){bgimg(g,wPlum,1.1);const k=R(s,0,c1,e=>e);at(g,540,960,-.03,lerp(.95,1.05,k),g=>card(g,"LAST YEAR","$70,000",{bs:200}));dust(g,t*24,20,"#fff2c8",.4)}
 else{const u=s-c1;bgimg(g,wGold,1.1);const n=Math.round(lerp(70,85,R(u,.1,1.3,eo)));ruthClose(g,{look:[.4,-.2],eye:1.05,mouth:.7,brow:.5,cig:1,t,tilt:.05*Math.sin(tw(t)*2)},780,1000,1.0);
  at(g,380,700,-.05,pop(u,0,.3),g=>{T(g,"$"+n+",000",0,0,190,"Bebas","#ffd23a",{lw:30,ink:IK,sh:14,shc:IK});T(g,"HE ASKS FOR",0,-190,80,"Bebas","#fff0dc",{lw:12,ink:IK,sp:5})})}}
function sRupp(g,s,t,D){const k=R(s,0,D,e=>e);bgimg(g,office,1.25,60,-40);tint(g,"multiply","#3a2a6a",.25);at(g,900,1450,0,.9,g=>barrel(g));
 ruppClose(g,{talk:talk(tw(t))*.5,look:[-.5,.2],eye:.75,brow:-.55,tilt:-.03+.02*Math.sin(tw(t)*2)},560,1010,lerp(1.28,1.36,k));
 T(g,"COL. JACOB RUPPERT",540,330,64,"Bebas","#fff0dc",{lw:12,ink:IK,sp:5});T(g,"YANKEES OWNER",540,395,44,"Bebas","#ffd23a",{lw:9,ink:IK,sp:4});
 big(g,"$75,000",540,560,180,pop(s,.4,.3),-.04,"#ffd23a")}
function sPlant(g,s,t,D){const c1=2.55;if(s<c1){const k=R(s,0,c1,e=>e);bgimg(g,whouse,lerp(1.02,1.1,k),0,lerp(60,0,k));snow(g,s,40,200);
  at(g,540,lerp(1900,1200,R(s,.3,1.1,eo)),-.04,.7,g=>envelope(g));big(g,"THE PRESIDENT",540,430,160,pop(s,.1,.3),-.04,"#fff0dc")}
 else{const u=s-c1;bgimg(g,wGold,1.1);shafts(g,3,.12);const sw=Math.sin(u*4)*.22*Math.exp(-u*.9);at(g,540,880,sw,1.25,g=>tag(g,"$75,000"));glow(g,540,880,500,"#fff0c0",.3*R(u,1.4,2.2));dust(g,t*24,30,"#fff2c8",.6);
  big(g,"REMEMBER",540,420,200,pop(u,1.6,.3,2),-.04,"#fff0dc");big(g,"THAT NUMBER",540,1240,150,pop(u,1.9,.3,2),-.04,"#ffd23a")}}
function sWalk(g,s,t,D){const c1=2.4;if(s<c1){bgimg(g,office,1.05,0,0);at(g,540,1780,0,.95,g=>odoor(g,R(s,.1,.6,eo)*.6,""));
  const wk=R(s,.2,c1,e=>e);at(g,lerp(300,640,wk),1880,0,lerp(1.05,.85,wk),g=>claireFull(g,{walk:tw(t)*1.4,look:[.6,0],L:[-30,130,-20,250],R:[40,110,80,220]}));at(g,lerp(560,880,wk),1880,0,lerp(1.12,.92,wk),g=>ruthFull(g,{walk:tw(t)*1.4+.5,look:[.7,-.1],brow:.3,mouth:.6,L:[-40,110,-90,210]}));
  big(g,"HE WALKS OUT",540,440,170,pop(s,.5,.3),-.04,"#ffd23a")}
 else{const u=s-c1,k=R(u,0,D-c1,e=>e);bgimg(g,wSun,1.1);for(let i=0;i<4;i++)at(g,lerp(1200,-200,(k+i*.33)%1.3),1250,0,.8,g=>palm(g,800,Math.sin(t*2+i)*.3));
  at(g,lerp(1600,560,R(u,0,D-c1,eo)),1300,0,.7,g=>train(g,t));big(g,"TO FLORIDA",540,470,190,pop(u,.15,.3),-.04,"#fff0dc");if(u<.15)tint(g,"screen","#fff6d0",.7*(1-u/.15))}}
function sTrain(g,s,t,D){const k=R(s,0,D,e=>e);bgimg(g,field,lerp(1.05,1.12,k),0,40);at(g,120,1250,0,.75,g=>palm(g,900,Math.sin(t*1.6)*.3));at(g,1000,1250,0,.65,g=>palm(g,900,Math.sin(t*1.4+1)*.3));
 const sw=R(s,1.0,1.25,eo),bk=sw>0?sw:R(s,0,.9)*.15;const RA=[lerp(60,110,sw),lerp(-40,40,sw),lerp(40,230,sw),lerp(-170,40,sw)];at(g,470,1820,0,1.05,g=>ruthUni(g,{look:[.8,-.4],brow:.2,mouth:sw>0?.9:.3,L:[-20,110,lerp(40,150,sw),lerp(120,60,sw)],R:RA,hold:g=>at(g,0,0,lerp(-1.95,.1,sw)+(sw>0?0:Math.sin(t*5)*.06),1,g=>bat(g,520))}));
 if(s>1.2){const q=R(s,1.2,2.6,eo);at(g,lerp(700,1000,q),lerp(1060,200,q),q*12,lerp(.7,.25,q),g=>ball(g,50))}flash(g,s,1.18,.06,"#fff6d0",.4);
 if(s<2.2)big(g,"ST. PETERSBURG, FLA.",540,420,110,pop(s,.1,.3),-.04,"#fff0dc");else big(g,"NO CONTRACT",540,480,170,pop(s,2.2,.3,2),-.04,"#ffd23a")}
function sPress(g,s,t,D){const c1=1.9;if(s<c1){bgimg(g,wIce,1.12);at(g,540,1780,0,1.2,g=>typewriter(g,tw(t)));g.save();g.translate(540,960);g.scale(1.1,1.1);writer(g,{talk:talk(tw(t))*.5,look:[.4,.4],eye:.85,brow:-.35,tilt:.03*Math.sin(tw(t)*3)});g.restore();
  big(g,"A SPORTSWRITER WARNS HIM",540,400,96,pop(s,.1,.3),-.03,"#fff0dc")}
 else{const u=s-c1;bgimg(g,wPlum,1.08);const fl=R(u,0,.5,eo);at(g,540,lerp(1900,960,fl),lerp(.4,-.03,fl),lerp(.6,1.0,fl),g=>paper(g,"PEOPLE ARE HUNGRY","BREAD LINES GROW",{mast:"NEW YORK TELEGRAM",hs:130}));big(g,"BAD LOOK",540,1240,170,pop(u,1.0,.3,2),-.05,"#ffd23a")}}
function sKnow(g,s,t,D){const c1=1.4,c2=3.85;if(s<c1){bgimg(g,wGold,1.12);ruthClose(g,{capc:"#1e2448",look:[.5,-.4],eye:.8,mouth:.9,brow:.4,tilt:.04,cig:0},540,1010,1.3);big(g,"BUT...",540,440,190,pop(s,.2,.3),-.04,"#fff0dc")}
 else if(s<c2){const u=s-c1;bgimg(g,field,1.15,0,60);const n=Math.round(46*R(u,.1,1.6,e=>e));for(let i=0;i<Math.min(n,46);i++){const q=R(u,.1+i*.032,.9+i*.032,eo);if(q>0)at(g,540+(hash(i,1)-.5)*900*q,1500-q*(500+hash(i,2)*600),q*8+i,.5+hash(i,3)*.3,g=>ball(g,44))}
  at(g,540,650,-.04,1,g=>{T(g,""+n,0,0,320,"Bebas","#ffd23a",{lw:40,ink:IK,sh:18,shc:IK});T(g,"HOME RUNS",0,110,100,"Bebas","#fff0dc",{lw:14,ink:IK,sp:6})})}
 else{const u=s-c2;bgimg(g,wSun,1.1);at(g,820,1360,0,.8,g=>booth(g));for(let i=0;i<4;i++)at(g,110+i*150,1360,0,.62,g=>K.figure(g,{skin:["pale","tan","rosy","brown"][i],coat:["#2a5aa8","#8a3a5a","#3a7a5a","#6a4a2a"][i],hat:{k:i%2?"fedora":"bowler",c:"#2a2030"},hair:{k:"short",c:"#2a1a12"},look:[.8,0],R:[40,100,110,170],hold:g=>K.coinX(g,26,"$",t*6+i)}));
  big(g,"PEOPLE PAY",540,450,190,pop(u,.1,.3),-.04,"#ffd23a");sub(g,"TO SEE HIM",600)}}
function sCome(g,s,t,D){const k=R(s,0,D,e=>e);bgimg(g,wSun,1.1);at(g,lerp(300,140,k),1500,0,.75,g=>palm(g,900,Math.sin(t*2)*.3));at(g,lerp(1100,1000,k),1500,0,.7,g=>palm(g,850,Math.sin(t*1.7)*.3));
 at(g,lerp(-200,1500,R(s,0,D,e=>e)),1560,0,.5,g=>train(g,t));at(g,560,1900,0,1.05,g=>ruppFull(g,{hat:{k:"bowler",c:"#f0e0b0",band:"#1a1424"},look:[-.3,-.2],brow:-.3,mouth:-.2,sweat:t*1.2,R:[40,-60,10,-250],hold:g=>blob(g,circ(40,10),"#fff6ee",4)}));
 big(g,"THE BOSS COMES",540,430,160,pop(s,.1,.3),-.04,"#fff0dc");big(g,"TO FLORIDA",540,580,150,pop(s,.6,.3),-.04,"#ffd23a")}
function sHotel(g,s,t,D){const c1=1.1;if(s<c1){const k=R(s,0,c1,e=>e);bgimg(g,hotel,lerp(1.02,1.12,k),0,lerp(40,20,k));at(g,130,1700,0,.7,g=>palm(g,900,Math.sin(t*2)*.3));at(g,1000,1700,0,.7,g=>palm(g,900,Math.sin(t*1.6+1)*.3));
  T(g,"PRINCESS MARTHA HOTEL",540,340,80,"Abril","#fff6e6",{lw:12,ink:IK,max:900});sub(g,"ST. PETERSBURG · MARCH 1930",420,"#ffd23a")}
 else{const u=s-c1;bgimg(g,wPlum,1.1);tint(g,"multiply","#2a1a5a",.35);at(g,540,1780,0,.95,g=>odoor(g,0,""));at(g,540,560,0,.9,g=>clock(g,u*.9,1));
  const m=Math.min(10,Math.floor(R(u,0,1.7,e=>e)*10));big(g,m+" MIN",540,1220,150,pop(u,.1,.3),-.04,"#fff0dc")}}
function sReveal(g,s,t,D){const c1=2.25;if(s<c1){bgimg(g,wGold,1.1);shafts(g,3,.16);const o=R(s,0,.25,eo);at(g,540,1900,0,1.05,g=>odoor(g,o,""));flash(g,s,.05,.1,"#fff6d0",.8);g.save();shake(g,s,20,.05,.3);
  at(g,540,lerp(1500,1000,R(s,.05,.6,eo)),-.03,lerp(.6,1.1,R(s,.05,.6,eo)),g=>contract(g,"$80,000",{sig:"G.H. Ruth"}));g.restore();big(g,"$80,000 A YEAR",540,440,150,pop(s,.5,.3,2),-.04,"#ffd23a")}
 else{const u=s-c1;bgimg(g,hotel,1.12,0,-80);tint(g,"multiply","#ffb070",.2);const sh=Math.sin(u*14)*8;at(g,330,1900,0,1.0,g=>ruthFull(g,{look:[.6,-.2],mouth:.9,brow:.5,R:[70,120,80,200+sh]}));at(g,760,1900,0,1.0,g=>ruppFull(g,{look:[-.6,-.2],mouth:.4,brow:.1,L:[-70,120,-112,200+sh]}));
  const ph=u*2.6%1;if(ph<.12){tint(g,"screen","#fff6d0",.45*(1-ph/.12));glow(g,[150,930,540][Math.floor(u*2.6)%3],1050,420,"#fff6d0",.8)}
  big(g,"BIGGEST CONTRACT",540,430,150,pop(u,.1,.3),-.04,"#fff0dc");big(g,"IN BASEBALL",540,570,130,pop(u,.5,.3),-.04,"#ffd23a")}}
function sMore(g,s,t,D){bgimg(g,wIce,1.1);g.save();g.translate(380,880);g.scale(1.2,1.2);K.person(g,{...REP,talk:talk(tw(t))*.6,look:[.6,0],eye:1.05,brow:.5,tilt:.03*Math.sin(tw(t)*3)});g.restore();
 const f=s>2.2&&s<2.45;at(g,860,1200,.08,.9,g=>camera(g,f?1:0));if(f)tint(g,"screen","#fff6d0",.5);
 at(g,800,560,.05,pop(s,1.0,.3),g=>{blob(g,circ(170,14,0,0,110),"#fff6e6",7);T(g,"MORE THAN",0,-10,64,"Bebas","#1a1424");T(g,"THE PRESIDENT!",0,56,56,"Bebas","#d6243f")})}
function sRuth(g,s,t,D){const k=R(s,0,D,e=>e);bgimg(g,wGold,1.1);shafts(g,3,.14);glow(g,540,880,800,"#fff0c0",.3);ruthClose(g,{talk:talk(tw(t))*.7,look:[.1,0],eye:.85,brow:.45,tilt:.03*Math.sin(tw(t)*2.5),cig:0},540,1010,lerp(1.3,1.4,k));
 if(s<1.85)big(g,"\"WHY NOT?\"",540,440,170,pop(s,.15,.3),-.04,"#fff0dc");else big(g,"\"I HAD A BETTER YEAR\"",540,440,110,pop(s,1.9,.3),-.04,"#ffd23a")}
function sFin(g,s,t,D){const c1=1.8;if(s<c1){bgimg(g,wRed,1.08);at(g,330,980,-.06,.8,g=>contract(g,"$75,000",{strike:R(s,.1,.6,eo)}));at(g,770,1020,.05,.8*pop(s,.8,.35,2),g=>contract(g,"$80,000",{sig:"G.H. Ruth"}));big(g,"SAID NO",540,430,190,pop(s,.1,.3),-.04,"#fff0dc")}
 else{const u=s-c1;sHook(g,.8+u*.5,t,3.4);if(u<.2)tint(g,"screen","#fff0d8",.6*(1-u/.2))}}
const b4=(k,d=.12)=>M[k][0]-d;
const draw=sequence([["hook",0,sHook],["no",b4("no"),sNo],["nyc",b4("nyc"),sNyc],["brew",b4("brew"),sBrew],["ask",b4("ask"),sAsk],["rupp",b4("rupp"),sRupp],["plant",b4("plant"),sPlant],["walk",b4("walk"),sWalk],["train",b4("train"),sTrain],["press",b4("press"),sPress],["know",b4("know"),sKnow],["come",b4("come"),sCome],["hotel",b4("hotel"),sHotel],["reveal",b4("reveal",.05),sReveal],["more",b4("more"),sMore],["ruth",b4("ruth"),sRuth],["fin",b4("fin"),sFin]]);
run(draw,{cover:g=>{bgimg(g,wGold,1.1);shafts(g,3,.12);glow(g,540,800,700,"#fff0c0",.4);ruthClose(g,{look:[.3,-.1],eye:.9,mouth:.7,brow:.4,cig:1,t:0},540,760,1.4)},
 coverText:g=>{word(g,"OFFERED THE",540,1300,120,1,-.02,"#fff");word(g,"PRESIDENT'S PAY",540,1450,140,1,-.02,"#fff");word(g,"HE SAID NO",540,1620,170,1,-.03,"#ffd23a")}});
