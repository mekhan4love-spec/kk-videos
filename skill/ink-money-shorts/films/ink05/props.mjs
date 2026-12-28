// props.mjs — ink05 Edith Macefield, Ballard, Seattle 2006-2008: farmhouse, concrete walls, crane, check, card, will, phone, truck, couch.
import * as X from "./lib.mjs"; import {IK,ink,blob,mir,hatch,dry,freck,finger,sm,pth} from "./ink.mjs"; import * as K from "./cast.mjs";
const {hash,noise,lerp,clamp,mix,rgba,lg,rg,op,at,T,glow,PI}=X;
export const box=(g,x,y,w,h,c,lw=7,o={})=>{const p=(ax,ay,bx,by)=>[0,.25,.5,.75].map(k=>[lerp(ax,bx,k),lerp(ay,by,k)]);return blob(g,[...p(x,y,x+w,y),...p(x+w,y,x+w,y+h),...p(x+w,y+h,x,y+h),...p(x,y+h,x,y)],c,lw,{raw:1,...o})};
export const RIM="rgba(255,140,80,.6)",SHD="rgba(70,50,170,.5)";const circ=(r,n=16,x=0,y=0,ry=r)=>Array.from({length:n},(_,i)=>[x+Math.cos(i/n*2*PI)*r,y+Math.sin(i/n*2*PI)*ry]);
// EDITH: tiny, white curls, big round glasses, lilac cardigan over a floral housedress, pearl earrings, a teacup in hand
export const EDITH={skin:"pale",fem:1,old:1,face:"soft",hair:{k:"curly",c:"#ece8f2"},glasses:"#7a5a9a",wear:"dress",coat:"#9a7ac8",collar:"#f6dfe8",lips:"#b0566a",iris:"#5a7aa8",blush:.45,ear:"#fff6ee"};
export function edith(g,o={}){K.person(g,{...EDITH,...o});if(o.headOnly)return;
 // cardigan edges + buttons over the dress
 for(const s of[-1,1])blob(g,[[s*70,330],[s*200,380],[s*250,700],[s*230,1500],[s*110,1500],[s*80,700]],"#b89ae0",8,{seed:s+7,in:g=>{dry(g,s>0?120:-250,400,130,900,10,1.55,s>0?RIM:SHD,10,100,s+4);for(let i=0;i<6;i++)ink(g,[[s*90,420+i*150],[s*200,430+i*150]],3,{seed:i,col:"rgba(90,50,140,.35)"})}});
 for(let i=0;i<4;i++)blob(g,circ(13,10,58,520+i*140),"#fff6ee",4);
 for(let i=0;i<9;i++){const x=-60+hash(i,4)*120,y=560+hash(i,5)*800;blob(g,circ(18,8,x*.7,y),["#ff8ab0","#ffd23a","#7ad0b0"][i%3],3,{seed:i})}}
/** the 1900 farmhouse, base centre at (0,0), about 640 wide, 700 tall. o.lit 0..1 window light, o.door 0..1 open */
export function house(g,o={}){const{lit=1,door=0,t=0}=o;
 box(g,-320,-20,640,40,"#6a5a7a",6);
 box(g,-290,-380,580,370,"#f2ead8",9,{in:g=>{for(let i=0;i<12;i++)ink(g,[[-290,-370+i*31],[290,-368+i*31]],3,{seed:i,col:"rgba(120,100,150,.45)"});dry(g,140,-380,150,370,9,1.57,RIM,10,90,3);dry(g,-290,-380,120,370,8,1.57,SHD,10,90,5)}});
 blob(g,[[-350,-370],[0,-700],[350,-370],[300,-350],[0,-640],[-300,-350]],"#3c5a6a",9,{raw:1,in:g=>{dry(g,0,-690,300,320,10,.8,RIM,10,90,3);for(let i=0;i<6;i++)ink(g,[[-300+i*30,-380-i*52],[300-i*30,-380-i*52]],3,{seed:i,col:"rgba(20,30,50,.4)"})}});
 blob(g,[[-300,-360],[0,-640],[300,-360],[250,-370],[0,-590],[-250,-370]],"#f6f0e2",6,{raw:1});
 box(g,150,-640,60,160,"#9a4a3a",6);
 // gable window
 box(g,-50,-520,100,100,lit>0?mix("#3a3a5a","#ffcf6a",lit):"#3a3a5a",6);ink(g,[[0,-520],[0,-420]],4);
 // porch
 blob(g,[[-310,-210],[310,-210],[290,-170],[-290,-170]],"#3c5a6a",7,{raw:1});for(const x of[-270,-40,270])box(g,x-12,-170,24,160,"#f6f0e2",5);
 for(let i=0;i<9;i++)ink(g,[[-260+i*28,-110],[-260+i*28,-20]],4,{seed:i,col:"#e8e0d0"});ink(g,[[-270,-110],[-40,-110]],6,{col:"#e8e0d0"});
 // door
 box(g,40,-330,110,310,"#2a1c3a",6);g.save();g.translate(40,-330);g.scale(1-door*.8,1);box(g,0,0,110,310,"#6a8aa0",6,{in:g=>dry(g,0,0,110,310,4,1.57,RIM,8,70,9)});blob(g,circ(9,8,90,160),"#ffd23a",3);g.restore();
 if(door>0)glow(g,95,-180,150*door,"#ffcf7a",.6*door);
 // windows
 for(const x of[-230,180]){const wx=x<0?-230:190;box(g,wx,-330,90,120,lit>0?mix("#3a3a5a","#ffcf6a",lit):"#3a3a5a",6,{in:g=>{if(lit>0){g.fillStyle="rgba(255,240,200,.5)";g.fillRect(wx+10,-320,30,50)}}});ink(g,[[wx+45,-330],[wx+45,-210]],4);ink(g,[[wx,-270],[wx+90,-270]],4);if(lit>0)glow(g,wx+45,-270,120,"#ffc060",.35*lit)}
 // chimney smoke
 for(let i=0;i<4;i++){const q=(t*.25+i/4)%1;op(g,"source-over",.35*(1-q),g=>blob(g,circ(30+q*40,10,180+q*60+Math.sin(q*6)*20,-680-q*260),"#d8d0e8",0))}}
/** concrete walls of the mall around the house. h 0..1 grows them. W wide, the gap in the middle for the house */
export function walls(g,h,o={}){const{gap=760,H=1500,floors=5,lit=0}=o;const hh=H*clamp(h);if(hh<4)return;
 const wall=(x0,w)=>{box(g,x0,-hh,w,hh,"#8a8aa6",9,{in:g=>{for(let f=1;f<floors+1;f++){const y=-f*H/floors;if(-y<hh)ink(g,[[x0,y],[x0+w,y+4]],7,{seed:f,col:"#5a5a7a"})}dry(g,x0,-hh,w,hh,18,1.57,"rgba(60,50,120,.35)",12,140,x0|0);dry(g,x0+w*.6,-hh,w*.4,hh,10,1.57,RIM,10,120,(x0|0)+3);for(let f=0;f<floors;f++)for(let k=0;k<Math.floor(w/150);k++){const y=-f*H/floors-H/floors*.7,x=x0+40+k*150;if(-y<hh)box(g,x,y,80,H/floors*.45,lit&&hash(f*9+k,x0|0)>.5?"#ffcf7a":"#4a4a6a",4)}}});
  if(h<1)for(let i=0;i<Math.floor(w/60);i++)ink(g,[[x0+30+i*60,-hh],[x0+30+i*60,-hh-70]],5,{seed:i,col:"#c06a4a"})};
 wall(-gap/2-1400,1400);wall(gap/2,1400);}
/** tower crane, base at 0, swing -1..1 */
export function crane(g,sw,t=0){ink(g,[[0,0],[0,-1400]],30,{col:"#ffc02e"});for(let i=0;i<14;i++)ink(g,[[-14,-i*100],[14,-i*100-100]],5,{col:"#c08a1a",seed:i});g.save();g.translate(0,-1400);g.scale(Math.cos(sw*.6),1);ink(g,[[-300,0],[900,0]],26,{col:"#ffc02e"});box(g,-320,-10,140,90,"#6a6a8a",6);ink(g,[[0,-120],[700,0]],4,{col:"#c08a1a"});ink(g,[[0,-120],[-280,0]],4,{col:"#c08a1a"});const hx=600;ink(g,[[hx,0],[hx,300+Math.sin(t*2)*20]],4,{col:IK});box(g,hx-90,300+Math.sin(t*2)*20,180,60,"#9a9ab4",6);g.restore()}
/** a big offer check, origin centre */
export function check(g,amt="$750,000",o={}){const{w=860,h=380,from="THE DEVELOPERS"}=o;box(g,-w/2,-h/2,w,h,"#e6f0dc",9,{in:g=>{for(let i=0;i<26;i++)ink(g,[[-w/2,-h/2+i*15],[w/2,-h/2+i*15+noise(i,3)*6]],2,{col:"rgba(60,110,80,.14)",seed:i});dry(g,w/2-200,-h/2,200,h,8,1.57,RIM,10,90,2)}});
 T(g,from,-w/2+40,-h/2+66,40,"Bebas","#1c3a2a",{al:"left",sp:3});T(g,"OFFER",w/2-40,-h/2+66,40,"Elite","#8a1a2a",{al:"right"});
 T(g,"PAY TO  EDITH MACEFIELD",-w/2+40,-h/2+190,40,"Elite","#1c3a2a",{al:"left",max:w-330});ink(g,[[-w/2+40,-h/2+205],[w/2-280,-h/2+207]],3,{col:"#1c3a2a"});box(g,w/2-260,-h/2+140,220,90,"#f8fff2",5);T(g,amt,w/2-150,-h/2+206,64,"Bebas","#1c3a2a",{max:200});
 ink(g,[[60,h/2-60],[w/2-40,h/2-58]],3,{col:"#1c3a2a"});ink(g,sm([[80,h/2-80],[120,h/2-110],[160,h/2-70],[210,h/2-104],[260,h/2-76],[320,h/2-96]]),4,{raw:1,col:"#1a2a6a"})}
export function stampNo(g,k,txt="NO"){if(k<=0)return;at(g,0,0,-.18,lerp(2.2,1,clamp(k)),g=>op(g,"source-over",clamp(k*2),g=>{g.lineWidth=16;g.strokeStyle="#d6243f";g.beginPath();g.ellipse(0,0,txt.length>3?300:190,120,0,0,7);g.stroke();T(g,txt,0,52,txt.length>3?120:150,"Bebas","#d6243f",{sp:6})}))}
/** business card: the plant */
export function card(g,o={}){const{w=620,h=340}=o;box(g,-w/2,-h/2,w,h,"#fbf6ea",8,{in:g=>{dry(g,w/2-160,-h/2,160,h,6,1.57,RIM,8,70,3);g.fillStyle="#ffc02e";g.fillRect(-w/2,-h/2,26,h)}});
 at(g,-w/2+90,-h/2+90,0,.32,g=>{blob(g,[[-130,-140],[-124,-240],[-60,-308],[0,-320],[60,-308],[124,-240],[130,-140]],"#ffc02e",10);blob(g,[[-160,-142],[0,-126],[160,-142],[120,-108],[0,-98],[-120,-108]],"#ffc02e",9)});
 T(g,"BARRY MARTIN",-w/2+170,-h/2+100,70,"Bebas","#1a1a3a",{al:"left",sp:3});T(g,"PROJECT SUPERINTENDENT",-w/2+60,-h/2+190,36,"Elite","#3a3a5a",{al:"left"});T(g,"BALLARD, SEATTLE",-w/2+60,-h/2+240,32,"Elite","#3a3a5a",{al:"left"});T(g,"CALL ANYTIME",-w/2+60,h/2-40,34,"Bebas","#c0502a",{al:"left",sp:3})}
/** last will page; n lines typed 0..1 */
export function will(g,k=1,hl=0){box(g,-360,-500,720,1000,"#f8f2e2",9,{in:g=>{dry(g,200,-500,160,1000,8,1.57,RIM,9,100,3);for(let i=0;i<22;i++)ink(g,[[-360,-480+i*46],[360,-478+i*46]],2,{seed:i,col:"rgba(120,100,150,.18)"})}});
 T(g,"LAST WILL",0,-390,90,"Limelight","#2a1c3a",{sp:4});T(g,"& TESTAMENT",0,-320,46,"Elite","#2a1c3a");T(g,"OF EDITH MACEFIELD",0,-260,40,"Elite","#2a1c3a");
 for(let i=0;i<4;i++)ink(g,[[-300,-180+i*50],[300-hash(i,3)*140,-180+i*50]],4,{seed:i,col:"rgba(40,30,70,.45)"});
 if(k>0){if(hl>0)op(g,"source-over",.8*hl,g=>{g.fillStyle="#ffe36a";g.fillRect(-320,20,640*hl,190)});T(g,"I LEAVE MY HOUSE",0,80,64,"Elite","#2a1c3a",{max:620});T(g,"TO BARRY MARTIN",0,170,70,"Elite","#8a1a2a",{max:620})}
 ink(g,sm([[-200,380],[-150,340],[-110,390],[-60,330],[0,380],[60,350],[120,380],[200,350]]),6,{raw:1,col:"#2a2490"});ink(g,[[-260,410],[260,410]],3,{col:"#3a3a5a"})}
/** 2006 flip phone, open, ringing r 0..1 */
export function phone(g,r=0,t=0,name="EDITH"){g.save();g.rotate(Math.sin(t*60)*.05*r);box(g,-120,-10,240,330,"#3a3a52",8,{in:g=>dry(g,40,-10,80,330,6,1.57,RIM,8,80,3)});for(let i=0;i<4;i++)for(let j=0;j<3;j++)box(g,-80+j*60,60+i*60,44,36,"#9a9ab4",3);
 box(g,-120,-340,240,330,"#3a3a52",8);box(g,-90,-300,180,220,r>0?"#8ad0ff":"#2a3a4a",5,{in:g=>{if(r>0){T(g,name,0,-200,46,"Bebas","#0a1a3a");T(g,"CALLING",0,-140,30,"Bebas","#0a1a3a",{sp:3})}}});g.restore();
 if(r>0)for(let i=0;i<3;i++){const q=(t*2+i/3)%1;op(g,"source-over",1-q,g=>{for(const s of[-1,1])ink(g,[[s*(150+q*120),-260],[s*(180+q*130),-170],[s*(150+q*120),-80]],8,{col:"#ffd23a",seed:i})})}}
/** pickup truck side view, base centre, facing right */
export function truck(g,t,o={}){const bob=Math.abs(Math.sin(t*14))*4;g.save();g.translate(0,-bob);
 blob(g,[[-460,-90],[-460,-260],[20,-260],[60,-420],[300,-420],[380,-260],[470,-240],[480,-90]],"#3a6aa8",9,{raw:1,in:g=>{dry(g,-460,-420,940,120,10,0,RIM,9,120,3);dry(g,-460,-200,940,110,8,0,SHD,9,120,5)}});
 box(g,80,-400,200,130,"#a8c8e8",6,{in:g=>{if(o.inside)o.inside(g)}});ink(g,[[-460,-180],[480,-180]],4,{col:"#1a2a5a"});box(g,430,-200,50,30,"#ffe8a0",4);g.restore();
 for(const x of[-280,300]){at(g,x,-80,t*20,1,g=>{blob(g,circ(84,16),"#1a1428",8);blob(g,circ(40,10),"#9a9ab4",5);ink(g,[[-30,0],[30,0]],5,{col:"#5a5a7a"})})}}
/** sofa with a crocheted blanket, origin floor centre */
export function couch(g,o={}){box(g,-430,-420,860,260,"#7a4a7a",9,{in:g=>dry(g,200,-420,230,260,8,1.57,RIM,10,90,3)});box(g,-460,-260,920,180,"#8a5a8a",9,{in:g=>dry(g,-460,-260,920,180,10,0,SHD,9,90,5)});for(const s of[-1,1])box(g,s*430-(s<0?60:0),-330,60,260,"#6a3a6a",8);
 for(const x of[-400,400])box(g,x-15,-80,30,80,"#3a2a2a",5);
 if(o.blanket!==0)blob(g,[[-120,-300],[240,-320],[300,-200],[260,-90],[-160,-80],[-200,-200]],"#ffd0a0",7,{in:g=>{for(let i=0;i<6;i++)for(let j=0;j<4;j++)box(g,-150+i*70,-290+j*55,40,30,["#ff8ab0","#7ad0b0","#ffd23a"][(i+j)%3],2)}})}
export function teacup(g,steam=0,t=0){blob(g,[[-70,-90],[70,-90],[56,-10],[-56,-10]],"#fff6ee",6,{raw:1,in:g=>{for(let i=0;i<3;i++)blob(g,circ(10,8,-30+i*30,-50),"#ff8ab0",2)}});ink(g,[[66,-74],[100,-60],[60,-30]],8,{col:"#fff6ee"});blob(g,circ(100,16,0,0,18),"#fff6ee",5);
 if(steam)for(let i=0;i<2;i++){const q=(t*.6+i*.5)%1;op(g,"source-over",.6*(1-q),g=>ink(g,[[-20+i*40,-100-q*40],[-40+i*40+Math.sin(t*3+i)*14,-150-q*60],[-20+i*40,-200-q*80]],8,{col:"#fff",seed:i}))}}
export function hardhat(g){blob(g,[[-130,-10],[-124,-110],[-60,-178],[0,-190],[60,-178],[124,-110],[130,-10]],"#ffc02e",9,{in:g=>{dry(g,30,-180,90,160,7,1.4,"rgba(255,255,220,.7)",10,80,3);ink(g,[[-10,-188],[-14,-100],[-12,-10]],6)}});blob(g,[[-170,-12],[0,4],[170,-12],[130,24],[0,32],[-130,24]],"#ffc02e",8)}
export function key(g){blob(g,circ(60,14),"#ffc52e",7,{in:g=>dry(g,-60,-60,120,120,5,-.8,"rgba(255,250,200,.7)",8,50,3)});blob(g,circ(24,10),"#1a1428",4);box(g,50,-14,240,28,"#ffc52e",6);box(g,220,14,24,50,"#ffc52e",5);box(g,260,14,24,36,"#ffc52e",5)}
/** framed photo of her mother: sepia lady with high collar */
export function frame(g){box(g,-200,-260,400,520,"#8a5a2a",10,{in:g=>dry(g,80,-260,120,520,6,1.57,RIM,9,80,3)});box(g,-160,-220,320,440,"#d8b890",6,{in:g=>{at(g,0,-20,0,.5,g=>K.person(g,{skin:"#e0b890",fem:1,old:1,face:"long",hair:{k:"bun",c:"#7a5a40"},wear:"dress",coat:"#6a4a30",collar:"#f0e0c8",blush:.2,iris:"#5a4030",lips:"#9a5a4a"}));op(g,"multiply",.35,g=>{g.fillStyle="#c09060";g.fillRect(-160,-220,320,440)})}})}
