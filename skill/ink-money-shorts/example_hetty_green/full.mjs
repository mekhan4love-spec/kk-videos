import * as X from "./lib.mjs"; import {ink,blob,dry} from "./ink.mjs"; import {hetty} from "./chars.mjs";
/** full figure walking toward camera: black column of a woman. origin: feet */
export function hettyFullX(g,ph,o={}){const sw=Math.sin(ph),b=Math.abs(Math.cos(ph))*8;g.save();g.translate(0,-b);
 for(const s of[-1,1]){const k=s*sw;blob(g,[[s*20-16,-60],[s*20+16,-60],[s*22+20,-6+Math.max(0,-k)*-26],[s*22-20,-6+Math.max(0,-k)*-26]],"#0f0c20",5)}
 blob(g,[[-64,-560],[-110,-520],[-126,-380],[-118,-250],[-150-sw*10,-30],[-80,-18+sw*8],[0,-26],[84,-18-sw*8],[152-sw*10,-32],[118,-250],[126,-380],[110,-520],[64,-560]],"#120f26",7,{seed:3,in:g=>{dry(g,-150,-520,110,500,13,1.45,"rgba(98,90,220,.85)",8,90,4);dry(g,40,-540,110,520,13,1.7,"rgba(255,106,77,.85)",8,90,8);for(let i=-2;i<3;i++)ink(g,[[i*18,-330],[i*30+sw*8,-170],[i*44+sw*12,-20]],5,{seed:i+4})}});
 blob(g,[[-30,-570],[30,-570],[24,-520],[-24,-520]],"#d9cfe6",5);
 g.save();g.translate(0,-545);g.scale(.42,.42);g.translate(0,-215);hetty(g,{body:0,tilt:.02*sw,...o});g.restore();g.restore()}
