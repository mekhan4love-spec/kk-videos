import { createCanvas, GlobalFonts, Path2D, DOMMatrix } from "@napi-rs/canvas";
import { createRequire } from "module"; import path from "path"; import { fileURLToPath } from "url";
const D=path.dirname(fileURLToPath(import.meta.url));
const F=(n,a)=>GlobalFonts.registerFromPath(`${D}/node_modules/@fontsource/${n}/files/${n}-latin-400-normal.woff2`,a);
F("limelight","Limelight");F("bangers","Bangers");F("bebas-neue","Bebas");F("abril-fatface","Abril");F("monoton","Monoton");F("rye","Rye");F("special-elite","Elite");F("poiret-one","Poiret");
GlobalFonts.registerFromPath(`${D}/ref/Poppins-Bold.ttf`,"PopB");
export {createCanvas,Path2D,DOMMatrix};
export const W=1080,H=1920,INK="#1c1024",PI=Math.PI;
export const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x, lerp=(a,b,t)=>a+(b-a)*t, inv=(a,b,x)=>clamp((x-a)/(b-a));
export const eio=t=>t*t*t*(t*(6*t-15)+10), eo=t=>1-Math.pow(1-t,3), ei=t=>t*t*t, eoE=t=>t>=1?1:1-Math.pow(2,-10*t);
export const back=(t,s=1.7)=>1+(s+1)*Math.pow(t-1,3)+s*Math.pow(t-1,2);
export const spring=(t,f=3,d=5)=>t<=0?0:1-Math.exp(-d*t)*Math.cos(f*2*PI*t);
export const R=(f,a,b,e=eio)=>e(inv(a,b,f)); // eased ramp by frame
export const hash=(i,k=0)=>{let x=Math.sin(i*127.1+k*311.7+17.3)*43758.5453;return x-Math.floor(x)};
export const noise=(x,k=0)=>{const i=Math.floor(x),f=x-i;return lerp(hash(i,k),hash(i+1,k),f*f*(3-2*f))*2-1};
const hx=c=>{c=c.replace("#","");if(c.length===3)c=[...c].map(q=>q+q).join("");return[0,2,4].map(i=>parseInt(c.substr(i,2),16))};
export const mix=(a,b,t)=>{const A=hx(a),B=hx(b);return"#"+A.map((v,i)=>Math.round(lerp(v,B[i],t)).toString(16).padStart(2,"0")).join("")};
export const dark=(c,k=.25)=>mix(c,"#1a0a2a",k), lite=(c,k=.25)=>mix(c,"#fff4d8",k), rgba=(c,a)=>{const h=hx(c);return`rgba(${h[0]},${h[1]},${h[2]},${a})`};
// ---- paths
export const P=(fn)=>{const p=new Path2D();fn(p);return p};
export const poly=(pts,close=true)=>P(p=>{pts.forEach((q,i)=>i?p.lineTo(q[0],q[1]):p.moveTo(q[0],q[1]));if(close)p.closePath()});
export const rr=(x,y,w,h,r=0)=>P(p=>{if(r)p.roundRect(x,y,w,h,r);else p.rect(x,y,w,h)});
export const ell=(x,y,a,b=a,rot=0,s=0,e=2*PI)=>P(p=>p.ellipse(x,y,a,b,rot,s,e));
/** filled + crescent-shaded + inked shape: the house style */
export function S(g,p,fill,o={}){
  const {lw=7,sh=0,sx=-.6,sy=-.8,shc="rgba(58,20,92,.34)",hi=0,ink=INK}=o;
  if(fill){g.fillStyle=fill;g.fill(p);
    if(sh||hi){g.save();g.clip(p);
      if(sh){const q=new Path2D();q.rect(-4000,-4000,8000,8000);q.addPath(p,new DOMMatrix([1,0,0,1,sx*sh,sy*sh]));g.fillStyle=shc;g.fill(q,"evenodd")}
      if(hi){const q=new Path2D();q.rect(-4000,-4000,8000,8000);q.addPath(p,new DOMMatrix([1,0,0,1,-sx*hi,-sy*hi]));g.fillStyle="rgba(255,246,214,.38)";g.fill(q,"evenodd")}
      g.restore()}}
  if(lw){g.lineWidth=lw;g.strokeStyle=ink;g.lineJoin="round";g.lineCap="round";g.stroke(p)}
}
export function L(g,pts,w=5,c=INK,curve=false){g.beginPath();pts.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.lineWidth=w;g.strokeStyle=c;g.lineCap="round";g.lineJoin="round";g.stroke()}
export function LP(g,p,w,c){g.lineWidth=w;g.strokeStyle=c;g.lineCap="round";g.lineJoin="round";g.stroke(p)}
export function lg(g,x0,y0,x1,y1,...st){const q=g.createLinearGradient(x0,y0,x1,y1);st.forEach((s,i)=>Array.isArray(s)?q.addColorStop(s[0],s[1]):q.addColorStop(i/(st.length-1),s));return q}
export function rg(g,x,y,r,...st){const q=g.createRadialGradient(x,y,0,x,y,r);st.forEach((s,i)=>Array.isArray(s)?q.addColorStop(s[0],s[1]):q.addColorStop(i/(st.length-1),s));return q}
export function T(g,s,x,y,size,font,fill,o={}){const{al="center",lw=0,ink=INK,sp=0,max}=o;g.save();g.font=`${size}px ${font}`;g.textAlign=al;g.textBaseline="alphabetic";if(sp)g.letterSpacing=sp+"px";
  g.translate(x,y);if(max){const w=g.measureText(s).width;if(w>max)g.scale(max/w,max/w)}
  if(o.sh){g.fillStyle=o.shc||"rgba(20,6,30,.8)";for(let i=1;i<=o.sh;i+=2)g.fillText(s,i*.7,i)}
  if(lw){g.lineWidth=lw;g.strokeStyle=ink;g.lineJoin="round";g.strokeText(s,0,0)}g.fillStyle=fill;g.fillText(s,0,0);g.restore()}
export function at(g,x,y,rot,s,fn){g.save();g.translate(x,y);if(rot)g.rotate(rot);if(Array.isArray(s))g.scale(s[0],s[1]);else if(s!==1)g.scale(s,s);fn(g);g.restore()}
export function op(g,mode,a,fn){g.save();g.globalCompositeOperation=mode;g.globalAlpha=a;fn(g);g.restore()}
// ---- planes & caches
export function plane(g,c,p,fn){g.save();g.translate(540,960);if(c.r)g.rotate(c.r);const z=1+(c.z-1)*p;g.scale(z,z);g.translate(-c.x*p,-c.y*p);fn(g);g.restore()}
const store=new Map();
export function bmp(key,x,y,w,h,q,fn){let c=store.get(key);if(!c){c=createCanvas(Math.ceil(w*q),Math.ceil(h*q));const g=c.getContext("2d");g.scale(q,q);g.translate(-x,-y);fn(g);store.set(key,c)}
  return (g,dx=0,dy=0)=>g.drawImage(c,x+dx,y+dy,w,h)}
export const clearCache=()=>store.clear();
export function glow(g,x,y,r,col,a=1){op(g,"lighter",a,g=>{g.fillStyle=rg(g,x,y,r,[0,rgba(col,.9)],[.25,rgba(col,.42)],[.6,rgba(col,.1)],[1,rgba(col,0)]);g.fillRect(x-r,y-r,2*r,2*r)})}
/** speckle/brush texture over a painted area */
export function tex(g,x,y,w,h,n,seed=1,a=.08,big=40){for(let i=0;i<n;i++){const X=x+hash(i,seed)*w,Y=y+hash(i,seed+1)*h,s=4+hash(i,seed+2)*big;g.fillStyle=hash(i,seed+3)>.5?`rgba(255,240,210,${a*hash(i,seed+4)})`:`rgba(20,0,40,${a*hash(i,seed+5)})`;g.beginPath();g.ellipse(X,Y,s*2.4,s*.5,hash(i,seed+6)*.5-.25,0,7);g.fill()}}
export function beam(g,x,y,ang,len,w0,w1,col,a){g.save();g.globalCompositeOperation="lighter";g.translate(x,y);g.rotate(ang);g.fillStyle=lg(g,0,0,0,-len,rgba(col,a),rgba(col,a*.45),rgba(col,0));g.beginPath();g.moveTo(-w0/2,0);g.lineTo(-w1/2,-len);g.lineTo(w1/2,-len);g.lineTo(w0/2,0);g.fill();g.restore()}
export function dust(g,f,n,col="#ffe9b0",a=.5,seed=3,sp=1){op(g,"lighter",1,g=>{for(let i=0;i<n;i++){const X=((hash(i,seed)*1200+f*sp*(.4+hash(i,seed+1))*(hash(i,seed+2)>.5?1:-1))%1200+1200)%1200-60,Y=((hash(i,seed+3)*2000-f*sp*(.2+hash(i,seed+4)*.9))%2000+2000)%2000-40,r=1.5+hash(i,seed+5)*4;g.fillStyle=rgba(col,a*(.3+.7*Math.abs(Math.sin(f*.05+i))));g.beginPath();g.arc(X,Y,r,0,7);g.fill()}})}
// ---- popcorn
const kern=[];
function mkKern(i){const c=createCanvas(160,160),g=c.getContext("2d");g.translate(80,80);const n=4+Math.floor(hash(i,1)*2);const bl=[];for(let k=0;k<n;k++){const a=k/n*2*PI+hash(i*9+k,2)*.8,r=24+hash(i*9+k,3)*7;bl.push([Math.cos(a)*r,Math.sin(a)*r,25+hash(i*9+k,4)*9])}bl.push([0,0,30]);
  g.fillStyle=INK;for(const[b,d,r]of bl){g.beginPath();g.arc(b,d,r+5.5,0,7);g.fill()}
  for(const[b,d,r]of bl){g.fillStyle=rg(g,b-r*.3,d-r*.4,r*1.5,[0,"#fffdf0"],[.55,"#fff0bd"],[1,"#f3bd4a"]);g.beginPath();g.arc(b,d,r,0,7);g.fill()}
  g.lineWidth=3.5;g.lineCap="round";g.strokeStyle="rgba(176,104,28,.75)";for(const[b,d,r]of bl){const a=hash(b,9)*6;g.beginPath();g.arc(b*.8,d*.8,r*.72,a,a+1.3);g.stroke()}
  g.fillStyle="#d98a24";g.beginPath();g.ellipse(4,6,8,5,hash(i,5)*3,0,7);g.fill();return c}
export function kernel(g,x,y,s,rot=0,i=0){i=((i%10)+10)%10;const c=kern[i]||(kern[i]=mkKern(i));g.save();g.translate(x,y);g.rotate(rot);g.drawImage(c,-80*s,-80*s,160*s,160*s);g.restore()}
/** heap of popcorn: dome of given half-width & height, sitting on y */
export function heap(g,x,y,w,h,s,seed=0,rows=6){for(let r=0;r<rows;r++){const k=1-r/rows,ww=w*Math.sqrt(1-Math.pow(1-k,2))*1.0,yy=y-h*(1-k),n=Math.max(1,Math.round(ww*2/(62*s)));for(let i=0;i<n;i++){const j=r*37+i+seed;kernel(g,x-ww+ (i+.5)*2*ww/n+(hash(j,1)-.5)*20*s,yy+(hash(j,2)-.5)*24*s,s*(.8+hash(j,3)*.35),hash(j,4)*6,j)}}}
export function stripes(g,p,x,y,w,h,n,c1,c2,o={}){S(g,p,c1,{lw:0});g.save();g.clip(p);g.fillStyle=c2;const top=o.top??1;for(let i=0;i<n;i+=2){const a=i/n,b=(i+1)/n;const X=(t,k)=>x+w/2+(t-.5)*w*k;g.beginPath();g.moveTo(X(a,top),y);g.lineTo(X(b,top),y);g.lineTo(X(b,1),y+h);g.lineTo(X(a,1),y+h);g.fill()}g.restore()}
/** classic bucket. origin: bottom centre. w = top half width */
export function bucket(g,o={}){const{w=230,h=430,label="POPCORN",fill=1,seed=0,k=.74,s=.95}=o;
  heap(g,0,-h+10,w*.86,h*.36*fill,s,seed,5);
  const p=poly([[-w,-h],[w,-h],[w*k,0],[-w*k,0]]);
  stripes(g,p,-w*k,-h,2*w*k,h,9,"#fff3dc","#d9232e",{top:1/k});
  g.save();g.clip(p);g.fillStyle=lg(g,-w,0,w,0,[0,"rgba(255,240,200,.25)"],[.35,"rgba(255,255,255,0)"],[1,"rgba(50,0,60,.5)"]);g.fillRect(-w,-h,2*w,h);g.restore();
  S(g,p,null,{lw:9});
  S(g,rr(-w-14,-h-16,2*w+28,38,18),"#fff6e2",{lw:8,sh:10});
  if(label){at(g,0,-h*.45,0,1,g=>{const q=P(p=>{p.ellipse(0,0,w*.72,h*.19,0,0,7)});S(g,q,"#ffd23c",{lw:8,sh:12});T(g,label,0,h*.055,h*.17,"Limelight","#c01824",{max:w*1.25})})}
}
export function bag(g,o={}){const{w=70,h=170,fill=1,seed=3,s=.42}=o;heap(g,0,-h+4,w*.78,50*fill,s,seed,3);
  const z=[];z.push([-w,-h]);for(let i=0;i<=8;i++)z.push([-w+i*w/4,-h+(i%2?-12:4)]);z.push([w*.86,0],[-w*.86,0]);const p=poly(z);
  stripes(g,p,-w,-h-14,2*w,h+14,9,"#fff3dc","#d9232e");g.save();g.clip(p);g.fillStyle=lg(g,-w,0,w,0,"rgba(255,255,255,0)","rgba(50,0,60,.4)");g.fillRect(-w,-h-20,2*w,h+20);g.restore();S(g,p,null,{lw:6})}
/** dollar bill, centred */
export function bill(g,o={}){const{w=300,h=140,big="1",c="#8fc67a"}=o;const p=rr(-w/2,-h/2,w,h,8);S(g,p,c,{lw:6,sh:8});S(g,rr(-w/2+14,-h/2+14,w-28,h-28,6),null,{lw:3,ink:"#2f6b3c"});S(g,ell(0,0,h*.3,h*.34),lite(c,.35),{lw:4,ink:"#2f6b3c"});T(g,"$",0,h*.17,h*.5,"Abril","#2f6b3c");for(const[a,b]of[[-1,-1],[1,1],[1,-1],[-1,1]])T(g,big,a*(w/2-34),b*(h/2-34)+12,34,"Abril","#2f6b3c")}
export function coin(g,r=50,txt="5¢",rot=0,c="#ffcf3f"){const k=Math.cos(rot);g.save();g.scale(Math.max(.08,Math.abs(k)),1);S(g,ell(0,0,r),c,{lw:r*.12,sh:r*.16,hi:r*.12});S(g,ell(0,0,r*.76),null,{lw:r*.06,ink:dark(c,.35)});if(k>0)T(g,txt,0,r*.3,r*.86,"Abril",dark(c,.55));g.restore()}
