// props.mjs — ink02 hot coffee: cup, car, TV, thermometer, check, gavel, courtroom bits. Origin notes per function.
import * as X from "./lib.mjs"; import {IK,ink,blob,mir,hatch,dry,freck,finger,sm,pth} from "./ink.mjs"; import * as K from "./cast.mjs";
const {hash,noise,lerp,clamp,mix,rgba,lg,rg,op,at,T,glow,PI,ell,S}=X;
export const box=(g,x,y,w,h,c,lw=7,o={})=>{const p=(ax,ay,bx,by)=>[0,.25,.5,.75].map(k=>[lerp(ax,bx,k),lerp(ay,by,k)]);return blob(g,[...p(x,y,x+w,y),...p(x+w,y,x+w,y+h),...p(x+w,y+h,x,y+h),...p(x,y+h,x,y)],c,lw,{raw:1,...o})};
const RIM="rgba(255,140,80,.6)",SHD="rgba(70,50,170,.5)";
// ---------- STELLA: kind 79-year-old, white curls, lilac glasses, rose cardigan, pearl brooch
export const STELLA={skin:"pale",fem:1,old:1,face:"soft",hair:{k:"curly",c:"#ece6f2"},glasses:"#8a5aa8",wear:"dress",coat:"#c4486e",collar:"#f6efe2",lips:"#b4505e",iris:"#5a7ab0",blush:.8};
export function stella(g,o={}){K.person(g,{...STELLA,...o});if(o.headOnly)return;
 // pearl brooch + cardigan buttons
 blob(g,Array.from({length:12},(_,i)=>[60+Math.cos(i/6*PI)*20,470+Math.sin(i/6*PI)*20]),"#f4eefa",5,{in:g=>dry(g,50,455,30,30,3,-.6,"rgba(120,110,200,.6)",6,16,2)});
 for(let i=0;i<3;i++)blob(g,Array.from({length:8},(_,k)=>[-6+Math.cos(k/4*PI)*13,600+i*130+Math.sin(k/4*PI)*13]),"#f6efe2",4)}
export const EXEC={skin:"rosy",hair:{k:"slick",c:"#2a1820"},wear:"suit",coat:"#28306e",tie:"#d6243f",face:"square",line:"#9aa8ff",stripe:1};
export const JUDGE={skin:"tan",hair:{k:"bald",c:"#8a8090"},old:1,glasses:1,wear:"robe",coat:"#15122a",tie:0,face:"long",must:"thin",mc:"#c8c0d0"};
// ---------- paper coffee cup, origin bottom centre, about 430 tall. o: lid (0 on .. 1 off), tilt, fill, sleeve
export function cup(g,o={}){const{h=430,w=150,lid=0,level=.9}=o,bw=w*.72;
 blob(g,[[-w,-h],[w,-h],[bw,0],[-bw,0]],"#f6ecdc",9,{raw:1,in:g=>{dry(g,w*.25,-h,w,h,12,1.5,RIM,10,110,3);dry(g,-w-10,-h,w*.7,h,12,1.62,SHD,10,110,5);ink(g,[[-w*.2,-h*.95],[-w*.15,-h*.5],[-w*.1,-h*.05]],5,{col:"rgba(255,255,255,.6)"})}});
 blob(g,[[-w*.93,-h*.7],[w*.93,-h*.7],[w*.84,-h*.28],[-w*.84,-h*.28]],"#a65a2e",7,{raw:1,in:g=>{for(let i=0;i<7;i++)ink(g,[[-w+i*w*.32,-h*.66],[-w+i*w*.32+12,-h*.32]],3.5,{col:"rgba(70,24,10,.45)",seed:i});dry(g,w*.2,-h*.7,w*.7,h*.4,6,1.5,"rgba(255,170,90,.55)",8,50,7)}});
 if(lid<1){g.save();g.translate(lid*260,-lid*330);g.rotate(lid*1.1);blob(g,[[-w*1.06,-h-6],[w*1.06,-h-6],[w*1.02,-h-34],[w*.8,-h-60],[-w*.8,-h-60],[-w*1.02,-h-34]],"#fbf6ee",8,{raw:1,in:g=>{dry(g,0,-h-60,w,56,5,0,RIM,7,60,2);ink(g,[[w*.3,-h-52],[w*.55,-h-50]],9,{col:"#3a2030"})}});g.restore()}
 if(lid>0){g.save();g.beginPath();g.ellipse(0,-h,w*.98,w*.2,0,0,7);g.clip();g.fillStyle="#4a1e10";g.fillRect(-w,-h-40,2*w,80);g.fillStyle="rgba(255,190,120,.55)";g.beginPath();g.ellipse(w*.3,-h-4,w*.35,w*.06,0,0,7);g.fill();g.restore();ink(g,sm(Array.from({length:16},(_,i)=>[Math.cos(i/8*PI)*w,-h+Math.sin(i/8*PI)*w*.2]),true),6,{raw:1,closed:1})}}
/** rising steam over (x,y) */
export function steam(g,x,y,t,n=3,a=.7,sc=1,sp=1){for(let i=0;i<n;i++){const ph=(t*.55*sp+i/n)%1,pts=[];for(let k=0;k<6;k++)pts.push([x+(i-(n-1)/2)*55*sc+Math.sin(k*.9+t*2.6+i*2)*30*sc*(1+k*.2),y-k*55*sc-ph*140*sc]);ink(g,pts,18*sc,{col:`rgba(255,244,228,${a*Math.sin(ph*PI)})`,seed:i+3,taper:1})}}
/** red 1989 hatchback, side view facing right, origin ground centre, ~1000 long. o: t (wheel turn), win(g) draws inside window */
export function car(g,o={}){const{t=0,col="#d32f3a"}=o;
 g.fillStyle="rgba(20,8,40,.45)";g.beginPath();g.ellipse(0,6,520,30,0,0,7);g.fill();
 blob(g,[[-500,-70],[-505,-190],[-430,-215],[-250,-235],[-80,-370],[150,-378],[300,-250],[470,-215],[515,-170],[510,-80],[470,-50],[-470,-50]],col,9,{raw:1,in:g=>{dry(g,-500,-380,1000,140,14,0,"rgba(255,190,140,.55)",10,140,3);dry(g,-500,-150,1000,110,16,0,"rgba(60,20,90,.55)",10,160,5);ink(g,[[-480,-150],[0,-160],[490,-150]],5,{col:"rgba(60,10,30,.6)"})}});
 const wp=[[-60,-350],[140,-358],[270,-250],[-160,-250]];blob(g,wp,"#2c3470",7,{raw:1,in:g=>{if(o.win)o.win(g);op(g,"lighter",.35,g=>{g.fillStyle="#9ab0ff";g.beginPath();g.moveTo(40,-360);g.lineTo(90,-360);g.lineTo(-30,-250);g.lineTo(-80,-250);g.fill()})}});
 blob(g,[[-250,-235],[-80,-352],[-100,-354],[-280,-232]],mix(col,"#200010",.5),4,{raw:1});ink(g,[[60,-355],[40,-252]],8);
 ink(g,[[-120,-240],[-110,-90]],4,{col:"rgba(60,10,30,.7)"});ink(g,[[70,-245],[80,-90]],4,{col:"rgba(60,10,30,.7)"});box(g,0,-210,46,12,"#2a1020",3);
 blob(g,[[440,-200],[505,-180],[505,-155],[440,-160]],"#ffe9b0",5,{raw:1});blob(g,[[-505,-180],[-470,-185],[-470,-140],[-505,-140]],"#ff5a4a",5,{raw:1});
 for(const x of[-300,300]){blob(g,Array.from({length:16},(_,i)=>[x+Math.cos(i/8*PI)*92,-70+Math.sin(i/8*PI)*92]),"#1a1426",8);blob(g,Array.from({length:12},(_,i)=>[x+Math.cos(i/6*PI)*50,-70+Math.sin(i/6*PI)*50]),"#b8b4cc",5);for(let k=0;k<4;k++){const a=t*7+k*PI/2;ink(g,[[x,-70],[x+Math.cos(a)*44,-70+Math.sin(a)*44]],6)}}}
/** CRT television with wood case, origin centre. scr(g) draws the picture into a 560x420 window centred at (0,-30) */
export function tv(g,scr,o={}){box(g,-380,-330,760,620,"#8a4a2a",10,{in:g=>{for(let i=0;i<9;i++)ink(g,[[-380,-300+i*68],[0,-296+i*68+noise(i,2)*14],[380,-300+i*68]],4,{col:"rgba(60,20,10,.4)",seed:i});dry(g,150,-330,230,600,12,1.57,RIM,10,120,3)}});
 const sp=X.rr(-300,-270,560,440,60);g.save();g.clip(sp);g.fillStyle="#141030";g.fillRect(-310,-280,600,460);if(scr)scr(g);g.fillStyle=lg(g,-300,-270,260,170,"rgba(255,255,255,.16)","rgba(255,255,255,0)");g.fillRect(-310,-280,600,460);for(let y=-270;y<170;y+=7){g.fillStyle="rgba(0,0,0,.12)";g.fillRect(-310,y,600,3)}g.restore();S(g,sp,null,{lw:12});
 for(const y of[-200,-110])blob(g,Array.from({length:10},(_,i)=>[318+Math.cos(i/5*PI)*26,y+Math.sin(i/5*PI)*26]),"#d9b070",5);box(g,290,40,60,110,"#3a1a20",5);
 ink(g,[[-60,-330],[-200,-560]],7);ink(g,[[60,-330],[230,-540]],7);blob(g,Array.from({length:10},(_,i)=>[Math.cos(i/5*PI)*70,-340+Math.sin(i/5*PI)*30]),"#2a1a30",6);for(const x of[-280,280])box(g,x-30,290,60,40,"#2a1420",6)}
/** thermometer, origin bulb centre. v 0..1 */
export function thermo(g,v,o={}){box(g,-60,-1000,120,960,"#f6efe2",9,{in:g=>{for(let i=0;i<18;i++)ink(g,[[-50,-900+i*50],[-10-(i%2?0:20),-900+i*50]],4);dry(g,20,-1000,40,960,8,1.57,RIM,8,90,3)}});const top=lerp(-60,-940,v);box(g,-22,top,44,-60-top+30,"#e0243a",5);blob(g,Array.from({length:16},(_,i)=>[Math.cos(i/8*PI)*92,Math.sin(i/8*PI)*92]),"#e0243a",9,{in:g=>dry(g,-30,-80,80,80,6,-.7,"rgba(255,200,180,.6)",8,50,3)})}
/** stopwatch, origin centre r ~260 */
export function watch(g,a,o={}){ink(g,[[0,-280],[0,-330]],40);box(g,-50,-380,100,50,"#c9c2d8",7);blob(g,Array.from({length:24},(_,i)=>[Math.cos(i/12*PI)*270,Math.sin(i/12*PI)*270]),"#c9c2d8",10,{in:g=>dry(g,60,-270,200,500,10,1.4,RIM,10,80,3)});blob(g,Array.from({length:24},(_,i)=>[Math.cos(i/12*PI)*225,Math.sin(i/12*PI)*225]),"#fff6e6",7);
 for(let i=0;i<60;i++){const q=i/60*2*PI,l=i%5?14:34;ink(g,[[Math.sin(q)*(212-l),-Math.cos(q)*(212-l)],[Math.sin(q)*212,-Math.cos(q)*212]],i%5?3:6)}g.save();g.beginPath();g.moveTo(0,0);g.arc(0,0,190,-PI/2,-PI/2+a);g.closePath();g.fillStyle="rgba(224,36,58,.35)";g.fill();g.restore();ink(g,[[0,0],[Math.sin(a)*190,-Math.cos(a)*190]],12,{taper:.3,col:"#d6243f"});blob(g,Array.from({length:8},(_,i)=>[Math.cos(i/4*PI)*20,Math.sin(i/4*PI)*20]),IK,4)}
/** bank check, origin centre 820x380. amt shown big, memo line */
export function check(g,amt,o={}){const{w=820,h=380,who="Pay to the order of:",memo=""}=o;box(g,-w/2,-h/2,w,h,"#cfe8d2",9,{in:g=>{for(let i=0;i<30;i++)ink(g,[[-w/2,-h/2+i*14],[w/2,-h/2+i*14+noise(i,3)*6]],2,{col:"rgba(60,120,90,.18)",seed:i});dry(g,-w/2,-h/2,w,h,10,0,"rgba(255,255,255,.35)",12,120,2)}});
 T(g,who,-w/2+40,-h/2+80,34,"Elite","#2a4a3a",{al:"left"});ink(g,[[-w/2+40,-h/2+110],[w/2-260,-h/2+112]],4,{col:"#2a4a3a"});box(g,w/2-230,-h/2+40,190,90,"#f4fff4",5);T(g,amt,w/2-135,-h/2+108,64,"Bebas","#1c3a2a",{max:170});
 T(g,o.words||"",-w/2+40,-h/2+190,40,"Elite","#2a4a3a",{al:"left",max:w-80});ink(g,[[-w/2+40,-h/2+204],[w/2-40,-h/2+206]],3,{col:"#2a4a3a"});T(g,"MEMO "+memo,-w/2+40,h/2-50,30,"Elite","#2a4a3a",{al:"left"});ink(g,[[60,h/2-60],[w/2-40,h/2-58]],3,{col:"#2a4a3a"})}
export function gavel(g,a=0){g.save();g.rotate(a);ink(g,[[0,0],[0,-380]],44);ink(g,[[0,0],[0,-380]],28,{col:"#8a4a22"});g.translate(0,-400);box(g,-150,-70,300,140,"#7a3a1a",9,{in:g=>{dry(g,-150,-70,300,60,6,0,RIM,8,80,3)}});for(const x of[-110,110])ink(g,[[x,-70],[x,70]],8);g.restore()}
/** envelope, origin centre 520x340 */
export function envelope(g,txt="",o={}){box(g,-260,-170,520,340,o.c||"#f2e6d0",8,{in:g=>dry(g,80,-170,180,340,8,1.57,RIM,8,80,3)});ink(g,[[-260,-170],[0,40],[260,-170]],6);if(txt)T(g,txt,0,110,40,"Elite","#3a2a50",{max:440});if(o.seal)blob(g,Array.from({length:14},(_,i)=>[Math.cos(i/7*PI)*(60+(i%2)*8),40+Math.sin(i/7*PI)*(60+(i%2)*8)]),"#b0122e",7,{in:g=>{T(g,"$",0,64,70,"Abril","#6a0a1a");dry(g,-30,0,60,40,4,-.7,"rgba(255,140,140,.6)",6,30,2)}})}
/** file folder with papers, origin centre */
export function folder(g,lbl,c="#e8b85a"){blob(g,[[-220,-150],[-90,-150],[-60,-180],[60,-180],[80,-150],[220,-150],[220,150],[-220,150]],mix(c,"#5a2a40",.25),7,{raw:1});box(g,-200,-140,400,250,"#fbf6ee",5,{in:g=>{for(let i=0;i<6;i++)ink(g,[[-170,-100+i*36],[150-hash(i,4)*90,-100+i*36]],4,{col:"rgba(60,40,100,.5)",seed:i})}});box(g,-226,-110,452,262,c,8,{in:g=>dry(g,60,-110,170,262,8,1.57,RIM,9,80,3)});if(lbl)T(g,lbl,0,40,58,"Bebas","#5a1a2a",{max:380,sp:3})}
/** small cup icon for counters */
export function minicup(g,s=1){at(g,0,0,0,s,g=>{blob(g,[[-40,-110],[40,-110],[30,0],[-30,0]],"#f6ecdc",5,{raw:1});blob(g,[[-38,-74],[38,-74],[34,-34],[-34,-34]],"#a65a2e",3,{raw:1});blob(g,[[-44,-110],[44,-110],[40,-126],[-40,-126]],"#fbf6ee",4,{raw:1})})}
/** scissors, origin pivot */
export function scissors(g,open){for(const s of[-1,1]){g.save();g.rotate(s*open*.5);ink(g,[[0,0],[460,s*-10]],34,{taper:.6,col:"#c9c2d8"});ink(g,[[0,0],[460,s*-10]],8);blob(g,Array.from({length:16},(_,i)=>[-150+Math.cos(i/8*PI)*80,s*30+Math.sin(i/8*PI)*60]),"#d6243f",9);blob(g,Array.from({length:12},(_,i)=>[-150+Math.cos(i/6*PI)*44,s*30+Math.sin(i/6*PI)*30]),"#2a1a40",5);g.restore()}blob(g,Array.from({length:8},(_,i)=>[Math.cos(i/4*PI)*16,Math.sin(i/4*PI)*16]),"#ffc83a",4)}
/** New Mexico style sun symbol (public domain Zia), origin centre */
export function zia(g,r=120,c="#d6243f"){g.save();blob(g,Array.from({length:16},(_,i)=>[Math.cos(i/8*PI)*r*.42,Math.sin(i/8*PI)*r*.42]),null,r*.12,{col:c});for(let q=0;q<4;q++){g.rotate(PI/2);for(let k=-1.5;k<=1.5;k++)ink(g,[[r*.55,k*r*.13],[r*(k===-1.5||k===1.5?.95:1.15),k*r*.13]],r*.08,{col:c})}g.restore()}
