// props.mjs — ink07 Babe Ruth's 1930 holdout. New York (Jan 1930) and St. Petersburg, Florida (March 1930).
import * as X from "./lib.mjs"; import {IK,ink,blob,mir,hatch,dry,freck,finger,sm,pth} from "./ink.mjs"; import * as K from "./cast.mjs";
const {hash,noise,lerp,clamp,mix,rgba,lg,rg,op,at,T,glow,PI}=X;
export const box=(g,x,y,w,h,c,lw=7,o={})=>{const p=(ax,ay,bx,by)=>[0,.25,.5,.75].map(k=>[lerp(ax,bx,k),lerp(ay,by,k)]);return blob(g,[...p(x,y,x+w,y),...p(x+w,y,x+w,y+h),...p(x+w,y+h,x,y+h),...p(x,y+h,x,y)],c,lw,{raw:1,...o})};
export const RIM="rgba(255,140,80,.6)",SHD="rgba(70,50,170,.5)";export const circ=(r,n=16,x=0,y=0,ry=r)=>Array.from({length:n},(_,i)=>[x+Math.cos(i/n*2*PI)*r,y+Math.sin(i/n*2*PI)*ry]);
// ---------- cast
// BABE RUTH (1930, age 35): round moon face, broad flat nose, dark hair parted in the middle, camel-hair coat, flat cap, cigar
export const RUTH={skin:"tan",face:"round",hair:{k:"slick",c:"#1c1218"},nose:1.45,wear:"suit",coat:"#c8955a",line:"#7a4a2a",tie:"#7a1a2a",iris:"#3a2a1a",brows:15,wide:1.15};
export function cigar(g,lit=1,t=0){blob(g,[[0,-12],[150,-16],[160,0],[150,16],[0,12]],"#7a4a2a",5,{raw:1,in:g=>{for(let i=0;i<4;i++)ink(g,[[20+i*34,-14],[30+i*34,14]],2.5,{col:"rgba(40,20,10,.5)",seed:i})}});blob(g,[[100,-15],[118,-15],[118,15],[100,15]],"#d6243f",3,{raw:1});
 if(lit){blob(g,circ(13,10,158,0),"#ff7a2a",3);op(g,"source-over",.55,g=>{for(let i=0;i<4;i++){const q=((t*.7+i/4)%1);ink(g,sm([[165,-10-q*200],[180+Math.sin(q*9+i)*30,-60-q*230],[170,-120-q*260]]),10*(1-q),{raw:0,col:"rgba(230,225,240,.8)",seed:i})}})}}
export function ruth(g,o={}){const cap=o.cap!==0;K.person(g,{...RUTH,hat:cap?{k:"cap",c:o.capc||"#6a5a4a"}:undefined,...o});if(o.headOnly)return;if(o.cig)at(g,46,150,.15,.9,g=>cigar(g,1,o.t||0))}
export function ruthFull(g,o={}){K.figure(g,{...RUTH,hat:{k:"cap",c:"#6a5a4a"},legs:"#5a4030",...o})}
// practice uniform: grey flannel, pinstripes, dark cap, no logo
export const UNI={...RUTH,coat:"#d8d4dc",stripe:1,line:"#3a3a6a",wear:"shirt",tie:0,legs:"#d8d4dc"};
export function ruthUni(g,o={}){K.figure(g,{...UNI,hat:{k:"cap",c:"#1e2448"},...o})}
// COLONEL JACOB RUPPERT (Yankees owner, brewer): long face, grey slicked hair, thin moustache, wing collar + bow tie, dark three-piece, gold watch chain
export const RUPP={skin:"pale",face:"long",hair:{k:"slick",c:"#9a96a8"},must:"thin",mc:"#6a6070",wear:"suit",coat:"#1e1a2e",tie:"#1a1424",bow:1,iris:"#4a5a7a",nose:1.15,brows:12};
export function rupp(g,o={}){K.person(g,{...RUPP,...o});if(o.headOnly)return;ink(g,sm([[-150,640],[-60,700],[20,660]]),6,{col:"#ffc83a"});blob(g,circ(14,8,24,656),"#ffc83a",4)}
export function ruppFull(g,o={}){K.figure(g,{...RUPP,legs:"#1e1a2e",...o})}
// CLAIRE RUTH: dark bob, cloche hat, fur collar
export const CLAIRE={skin:"pale",fem:1,face:"soft",hair:{k:"bob",c:"#2a1812"},wear:"fur",coat:"#4a2a4a",collar:"#7a5a4a",lips:"#b8204a",iris:"#4a3a2a"};
export function claireFull(g,o={}){K.figure(g,{...CLAIRE,skirt:1,hat:{k:"bonnet",c:"#6a2a4a"},...o})}
// SPORTSWRITER (invented stand-in): fedora with PRESS card, loosened tie, glasses
export const WRITER={skin:"rosy",face:"square",hair:{k:"short",c:"#5a3a22"},wear:"suit",coat:"#4a4a5a",tie:"#c08a2a",glasses:"#2a1a1a",iris:"#3a4a6a",hat:{k:"fedora",c:"#5a4a3a",band:"#2a1a1a"}};
export function writer(g,o={}){K.person(g,{...WRITER,...o});if(o.headOnly)return;at(g,70,-176,-.08,1,g=>{box(g,-40,-24,80,46,"#fff6e0",4);T(g,"PRESS",0,10,26,"Bebas","#1a1424")})}
// REPORTER (invented stand-in) with flash camera
export const REP={skin:"tan",face:"long",hair:{k:"side",c:"#2a1a12"},wear:"suit",coat:"#3a3050",tie:"#d6243f",iris:"#2a2a2a",hat:{k:"fedora",c:"#2a2440",band:"#d6243f"}};
// ---------- props
/** contract sheet ~600x800 centred. amt string, sub small line, o.stamp (0..1 NO stamp), o.strike (0..1 strike line) */
export function contract(g,amt="$75,000",o={}){box(g,-300,-400,600,800,"#f8f0dc",9,{in:g=>{dry(g,160,-400,140,800,8,1.57,RIM,9,90,3);dry(g,-300,-400,90,800,6,1.57,SHD,9,90,5);for(let i=0;i<9;i++)ink(g,[[-240,-120+i*40],[240-hash(i,2)*120,-120+i*40]],3,{seed:i,col:"rgba(40,30,50,.4)"})}});
 T(g,"PLAYER'S CONTRACT",0,-320,52,"Abril","#2a1c3a",{max:520});ink(g,[[-240,-290],[240,-290]],4);T(g,"SALARY PER YEAR",0,-200,40,"Elite","#3a2a4a");
 T(g,amt,0,-140+150,o.big||130,"Bebas",o.col||"#1a5a2a",{max:520});ink(g,[[-200,280],[60,280]],3);T(g,o.sig||"",-70,270,56,"Elite","#1a2a6a");
 if(o.strike>0){g.lineWidth=18;g.strokeStyle="#d6243f";g.lineCap="round";g.beginPath();g.moveTo(-230,-40);g.lineTo(-230+460*clamp(o.strike),-40+70*clamp(o.strike));g.stroke()}
 if(o.stamp>0)at(g,40,120,-.22,lerp(2.2,1,clamp(o.stamp)),g=>op(g,"source-over",clamp(o.stamp*2),g=>{box(g,-190,-90,380,180,null,14,{col:"#d6243f"});ink(g,[[-190,-90],[190,-90],[190,90],[-190,90],[-190,-90]],14,{raw:1,col:"#d6243f"});T(g,"NO",0,60,170,"Bebas","#d6243f")}))}
/** fountain pen, nib at origin pointing down-left */
export function pen(g){blob(g,[[0,0],[30,-20],[300,-200],[330,-170],[60,10]],"#1a1424",6,{raw:1,in:g=>dry(g,0,-200,330,210,6,-.6,"rgba(255,200,120,.5)",8,80,3)});blob(g,[[0,0],[34,-16],[50,6]],"#e0b040",3,{raw:1});ink(g,[[180,-110],[250,-160]],5,{col:"#e0b040"})}
/** wooden beer barrel ~300 tall, origin centre */
export function barrel(g,s=1){blob(g,[[-110,-150],[110,-150],[140,0],[110,150],[-110,150],[-140,0]],"#8a4a22",8,{in:g=>{for(let i=-3;i<=3;i++)ink(g,[[i*34,-150],[i*44,0],[i*34,150]],3,{seed:i,col:"rgba(40,16,10,.45)"});for(const y of[-100,100])ink(g,[[-130,y],[0,y+10],[130,y]],12,{col:"#3a2a2a",seed:y});dry(g,40,-150,100,300,8,1.57,RIM,9,80,3);dry(g,-140,-150,80,300,7,1.57,SHD,9,80,5)}})}
/** newspaper front page ~880x1240, headline */
export function paper(g,head="STOCKS CRASH",sub2="",o={}){box(g,-440,-620,880,1240,"#efe6d2",9,{in:g=>{dry(g,250,-620,190,1240,10,1.57,RIM,9,90,3);for(let c=0;c<3;c++)for(let i=0;i<26;i++)ink(g,[[-400+c*290,40+i*20],[-150+c*290-hash(i+c,3)*60,40+i*20]],3,{seed:i+c*30,col:"rgba(40,30,50,.45)"})}});
 T(g,o.mast||"THE EVENING POST",0,-530,70,"Abril","#1a1424",{max:780});ink(g,[[-420,-500],[420,-500]],5);T(g,head,0,-330,o.hs||150,"Bebas","#1a1424",{max:800});if(sub2)T(g,sub2,0,-220,56,"Bebas","#3a2a3a",{max:780});
 if(o.chart){box(g,-380,-170,760,190,"#e2d8c2",5);g.lineWidth=12;g.strokeStyle="#d6243f";g.beginPath();const P=[[-350,-140],[-200,-120],[-80,-150],[20,-60],[140,-20],[260,0],[350,10]];P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke()}}
/** typed note card w/ two lines */
export function card(g,a,b,o={}){box(g,-380,-220,760,440,o.c||"#fff6e0",9,{in:g=>{dry(g,240,-220,140,440,7,1.57,RIM,9,80,3);for(let i=0;i<6;i++)ink(g,[[-380,-120+i*60],[380,-120+i*60]],2,{seed:i,col:"rgba(90,120,170,.35)"})}});T(g,a,0,-110,64,"Elite","#2a1c3a",{max:700});T(g,b,0,90,o.bs||170,"Bebas",o.bc||"#1a5a2a",{max:700,lw:o.lw||0,ink:IK})}
/** price tag swinging, gold, string up */
export function tag(g,s){ink(g,[[0,-260],[0,-60]],5);blob(g,[[-220,-60],[150,-60],[250,60],[150,180],[-220,180]],"#ffd23a",9,{raw:1,in:g=>dry(g,60,-60,190,240,8,1.57,RIM,9,80,3)});blob(g,circ(20,10,170,60),"#5a3a2a",5);T(g,s,-30,100,110,"Bebas","#3a1a2a")}
/** baseball, r */
export function ball(g,r=60,rot=0){blob(g,circ(r,16),"#fbf6ea",Math.max(3,r*.1),{in:g=>{dry(g,-r,-r,2*r,2*r,4,-.6,"rgba(90,60,160,.35)",r*.18,r*.9,3)}});g.save();g.rotate(rot);for(const s of[-1,1]){const pts=Array.from({length:9},(_,i)=>{const a=-1.1+i*.275;return[s*(r*.55+Math.cos(a*1.3)*r*.25),Math.sin(a)*r*.85]});ink(g,sm(pts),Math.max(2,r*.06),{col:"#d6243f"});for(let i=1;i<8;i++){const[x,y]=pts[i];ink(g,[[x-s*r*.08,y-r*.04],[x+s*r*.08,y+r*.04]],Math.max(1.5,r*.04),{col:"#d6243f",raw:1})}}g.restore()}
/** bat from origin (handle) along +x, length L */
export function bat(g,L=620){blob(g,[[0,-14],[L*.45,-18],[L,-38],[L+16,0],[L,38],[L*.45,18],[0,14],[-14,0]],"#d8a05a",6,{raw:1,in:g=>{dry(g,0,-40,L,30,8,0,"rgba(255,240,200,.6)",8,90,3);dry(g,0,10,L,30,8,0,"rgba(120,60,30,.5)",8,90,5)}});blob(g,circ(20,10,-14,0),"#8a5a2a",4)}
/** palm tree, base at origin, height h */
export function palm(g,h=900,sw=0){const top=[sw*40,-h];blob(g,[[-30,0],[30,0],[18+sw*20,-h*.5],[10+sw*40,-h],[-10+sw*40,-h],[-14+sw*20,-h*.5]],"#8a5a3a",7,{raw:1,in:g=>{for(let i=0;i<12;i++)ink(g,[[-30,-i*h/12],[30,-i*h/12-10]],3,{seed:i,col:"rgba(50,30,20,.5)"})}});
 for(let i=0;i<8;i++){const a=-PI/2+(i-3.5)*.42+Math.sin(sw*2+i)*.06,L=300+hash(i,4)*80,ex=top[0]+Math.cos(a)*L,ey=top[1]+Math.sin(a)*L*.5+L*.35;blob(g,[[top[0],top[1]],[(top[0]+ex)/2+Math.sin(a)*30,(top[1]+ey)/2-60],[ex,ey],[(top[0]+ex)/2-Math.sin(a)*10,(top[1]+ey)/2-10]],i%2?"#3a9a5a":"#2a7a4a",6,{seed:i,in:g=>dry(g,top[0]-300,top[1]-200,600,400,6,a,"rgba(255,220,120,.4)",8,60,i)})}}
/** steam locomotive side view, origin bottom centre ~1400 wide */
export function train(g,t=0){const wh=(x,r)=>at(g,x,-r,t*6,1,g=>{blob(g,circ(r,16),"#2a2030",8);for(let i=0;i<6;i++)ink(g,[[0,0],[Math.cos(i/6*2*PI)*r*.8,Math.sin(i/6*2*PI)*r*.8]],5,{col:"#8a8090"});blob(g,circ(r*.2,8),"#d6243f",4)});
 box(g,-700,-520,700,360,"#1e1a2a",9,{in:g=>{dry(g,-700,-520,700,120,10,0,"rgba(255,160,90,.5)",9,120,3);for(let i=0;i<3;i++)box(g,-640+i*200,-470,140,110,"#ffd98a",6)}});
 box(g,0,-460,520,300,"#2a2238",9,{in:g=>{for(let i=0;i<4;i++)ink(g,[[i*120+40,-460],[i*120+40,-160]],5,{col:"#d6243f"});dry(g,0,-460,520,90,8,0,"rgba(255,160,90,.5)",9,120,4)}});
 box(g,360,-640,80,180,"#1a1424",7);blob(g,[[520,-200],[640,-160],[640,-150],[520,-150]],"#d6243f",6,{raw:1});
 for(const x of[-560,-360,-160])wh(x,90);for(const x of[120,300,460])wh(x,110);ink(g,[[120,-110],[460,-110]],12,{col:"#c8c0d0"});
 op(g,"source-over",.85,g=>{for(let i=0;i<6;i++){const q=(t*1.3+i/6)%1;blob(g,circ(60+q*160,12,400-q*900,-700-q*260),"rgba(240,236,250,"+(.8*(1-q))+")",0)}})}
/** typewriter, origin bottom centre */
export function typewriter(g,k=0){blob(g,[[-300,0],[300,0],[260,-180],[-260,-180]],"#1a1424",8,{raw:1,in:g=>{dry(g,-300,-180,600,60,8,0,"rgba(255,200,120,.45)",8,100,3)}});for(let r=0;r<3;r++)for(let i=0;i<9;i++){const d=(Math.floor(k*12)%9===i&&r===1)?6:0;blob(g,circ(16,8,-200+i*50+r*12,-140+r*44+d),"#f0e6d0",3)}
 box(g,-320,-260,640,70,"#2a2238",7);box(g,-220,-560,440,320,"#fff8e8",6,{in:g=>{for(let i=0;i<6;i++)ink(g,[[-190,-520+i*44],[150-hash(i,3)*100,-520+i*44]],3,{seed:i,col:"rgba(40,30,50,.55)"})}})}
/** wall clock */
export function clock(g,t,sp=1){blob(g,circ(170,20),"#fff6e6",9,{in:g=>dry(g,40,-170,130,340,6,1.57,RIM,8,80,3)});for(let i=0;i<12;i++){const a=i/12*2*PI;ink(g,[[Math.cos(a)*130,Math.sin(a)*130],[Math.cos(a)*150,Math.sin(a)*150]],6)}
 const a=t*sp*2*PI,b=t*sp*2*PI/12;ink(g,[[0,0],[Math.cos(a-PI/2)*130,Math.sin(a-PI/2)*130]],8);ink(g,[[0,0],[Math.cos(b-PI/2)*90,Math.sin(b-PI/2)*90]],12);blob(g,circ(14,8),"#d6243f",4)}
/** press flash camera held up, origin centre; f flash 0..1 */
export function camera(g,f=0){box(g,-150,-100,300,200,"#1a1424",8,{in:g=>dry(g,-150,-100,300,60,6,0,"rgba(255,200,120,.45)",8,80,3)});blob(g,circ(70,16),"#3a3448",7,{in:g=>blob(g,circ(40,12),"#6a7aa8",5)});
 ink(g,[[120,-100],[160,-260]],10,{col:"#8a8090"});blob(g,[[60,-260],[260,-260],[230,-380],[90,-380]],"#c8c0d0",7,{raw:1});blob(g,circ(46,12,160,-300),f>0?"#fffbe0":"#e8e0f0",5);if(f>0)glow(g,160,-300,500*f,"#fff6d0",f)}
/** ticket booth with queue sign */
export function booth(g){box(g,-260,-700,520,700,"#a02a3a",9,{in:g=>{dry(g,120,-700,140,700,8,1.57,RIM,9,90,3);dry(g,-260,-700,100,700,8,1.57,SHD,9,90,5)}});box(g,-180,-560,360,240,"#ffe0a0",7);for(let i=0;i<4;i++)ink(g,[[-180+i*120,-560],[-180+i*120,-320]],5);blob(g,[[-320,-700],[320,-700],[260,-820],[-260,-820]],"#ffd23a",8,{raw:1});T(g,"TICKETS",0,-725,76,"Bebas","#3a1a2a",{sp:6})}
/** office door with frosted glass, open 0..1 (light spills) */
export function odoor(g,open=0,label=""){box(g,-300,-1300,600,1300,"#5a2a1a",10,{in:g=>{dry(g,150,-1300,150,1300,10,1.57,RIM,10,120,3)}});box(g,-230,-1220,460,520,open>0?"#ffe0a0":"#d8d0c0",7);if(label)T(g,label,0,-940,56,"Abril","#2a1a2a",{max:420});blob(g,circ(22,10,220,-620),"#ffc83a",5);if(open>0)op(g,"lighter",open,g=>{g.fillStyle="rgba(255,210,140,.8)";g.fillRect(-296,-1296,592,1296)})}
/** pay envelope */
export function envelope(g,s1="THE PRESIDENT",s2="$75,000",s3="A YEAR"){box(g,-400,-260,800,520,"#e8d8b0",9,{in:g=>{ink(g,[[-400,-260],[0,40],[400,-260]],6,{col:"rgba(90,60,40,.5)"});dry(g,250,-260,150,520,8,1.57,RIM,9,80,3)}});T(g,s1,0,-150,60,"Elite","#2a1c3a",{max:720});T(g,s2,0,140,200,"Bebas","#1a5a2a",{max:720,lw:16,ink:"#fff8e8"});T(g,s3,0,220,56,"Bebas","#3a2a3a",{sp:6})}
