// story.mjs — one function per scene. s = seconds since the scene began, t = film time, D = scene length.
// This template is a tiny working film; replace every scene with your own world.
import * as E from "./core.mjs"; import * as K from "./cast.mjs";
const {W,H,PI,M,run,sequence,wall,paint,bgimg,cam,tint,word,pop,shake,flash,shafts,glow,beam,talk,tw,lerp,inv,eio,eo,ei,back,hash,noise,at,op,T,lg,rg,ink,blob,dry,box,disc,blurred,texo,sm,pth,IK}=E;
// ---------- cast (keep one object per character so they always look the same)
const HERO={hair:{k:"side",c:"#6a3a1c"},must:"curl",coat:"#1f7a78",stripe:1};
// ---------- painted places (built once)
const room=wall("#5a3a9a","#2c2470","#120e34",11);
const street=paint(1500,2300,g=>{g.fillStyle=lg(g,0,0,0,2300,[0,"#1d1a5c"],[.5,"#d14a78"],[1,"#2a1c60"]);g.fillRect(0,0,1500,2300);for(let i=0;i<9;i++){const h=700+hash(i,1)*700;g.fillStyle=["#231a5c","#2c1c62","#1a1650"][i%3];g.fillRect(i*170-20,1500-h,160,h);for(let r=0;r<h/80-1;r++)for(let q=0;q<3;q++)if(hash(i*50+r*3+q,2)>.4){g.fillStyle="#ffd98a";g.fillRect(i*170+q*46,1530-h+r*80,28,44)}}g.fillStyle="#3a2470";g.fillRect(0,1500,1500,800)},2,3);
// ---------- scenes
function sOne(g,s,t,D){cam(g,750,lerp(1000,1150,s/D),lerp(1,1.35,eio(s/D)),g=>{g.drawImage(street,0,0);at(g,lerp(420,760,s/D),1640,0,.62,g=>K.figure(g,{...HERO,walk:tw(t)*1.6}))});shafts(g,2,.12)}
function sTwo(g,s,t,D){bgimg(g,room,1.1);g.save();shake(g,s,16,.3);at(g,540,820,0,lerp(1.2,1.45,eio(s/D)),g=>K.person(g,{...HERO,talk:talk(tw(t)),look:[Math.sin(t),0],tilt:.03*Math.sin(tw(t)*3)}));g.restore();flash(g,s,.3);word(g,"$1,000",540,480,200,pop(s,.3),-.04)}
const ids=Object.keys(M).filter(k=>k!=="end"),mid=ids[Math.floor(ids.length/2)];
const draw=sequence([["one",0,sOne],["two",Math.max(1,M[mid][0]-.1),sTwo]]);
run(draw,{cover:g=>{bgimg(g,room,1.1);glow(g,540,760,900,"#ff9a3a",.5);at(g,540,800,-.03,1.6,g=>K.person(g,HERO))},coverText:g=>{word(g,"BIG TITLE",540,1400,220,1,-.02,"#fff");word(g,"KEY WORD",540,1600,240,1,-.02)},
 sheetSize:[1200,1200],sheet:g=>{g.fillStyle="#8a5ac0";g.fillRect(0,0,1200,1200);at(g,300,420,0,.9,g=>K.person(g,HERO));at(g,900,1150,0,1,g=>K.figure(g,HERO))}});
