// core.mjs — the painterly-ink film engine. A story file imports what it needs and calls run(draw).
import fs from "fs"; import {spawn} from "child_process"; import * as X from "./lib.mjs"; import {ink,blob,mir,dry,hatch,painterly,setBoil,sm,pth,IK} from "./ink.mjs";
export * from "./lib.mjs"; export * from "./ink.mjs";
const {createCanvas,hash,noise,lerp,clamp,inv,eio,eo,ei,back,rgba,lg,rg,op,at,T,S,rr,ell,glow,beam,PI}=X;
export const W=1080,H=1920,FPS=24,M=JSON.parse(fs.readFileSync("marks.json")),TOT=Math.round(M.end*FPS);
const env=JSON.parse(fs.readFileSync("env.json")),WD=JSON.parse(fs.readFileSync("cap.json"));
/** mouth opening 0..1 from the voice at time t (use t on twos) */
export const talk=t=>{const e=env[Math.round(t*FPS)]||0;return e<.1?0:clamp(.2+e*.9)};
/** time held on twos: characters use tw(t), cameras use t */
export const tw=t=>Math.floor(t*12)/12;
export const canvas=(w,h,fn)=>{const c=createCanvas(w,h);fn(c.getContext("2d"),c);return c};
// ---------- painted surfaces (build once at load, never per frame)
/** a painted wall: centre, middle, edge colours */
export const wall=(c1,c2,c3,seed=1,cy=820)=>canvas(W,H,(g,c)=>{g.fillStyle=rg(g,540,cy,1300,[0,c1],[.55,c2],[1,c3]);g.fillRect(0,0,W,H);painterly(c,[[6000,60,20],[7000,30,10]],seed,18)});
/** paint any scene: fn draws flat shapes, then brush dabs repaint it. detail 1 = normal, 2 = keep small shapes */
export const paint=(w,h,fn,detail=1,seed=1)=>canvas(w,h,(g,c)=>{fn(g);const k=w*h/2e6;painterly(c,detail>1?[[9000*k|0,22,7],[15000*k|0,11,3.2]]:[[5000*k|0,50,18],[11000*k|0,24,8],[9000*k|0,12,4]],seed,16)});
const tx=canvas(540,960,g=>{g.fillStyle="#808080";g.fillRect(0,0,540,960);g.lineCap="round";for(let i=0;i<9000;i++){const v=hash(i,1)>.5?255:0;g.strokeStyle=`rgba(${v},${v},${v},${.05+.07*hash(i,2)})`;g.lineWidth=2+hash(i,3)*7;const x=hash(i,4)*540,y=hash(i,5)*960,a=noise(x*.006+y*.003,2)*1.5+.4,l=10+hash(i,6)*34;g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(a)*l,y+Math.sin(a)*l);g.stroke()}});
/** brush texture over live (non-cached) shapes */
export const texo=(g,a=.55)=>op(g,"overlay",a,g=>g.drawImage(tx,0,0,W,H));
const off=createCanvas(540,960),og=off.getContext("2d"),bl=createCanvas(540,960),bg=bl.getContext("2d");
/** draw fn out of focus by px (depth of field) */
export function blurred(g,px,fn){if(px<.6){fn(g);return}og.setTransform(1,0,0,1,0,0);og.clearRect(0,0,540,960);og.setTransform(.5,0,0,.5,0,0);fn(og);og.setTransform(1,0,0,1,0,0);bg.globalCompositeOperation="copy";bg.filter=`blur(${px/2}px)`;bg.drawImage(off,0,0);g.drawImage(bl,0,0,W,H)}
/** cached background centred, zoomed about screen centre */
export const bgimg=(g,c,z=1,dx=0,dy=0)=>{g.save();g.translate(540+dx,960+dy);g.scale(z,z);g.drawImage(c,-c.width/2,-c.height/2);g.restore()};
/** camera: world point (x,y) sits at screen (540,sy) at zoom z */
export const cam=(g,x,y,z,fn,sy=900,rot=0)=>{g.save();g.translate(540,sy);g.rotate(rot);g.scale(z,z);g.translate(-x,-y);fn(g);g.restore()};
export const tint=(g,mode,c,a)=>op(g,mode,a,g=>{g.fillStyle=c;g.fillRect(-200,-200,W+400,H+400)});
export const shake=(g,s,amp,a,d=.35)=>{const u=s-a;if(u>=0&&u<d){const k=amp*(1-u/d);g.translate(Math.sin(u*95)*k,Math.cos(u*83)*k)}};
export const pop=(t,a,d=.26,s=2)=>t<a?0:Math.max(0,back(inv(a,a+d,t),s));
/** big on-screen word/number. fonts: Bangers Bebas Limelight PopB Rye Elite Abril */
export const word=(g,s,x,y,sz,k,rot=0,c="#ffd23a",font="Bebas")=>{if(k>0)at(g,x,y,rot,k,g=>T(g,s,0,0,sz,font,c,{lw:sz*.13,ink:IK,sh:sz*.07,shc:IK,sp:3,max:860}))};
export const shafts=(g,n=3,a=.16,col="#ffb066")=>{for(let i=0;i<n;i++)beam(g,980-i*330,-160,PI+.38,2500,90,420,col,a)};
export const speed=(g,t,c,a=.8,n=34)=>{g.save();g.translate(540,860);const q=Math.floor(t*12);for(let i=0;i<n;i++){const an=hash(i,q)*2*PI,r=520+hash(i,q+3)*260;ink(g,[[Math.cos(an)*r,Math.sin(an)*r*1.35],[Math.cos(an)*(r+300),Math.sin(an)*(r+300)*1.35],[Math.cos(an)*(r+700),Math.sin(an)*(r+700)*1.35]],14+hash(i,q+1)*20,{col:rgba(c,a),seed:i})}g.restore()};
export const flash=(g,s,a,d=.09,c="#fff2d8",k=.6)=>{if(s>=a&&s<a+d)tint(g,"screen",c,k*(1-(s-a)/d))};
export const box=(g,x,y,w,h,c,lw=7,o={})=>{const p=(ax,ay,bx,by)=>[0,.25,.5,.75].map(k=>[lerp(ax,bx,k),lerp(ay,by,k)]);return blob(g,[...p(x,y,x+w,y),...p(x+w,y,x+w,y+h),...p(x+w,y+h,x,y+h),...p(x,y+h,x,y)],c,lw,{raw:1,...o})};
export const disc=(g,x,y,r,c,lw=6,o={},ry=r)=>blob(g,Array.from({length:14},(_,i)=>[x+Math.cos(i/7*PI)*r,y+Math.sin(i/7*PI)*ry]),c,lw,o);
/** flying sheet of paper */
export const sheet=(g,i,t)=>{g.save();g.scale(1,.35+.65*Math.abs(Math.cos(t*4+i)));blob(g,[[-62,-44],[66,-52],[60,42],[-68,50]],i%3?"#f6e6d2":"#d9cfe6",5,{raw:1,seed:i});for(let k=0;k<3;k++)ink(g,[[-44,-24+k*22],[0,-26+k*22],[42,-28+k*22]],4,{col:"rgba(70,50,110,.55)",seed:k});g.restore()};
export const papersRain=(g,s,t,n=16,sp=900)=>{for(let i=0;i<n;i++)at(g,((hash(i,1)*1400+s*sp)%1400)-160,hash(i,2)*1900,s*5+i,.7,g=>sheet(g,i,t))};
export const snow=(g,s,n=70,sp=420)=>{g.fillStyle="#fff";for(let i=0;i<n;i++){g.beginPath();g.arc(hash(i,3)*1200-60+Math.sin(s*3+i)*50,((hash(i,1)*2100+s*sp*(.6+hash(i,2)))%2100)-90,4+hash(i,4)*9,0,7);g.fill()}};
export const rain=(g,s,n=90,sp=2600)=>{for(let i=0;i<n;i++){const y=((hash(i,1)*2200+s*sp*(.7+hash(i,2)*.5))%2200)-120,x=hash(i,3)*1300-60-y*.08;ink(g,[[x,y],[x-6,y+40],[x-12,y+80]],4,{raw:1,col:"rgba(200,215,255,.6)",seed:i})}};
// ---------- finishing: bloom, vignette, grain, captions, handle
const C=createCanvas(W,H),g=C.getContext("2d");
const vig=canvas(540,960,q=>{q.fillStyle=rg(q,270,450,650,[0,"rgba(0,0,0,0)"],[.55,"rgba(8,2,30,0)"],[1,"rgba(8,2,30,.6)"]);q.fillRect(0,0,540,960)});
const gr=[0,1,2,3].map(k=>canvas(540,960,q=>{const d=q.createImageData(540,960);let r=k*7919+1;for(let i=0;i<540*960;i++){r=(r*1103515245+12345)&0x7fffffff;const v=128+((r>>12)%100-50);d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=v;d.data[i*4+3]=255}q.putImageData(d,0,0)}));
const a=createCanvas(270,480),qa=a.getContext("2d"),b=createCanvas(135,240),qb=b.getContext("2d");
function post(i){qa.globalCompositeOperation="copy";qa.drawImage(C,0,0,270,480);qa.globalCompositeOperation="multiply";qa.drawImage(a,0,0);qa.drawImage(a,0,0);qb.globalCompositeOperation="copy";qb.filter="blur(5px)";qb.drawImage(a,0,0,135,240);op(g,"screen",.34,g=>g.drawImage(b,0,0,W,H));g.drawImage(vig,0,0,W,H);op(g,"overlay",.12,g=>g.drawImage(gr[i%4],0,0,W,H))}
/** caption colour per speaker key in script.json: n narrator, a/b/c characters */
const CC={n:"#ffd23a",a:"#b9a8ff",b:"#ff9a6a",c:"#8fe0c0"};
function caps(t){const G=WD.find(c=>t>=c.a&&t<c.b);if(!G)return;const p=back(clamp((t-G.a)/.15+.25),1.8);g.save();g.translate(520,1452);g.scale(lerp(.82,1,p),lerp(.82,1,p));g.font="96px PopB";g.textBaseline="alphabetic";const ws=G.w.map(w=>g.measureText(w[0]).width),sp=26,tot=ws.reduce((x,y)=>x+y,0)+sp*(ws.length-1);if(tot>836)g.scale(836/tot,836/tot);let x=-tot/2,act=0;G.w.forEach((w,k)=>{if(t>=w[1]-.03)act=k});g.textAlign="center";g.lineJoin="round";G.w.forEach((w,k)=>{at(g,x+ws[k]/2,0,0,k===act?1.06:1,g=>{g.lineWidth=25;g.strokeStyle=IK;g.strokeText(w[0],0,5);g.strokeText(w[0],0,0);g.fillStyle=k===act?(CC[G.who]||CC.n):"#fff";g.fillText(w[0],0,0)});x+=ws[k]+sp});g.restore()}
function handle(){S(g,rr(78,222,372,60,30),"rgba(20,12,44,.8)",{lw:4,ink:"#ffd23a"});S(g,ell(108,252,9),"#ffd23a",{lw:0});T(g,"@1minfinance007",130,263,33,"PopB","#fff",{al:"left"})}
let guides=false;
export function render(draw,i){const t=i/FPS;setBoil(Math.floor(t*8)%4);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation="source-over";g.filter="none";g.fillStyle="#000";g.fillRect(0,0,W,H);g.save();draw(g,t);g.restore();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation="source-over";post(i);caps(t);handle();if(guides){g.strokeStyle="#0f0";g.lineWidth=4;g.strokeRect(84,220,912,1260)}return C}
/** scenes: [[name,start,fn(g,s,t,D)],...] in time order -> draw(g,t); also writes cuts.json for the sound scripts */
export function sequence(SC){fs.writeFileSync("cuts.json",JSON.stringify(Object.fromEntries(SC.map(q=>[q[0],+q[1].toFixed(3)]))));return(g,t)=>{let i=SC.length-1;while(i>0&&SC[i][1]>t)i--;const D=(i+1<SC.length?SC[i+1][1]:M.end)-SC[i][1];g.save();SC[i][2](g,t-SC[i][1],t,D);g.restore()}}
/** node story.mjs still out.jpg t1 t2..  | safe out.jpg t..  | one out.jpg t | film f0 f1 out.mp4 | cover out.jpg | sheet out.jpg (needs opts.sheet) */
export async function run(draw,o={}){let[,,m,...A]=process.argv;if(m==="safe"){guides=true;m="still"}
 if(m==="still"){const F=A.slice(1).map(Number),n=Math.min(7,F.length),r=Math.ceil(F.length/n),c=createCanvas(n*362,r*644),q=c.getContext("2d"),t0=Date.now();F.forEach((s,i)=>{q.drawImage(render(draw,Math.round(s*FPS)),(i%n)*362,Math.floor(i/n)*644,358,636);q.fillStyle="#fff";q.font="20px PopB";q.fillText(s,(i%n)*362+290,Math.floor(i/n)*644+24)});console.log(((Date.now()-t0)/F.length).toFixed(0),"ms/frame, total frames",TOT);fs.writeFileSync(A[0],c.toBuffer("image/jpeg",90))}
 else if(m==="one")fs.writeFileSync(A[0],render(draw,Math.round(+A[1]*FPS)).toBuffer("image/jpeg",93));
 else if(m==="cover"||m==="sheet"){g.setTransform(1,0,0,1,0,0);g.fillStyle="#000";g.fillRect(0,0,W,H);const w=m==="sheet"&&o.sheetSize||[W,H];if(m==="sheet"){const c=canvas(w[0],w[1],o.sheet);fs.writeFileSync(A[0],c.toBuffer("image/jpeg",90));return}
  g.save();o.cover(g);g.restore();post(0);if(o.coverText){g.save();o.coverText(g);g.restore()}fs.writeFileSync(A[0],C.toBuffer("image/jpeg",94))}
 else if(m==="film"){const[a0,b0,f_]=[+A[0],Math.min(+A[1],TOT),A[2]];const p=spawn("ffmpeg",["-v","error","-y","-f","rawvideo","-pix_fmt","rgba","-s","1080x1920","-r","24","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","16","-g","48","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-threads","1","tmp_"+f_],{stdio:["pipe","inherit","inherit"]});for(let f=a0;f<b0;f++)if(!p.stdin.write(Buffer.from(render(draw,f).data())))await new Promise(r=>p.stdin.once("drain",r));p.stdin.end();const c=await new Promise(r=>p.on("close",r));if(c)process.exit(1);fs.renameSync("tmp_"+f_,f_)}}
