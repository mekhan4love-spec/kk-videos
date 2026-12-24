#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef struct {float x,y,z;} V;
static inline V v3(float x,float y,float z){V a={x,y,z};return a;}
static inline V add(V a,V b){return v3(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V sub(V a,V b){return v3(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return v3(a.x*s,a.y*s,a.z*s);}
static inline V had(V a,V b){return v3(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V cross(V a,V b){return v3(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float len(V a){return sqrtf(dot(a,a));}
static inline V nrm(V a){return mul(a,1.f/(len(a)+1e-12f));}
static inline V lerp(V a,V b,float t){return add(mul(a,1-t),mul(b,t));}
static inline float cl(float x,float a,float b){return x<a?a:(x>b?b:x);}
static inline float mx(float a,float b){return a>b?a:b;}
static inline float mn(float a,float b){return a<b?a:b;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline float hsh(int i,int j){uint32_t h=(uint32_t)i*374761393u+(uint32_t)j*668265263u;h=(h^(h>>13))*1274126177u;h^=h>>16;return (h&0xffffff)/16777216.f;}
typedef struct {
  float cam[3],right[3],up[3],fwd[3],focal; int W,H,ss;
  float sun[3],sunI,sunC[3],skyC[3],skyI,bnc[3];
  float smc[3],smr; float owned,glow,Tpx,edge,time; float gx0,gz0,gpu; int gw,gh; float partial,fade,warm,ground; } P;
#define SM 2048
typedef struct{float x,y,iz;}S;
static inline void tri(const S*a,const S*b,const S*c,int id,int W,int y0,int y1,float*zb,int*ib,float*bb){
  if(a->iz<=0||b->iz<=0||c->iz<=0)return;
  float mnx=mn(a->x,mn(b->x,c->x)),mxx=mx(a->x,mx(b->x,c->x)),mny=mn(a->y,mn(b->y,c->y)),mxy=mx(a->y,mx(b->y,c->y));
  if(mxx<0||mnx>W||mxy<y0||mny>y1)return;
  int ix0=(int)ceilf(mx(mnx,-9)-.5f),ix1=(int)floorf(mn(mxx,W+9)-.5f),iy0=(int)ceilf(mx(mny,y0-9)-.5f),iy1=(int)floorf(mn(mxy,y1+9)-.5f);
  if(ix0<0)ix0=0; if(ix1>W-1)ix1=W-1; if(iy0<y0)iy0=y0; if(iy1>y1-1)iy1=y1-1; if(ix0>ix1||iy0>iy1)return;
  double ar=(double)(b->x-a->x)*(c->y-a->y)-(double)(b->y-a->y)*(c->x-a->x); if(fabs(ar)<1e-9)return; float ia=1./ar;
  for(int y=iy0;y<=iy1;y++){float py=y+.5f;for(int x=ix0;x<=ix1;x++){float px=x+.5f;
    float w1=((px-a->x)*(c->y-a->y)-(py-a->y)*(c->x-a->x))*ia,w2=((b->x-a->x)*(py-a->y)-(b->y-a->y)*(px-a->x))*ia,w0=1-w1-w2;
    if(w0<-1e-5f||w1<-1e-5f||w2<-1e-5f)continue; float iz=w0*a->iz+w1*b->iz+w2*c->iz; int k=y*W+x;
    if(iz>zb[k]){zb[k]=iz; if(ib){ib[k]=id; float s=1.f/iz; bb[2*k]=w1*b->iz*s; bb[2*k+1]=w2*c->iz*s;}}}}
}
typedef struct {const P*p;V d,lr,lu,lc;float*sm;const float*ord;const uint8_t*G;} C;
static const float PD[16][2]={{-.33f,-.86f},{.55f,-.70f},{-.90f,-.12f},{.05f,-.30f},{.92f,.05f},{-.42f,.22f},{.38f,.30f},{-.68f,.66f},{.02f,.92f},{.66f,.72f},{-.10f,.48f},{.40f,-.18f},{-.62f,-.50f},{.80f,-.38f},{-.20f,.0f},{.30f,.62f}};
static float shadow(const C*c,V q,float bias,int x,int y){ V e=sub(q,c->lc); float R=c->p->smr,k=SM/(2*R); float u=(dot(e,c->lr)+R)*k,v=(R-dot(e,c->lu))*k,z=dot(e,c->d); if(u<24||v<24||u>SM-25||v>SM-25)return 1; const float*m=c->sm;
  float a0=hsh(x&63,y&63)*6.283f,ca=cosf(a0),sa=sinf(a0); float bs=0,n=0; float sr=.42f*k; if(sr>22)sr=22;
  for(int i=0;i<16;i+=2){float px=PD[i][0]*ca-PD[i][1]*sa,py=PD[i][0]*sa+PD[i][1]*ca; float a=m[(int)(v+py*sr)*SM+(int)(u+px*sr)]; if(a<z-bias){bs+=a;n++;}} if(n<1)return 1;
  float r=cl((z-bs/n)*.055f*k,.9f,22.f); float s=0; for(int i=0;i<16;i++){float px=PD[i][0]*ca-PD[i][1]*sa,py=PD[i][0]*sa+PD[i][1]*ca; float a=m[(int)(v+py*r)*SM+(int)(u+px*r)]; s+=a>z-bias;} return s*(1.f/16); }
// ---- ownership: 1 = paid for (real), 0 = still the bank's (ink on paper)
static inline int room(int i,int j){ if(j>=15)return i>=11?0:1; if(j>=6&&i>=8)return 2; return 3; }
static inline int owned(const C*c,V q,V N,float thr,float*gl){ const P*p=c->p; *gl=0; if(thr<-2.5f)return 0; if(thr<-1.5f)return 1; float a; 
  if(thr>=0){a=p->owned-thr; if(a<=0)return 0; *gl=expf(-a*.22f); return q.y<a*.8f+.05f;}
  float x=q.x+N.x*.2f,z=q.z+N.z*.2f; int i=(int)cl(floorf(x),0,15),j=(int)cl(floorf(z),0,24); a=p->owned-c->ord[j*16+i]; if(a<=0)return 0; if(a<1&&p->partial>0){ *gl=.25f; return x-i<a; } *gl=expf(-a*.22f); return 1; }
static inline float lineset(float h,float gpx,float T,float t){ if(t<=.03f)return 0; float w=gpx*T; if(w<1e-6f)return 0; float lv=log2f(w); float l=floorf(lv),f=lv-l; float s=exp2f(l); float x=h/s; float k=floorf(x+.5f); float d=fabsf(x-k); int odd=((int)k)&1; float hw=.5f*t*(odd?1-f:1+f); float sp=s/gpx; return cl((hw-d)*sp+.5f,0,1)*ss(.03f,.09f,t); }
static inline V inkc(V q,float t){ float u=.5f+.5f*sinf((q.x*.55f+q.z*.8f)*.16f+.6f); V a=v3(.008f,.135f,.155f),b=v3(.060f,.050f,.235f),c=v3(.235f,.030f,.120f); return u<.5f?lerp(a,b,u*2):lerp(b,c,(u-.5f)*2); }
static inline V aces(V x){ x=mul(x,.66f); V r; float*o=(float*)&r,*i=(float*)&x; for(int k=0;k<3;k++)o[k]=cl((i[k]*(2.51f*i[k]+.03f))/(i[k]*(2.43f*i[k]+.59f)+.14f),0,1); return r; }
static V tilecol(int r,int i,int j,float x,float y,float px,float*gl,float*gr){ // painted cement / ceramic tiles, one design per room
  float a=x-.5f,b=y-.5f,r2=sqrtf(a*a+b*b); float aa=mx(px*1.2f,.012f); V c; *gl=.9f; float h=.95f+.10f*hsh(i*7+1,j*13+5);
  #define M_(col,sd) c=lerp(c,col,ss(aa,-aa,sd))
  if(r==0){ c=(i+j)&1?v3(.74f,.80f,.80f):v3(.10f,.42f,.48f); *gl=1.5f; }
  else if(r==2){ c=(i+j)&1?v3(.82f,.66f,.40f):v3(.60f,.17f,.05f); M_(v3(.95f,.86f,.66f),fabsf(a)+fabsf(b)-.13f); *gl=.9f; }
  else if(r==1){ c=v3(.46f,.19f,.07f); int o=(i+j)&1; float s=(o?a:b)*4; float n=floorf(s); c=mul(c,.86f+.28f*hsh((int)n+i*9,j*5+3)); float g=fabsf(s-n-.5f); c=mul(c,1-.35f*ss(.44f,.5f,g)); c=mul(c,1+.10f*sinf((o?b:a)*31+6*sinf(s*2.3f+i))); *gl=.8f; }
  else { c=v3(.90f,.80f,.58f); float ph=atan2f(b,a); float pt=.245f+.105f*cosf(4*ph); M_(v3(.62f,.075f,.05f),r2-pt); M_(v3(.92f,.60f,.10f),r2-pt*.62f); M_(v3(.04f,.30f,.29f),r2-.075f); float cx=.5f-fabsf(a),cy=.5f-fabsf(b); float rc=sqrtf(cx*cx+cy*cy); M_(v3(.04f,.30f,.29f),rc-.23f); M_(v3(.92f,.80f,.55f),rc-.155f); M_(v3(.62f,.075f,.05f),rc-.08f); *gl=1.f; }
  c=mul(c,h); float e=mn(mn(x,1-x),mn(y,1-y)); *gr=ss(.030f+px*.5f,.012f,e); return c; }
static V env(V d){ // soft studio: warm window left, cool sky, pale floor bounce
  float h=d.y; V c=lerp(v3(.50f,.40f,.30f),v3(.62f,.72f,.86f),ss(-.3f,.7f,h)); float w=ss(.80f,.90f,dot(d,nrm(v3(-.55f,.62f,.55f)))); float w2=ss(.90f,.94f,dot(d,nrm(v3(.75f,.5f,.35f)))); return add(c,add(mul(v3(1,.90f,.74f),4.5f*w),mul(v3(.7f,.85f,1),1.6f*w2))); }
static inline V gtex(const C*c,float x,float z,float foot){ const P*p=c->p; float u=(x-p->gx0)*p->gpu,v=(z-p->gz0)*p->gpu; int lev=0; float f=foot*p->gpu; size_t off=0; int w=p->gw,h=p->gh; while(f>1.4f&&lev<5){off+=(size_t)w*h*3;w>>=1;h>>=1;u*=.5f;v*=.5f;f*=.5f;lev++;} u-=.5f;v-=.5f; int i=(int)floorf(u),j=(int)floorf(v); if(i<0||j<0||i>=w-1||j>=h-1)return v3(-1,0,0); float a=u-i,b=v-j; const uint8_t*t=c->G+off+3*((size_t)j*w+i); float o[3]; for(int k=0;k<3;k++){float r=((t[k]*(1-a)+t[3+k]*a)*(1-b)+(t[3*w+k]*(1-a)+t[3*w+3+k]*a)*b)/255.f;o[k]=r*r;} return v3(o[0],o[1],o[2]); }
int render(const P*p,const float*ord,const uint8_t*G,int nv,const float*vp,const float*vn,const float*vuv,const float*vc,const float*vo,const int*vm,int nt,const int*ti,float*out,float*depth){
  int W=p->W,H=p->H,sf=p->ss,ow=W/sf,oh=H/sf; size_t NP=(size_t)W*H; C c; c.p=p;c.ord=ord;c.G=G; c.d=v3(p->sun[0],p->sun[1],p->sun[2]);
  V cam=v3(p->cam[0],p->cam[1],p->cam[2]),R=v3(p->right[0],p->right[1],p->right[2]),U=v3(p->up[0],p->up[1],p->up[2]),F=v3(p->fwd[0],p->fwd[1],p->fwd[2]); float cx=W*.5f,cy=H*.5f;
  V SC=mul(v3(p->sunC[0],p->sunC[1],p->sunC[2]),p->sunI),SK=mul(v3(p->skyC[0],p->skyC[1],p->skyC[2]),p->skyI),BN=v3(p->bnc[0],p->bnc[1],p->bnc[2]);
  c.lr=nrm(cross(c.d,v3(0,1,0)));c.lu=cross(c.lr,c.d);c.lc=v3(p->smc[0],p->smc[1],p->smc[2]); c.sm=malloc(sizeof(float)*SM*SM);
  float*zz=calloc((size_t)SM*SM,4); S*so=malloc(sizeof(S)*(nv+1)); float k=SM/(2*p->smr);
  for(int i=0;i<nv;i++){V e=sub(v3(vp[3*i],vp[3*i+1],vp[3*i+2]),c.lc); so[i].x=(dot(e,c.lr)+p->smr)*k;so[i].y=(p->smr-dot(e,c.lu))*k;so[i].iz=100.f-dot(e,c.d);}
  #pragma omp parallel for schedule(dynamic,1)
  for(int b=0;b<8;b++)for(int t=0;t<nt;t++){int m=vm[ti[3*t]]; if(m==3||m==5||m==20)continue; tri(so+ti[3*t],so+ti[3*t+1],so+ti[3*t+2],0,SM,SM*b/8,SM*(b+1)/8,zz,0,0);}
  for(size_t i=0;i<(size_t)SM*SM;i++)c.sm[i]=zz[i]>0?100.f-zz[i]:1e6f; free(zz);
  for(int i=0;i<nv;i++){V d=sub(v3(vp[3*i],vp[3*i+1],vp[3*i+2]),cam);float z=dot(d,F); if(z<.05f){so[i].iz=-1;continue;} so[i].iz=1/z;so[i].x=cx+p->focal*dot(d,R)/z;so[i].y=cy-p->focal*dot(d,U)/z;}
  float*zb=calloc(NP,4);int*ib=malloc(NP*4);float*bb=malloc(NP*8);memset(ib,0xff,NP*4);
  #pragma omp parallel for schedule(dynamic,1)
  for(int b=0;b<16;b++){int y0=(long)H*b/16,y1=(long)H*(b+1)/16;for(int t=0;t<nt;t++)tri(so+ti[3*t],so+ti[3*t+1],so+ti[3*t+2],t,W,y0,y1,zb,ib,bb);}
  // per-triangle gradients of the two hatch coordinates
  V*g1=malloc(sizeof(V)*(nt+1)),*g2=malloc(sizeof(V)*(nt+1)),*gn=malloc(sizeof(V)*(nt+1));
  for(int t=0;t<nt;t++){int a=ti[3*t],b=ti[3*t+1],e=ti[3*t+2]; V A=v3(vp[3*a],vp[3*a+1],vp[3*a+2]),e1=sub(v3(vp[3*b],vp[3*b+1],vp[3*b+2]),A),e2=sub(v3(vp[3*e],vp[3*e+1],vp[3*e+2]),A); V n=cross(e1,e2); float n2=dot(n,n)+1e-20f; V u1=mul(cross(e2,n),1/n2),u2=mul(cross(n,e1),1/n2); float a1=vuv[2*b+1]-vuv[2*a+1],a2=vuv[2*e+1]-vuv[2*a+1],b1=vuv[2*b]-vuv[2*a],b2=vuv[2*e]-vuv[2*a]; g1[t]=add(mul(u1,a1),mul(u2,a2)); g2[t]=add(mul(u1,b1),mul(u2,b2)); gn[t]=nrm(n);}
  // normals for AO and ink outlines
  float*nb=malloc(NP*12);
  #pragma omp parallel for schedule(static)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){size_t q=(size_t)y*W+x;int id=ib[q];V n; if(id<0){ n=v3(0,1,0); if(p->ground>0){V d=add(add(mul(R,(x+.5f-cx)/p->focal),mul(U,-(y+.5f-cy)/p->focal)),F); if(d.y<-1e-4f){float t=(p->ground-1-cam.y)/d.y; if(t>0)zb[q]=1/t;}} } else {int a=ti[3*id],b=ti[3*id+1],e=ti[3*id+2];float b1=bb[2*q],b2=bb[2*q+1],b0=1-b1-b2; n=nrm(v3(vn[3*a]*b0+vn[3*b]*b1+vn[3*e]*b2,vn[3*a+1]*b0+vn[3*b+1]*b1+vn[3*e+1]*b2,vn[3*a+2]*b0+vn[3*b+2]*b1+vn[3*e+2]*b2)); V d=add(add(mul(R,(x+.5f-cx)/p->focal),mul(U,-(y+.5f-cy)/p->focal)),F); if(dot(n,d)>0)n=mul(n,-1);} nb[3*q]=n.x;nb[3*q+1]=n.y;nb[3*q+2]=n.z;}
  // AO at half output size
  int hd=sf*2,aw=W/hd,ah=H/hd; float*ao=malloc(sizeof(float)*aw*ah),*tm=malloc(sizeof(float)*aw*ah);
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<ah;y++)for(int x=0;x<aw;x++){ int sx=x*hd+hd/2,sy=y*hd+hd/2; size_t q=(size_t)sy*W+sx; float iz=zb[q]; if(iz<=0){ao[y*aw+x]=1;continue;} float z=1/iz; V n=v3(nb[3*q],nb[3*q+1],nb[3*q+2]); V P0=add(cam,mul(add(add(mul(R,(sx+.5f-cx)/p->focal),mul(U,-(sy+.5f-cy)/p->focal)),F),z)); float a0=hsh(x&3,y&3)*6.283f,occ=0; 
    for(int s=0;s<16;s++){ float r=((s+.5f)/16.f); float th=a0+s*2.39996f; float rad=1.7f*r*r+.06f; float hz=1-1.0f*((s*7%16)+.5f)/16.f; float sr=sqrtf(mx(1-hz*hz,0)); V t1=nrm(cross(fabsf(n.y)>.9f?v3(1,0,0):v3(0,1,0),n)),t2=cross(n,t1); V dir=add(add(mul(t1,cosf(th)*sr),mul(t2,sinf(th)*sr)),mul(n,hz)); V q3=sub(add(P0,mul(dir,rad)),cam); float qz=dot(q3,F); if(qz<.1f)continue; int ix=(int)(cx+p->focal*dot(q3,R)/qz),iy=(int)(cy-p->focal*dot(q3,U)/qz); if(ix<0||iy<0||ix>=W||iy>=H)continue; float zi=zb[(size_t)iy*W+ix]; if(zi<=0)continue; float dz=qz-1/zi; if(dz>.02f+.002f*z)occ+=ss(3.2f,.8f,dz); } ao[y*aw+x]=1-occ/16.f; }
  for(int it=0;it<2;it++){
    #pragma omp parallel for
    for(int y=0;y<ah;y++)for(int x=0;x<aw;x++){ size_t q0=(size_t)(y*hd+hd/2)*W+x*hd+hd/2; float z0=zb[q0]>0?1/zb[q0]:1e3f,s=0,w=0; for(int j=-2;j<=1+it;j++)for(int i=-2;i<=1+it;i++){int xx=x+i,yy=y+j; if(xx<0||yy<0||xx>=aw||yy>=ah)continue; size_t q=(size_t)(yy*hd+hd/2)*W+xx*hd+hd/2; float z=zb[q]>0?1/zb[q]:1e3f; float nd=nb[3*q]*nb[3*q0]+nb[3*q+1]*nb[3*q0+1]+nb[3*q+2]*nb[3*q0+2]; float g=expf(-fabsf(z-z0)*4)*mx(nd,.02f); s+=ao[yy*aw+xx]*g;w+=g;} tm[y*aw+x]=s/(w+1e-6f);} float*t=ao;ao=tm;tm=t; }
  float*col=malloc(NP*12),*shc=malloc(NP*4); uint8_t*ink=malloc(NP),*refl=calloc(NP,1); float px1=1/p->focal;
  #pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){ size_t kk=(size_t)y*W+x; V d=add(add(mul(R,(x+.5f-cx)/p->focal),mul(U,-(y+.5f-cy)/p->focal)),F); int id=ib[kk]; V o; ink[kk]=1; float ax=cl((float)x/hd-.5f,0,aw-1.001f),ay=cl((float)y/hd-.5f,0,ah-1.001f); int ai=(int)ax,aj=(int)ay; float fx=ax-ai,fy=ay-aj; float A=(ao[aj*aw+ai]*(1-fx)+ao[aj*aw+ai+1]*fx)*(1-fy)+(ao[(aj+1)*aw+ai]*(1-fx)+ao[(aj+1)*aw+ai+1]*fx)*fy;
    V paper=v3(.875f,.815f,.665f); float grain=1+.022f*(hsh(x/ (2*sf),y/(3*sf))-.5f);
    if(id<0){ if(zb[kk]<=0){ // sky: plain paper with engraved ruling
        float yy=(float)y/H; float t=.30f*ss(.0f,.55f,1-yy)*.6f+.03f; float l=lineset((float)y/sf,1.f/sf,p->Tpx,t); o=lerp(mul(paper,grain),inkc(v3(x*.004f,0,y*.002f),0),l*.55f); ink[kk]=2; }
      else { float z=1/zb[kk]; V q=add(cam,mul(d,z)); float foot=z*px1/mx(-d.y/len(d),.12f); V g=gtex(&c,q.x,q.z,foot); if(g.x<0)g=paper; float sh; { size_t kp=(x&1)?kk-1:kk-W; if(((x+y)&1)&&sf==2&&ib[kp]==id&&zb[kp]>0)sh=shc[kp]; else sh=shadow(&c,q,.05f,x,y); shc[kk]=sh; } float t=cl(.62f*(1-sh)+1.05f*(1-A)-.02f,0,.85f); V N=v3(0,1,0); V dx=sub(mul(R,z*px1),mul(d,dot(N,R)*z*px1/dot(N,d))),dy=sub(mul(U,z*px1),mul(d,dot(N,U)*z*px1/dot(N,d))); V gd=nrm(v3(.8f,0,.6f)); float gp=sqrtf(dot(gd,dx)*dot(gd,dx)+dot(gd,dy)*dot(gd,dy)); float l=lineset(dot(gd,q),gp,p->Tpx,t); o=lerp(mul(g,grain),inkc(q,0),l*.92f); }
      col[3*kk]=o.x;col[3*kk+1]=o.y;col[3*kk+2]=o.z; continue; }
    float z=1/zb[kk]; V q=add(cam,mul(d,z)); int a=ti[3*id],b=ti[3*id+1],e=ti[3*id+2]; float b1=bb[2*kk],b2=bb[2*kk+1],b0=1-b1-b2; V al=v3(vc[3*a]*b0+vc[3*b]*b1+vc[3*e]*b2,vc[3*a+1]*b0+vc[3*b+1]*b1+vc[3*e+1]*b2,vc[3*a+2]*b0+vc[3*b+2]*b1+vc[3*e+2]*b2); V N=v3(nb[3*kk],nb[3*kk+1],nb[3*kk+2]); int m=vm[a]; float h1=vuv[2*a+1]*b0+vuv[2*b+1]*b1+vuv[2*e+1]*b2,h2=vuv[2*a]*b0+vuv[2*b]*b1+vuv[2*e]*b2; float dl=len(d); V rd=mul(d,1/dl); float gl; int own=owned(&c,q,gn[id].y*0==0?N:N,vo[a],&gl); float ndl=-dot(N,c.d); float sh; { size_t kp=(x&1)?kk-1:kk-W; if(((x+y)&1)&&sf==2&&ib[kp]==id)sh=shc[kp]; else sh=ndl>-.1f&&(m!=3)?shadow(&c,add(q,mul(N,.03f)),.045f,x,y):0; shc[kk]=sh; } float foot=z*px1;
    int tr=0,ti_=0,tj=0; float tx=0,ty=0; if(m==20){ ti_=(int)floorf(h2);tj=(int)floorf(h1);tx=h2-ti_;ty=h1-tj; tr=room(ti_<0?0:ti_>15?15:ti_,tj<0?0:tj>24?24:tj); }
    if(!own){ // ---------------- intaglio
      float lum=powf(cl(al.x*.35f+al.y*.5f+al.z*.15f,0,1.2f),.5f); if(m==20)lum=.98f; if(m==3)lum=1.3f; float li=.50f+.62f*mx(ndl,0)*sh+.14f*N.y; float t=1.02f-lum*li*1.06f; t+=.70f*(1-A); int dk=m==2&&lum<.45f; if(dk)t=mx(t,.93f); if(m==3)t=0; if(m==6)t=mul(v3(t,0,0),1).x+.25f*sinf(dot(N,U)*7); t=cl(t,0,.93f);
      V g=gn[id]; float nd=dot(g,d); if(fabsf(nd)<.10f*dl)nd=nd<0?-.10f*dl:.10f*dl; float s=z*px1; V dx=sub(mul(R,s),mul(d,dot(g,R)*s/nd)),dy=sub(mul(U,s),mul(d,dot(g,U)*s/nd));
      float a1=dot(g1[id],dx),a2=dot(g1[id],dy),c1=dot(g2[id],dx),c2=dot(g2[id],dy); float gp1=sqrtf(a1*a1+a2*a2); float H1=h1,GP=gp1; float H2=h1*.62f+h2,GP2=sqrtf((a1*.62f+c1)*(a1*.62f+c1)+(a2*.62f+c2)*(a2*.62f+c2));
      if(m==20){H1=h1*.75f+h2*.66f; GP=sqrtf((a1*.75f+c1*.66f)*(a1*.75f+c1*.66f)+(a2*.75f+c2*.66f)*(a2*.75f+c2*.66f)); H2=h1*.75f-h2*.66f; GP2=GP;}
      float l=lineset(H1,GP,p->Tpx,mn(t,.72f)); if(t>.42f)l=mx(l,lineset(H2,GP2,p->Tpx*1.05f,(t-.42f)*1.25f)); if(dk)l=mx(l,.9f); l=mx(l,.93f*ss(.80f,.90f,t));
      V pp=mul(paper,grain*(.93f+.07f*A)); if(m!=20&&m!=3)pp=lerp(pp,had(pp,v3(.90f,.97f,.95f)),.5f);
      if(m==20){ float u=tx-.5f,v=ty-.5f,r=sqrtf(u*u+v*v),ph=atan2f(v,u); float w=foot/mx(-rd.y,.15f); float fd=cl(1.4f-w/.016f,0,1); float g_=fabsf(sinf((r+.030f*sinf(8*ph))*52.f)); float gl_=ss(.42f,.05f,g_)*ss(.47f,.40f,r)*fd*.42f; V tint=(ti_+tj)&1?v3(.42f,.66f,.62f):v3(.80f,.55f,.52f); pp=lerp(pp,tint,gl_); float eg=mn(mn(tx,1-tx),mn(ty,1-ty)); l=mx(l,.55f*cl((.017f-eg)/w+.8f,0,1)); }
      o=lerp(pp,inkc(q,t),l*.95f); if(m==3)o=pp; }
    else { // ---------------- real
      ink[kk]=0; float ks=.35f,rough=.35f,F0=.04f; float amb=A; V em=v3(0,0,0);
      if(m==20){ float gr; al=tilecol(tr,ti_,tj,tx,ty,foot/mx(-rd.y,.2f),&ks,&gr); al=lerp(al,mul(al,.35f),gr*.8f); rough=.09f; ks*=1-gr; if(N.y>.9f)refl[kk]=1; }
      else if(m==21){ float u=h2/.8f,v=h1/.8f; float fu=u-floorf(u),fv=v-floorf(v); float eg=mn(mn(fu,1-fu),mn(fv,1-fv)); float gr=ss(.05f+foot,.02f,eg); al=lerp(mul(al,.94f+.12f*hsh((int)floorf(u),(int)floorf(v))),v3(.75f,.78f,.76f),gr*.7f); rough=.08f; ks=1.2f*(1-gr); }
      else if(m==1){ks=.75f;rough=.20f;} else if(m==2){ks=2.2f;rough=.06f;} else if(m==5){ks=2.5f;rough=.03f;F0=.08f;} else if(m==6){ks=1;rough=.16f;F0=.6f;} else if(m==8){ks=.12f;rough=.7f; al=mul(al,1+.05f*sinf(h1*120)*cl(1.3f-foot/.012f,0,1));} else if(m==0){ks=.18f;rough=.55f;}
      V Vd=mul(rd,-1); float nv_=mx(dot(N,Vd),0); float wr=m==1?.18f:.05f; float df=cl((ndl+wr)/(1+wr),0,1)*(ndl>0?sh:sh*.7f); V E=add(mul(SC,df),mul(lerp(BN,SK,.5f+.5f*N.y),amb*(.35f+.65f*amb)*1.0f)); 
      E=add(E,mul(had(al,v3(1,.8f,.6f)),.25f*(1-amb))); V sp=v3(0,0,0); if(ndl>0){V h=nrm(sub(Vd,c.d));float ex=2/(rough*rough)-2;sp=mul(SC,sh*ndl*ks*F0*(ex+8)/25.f*powf(mx(dot(N,h),0),ex)); if(sp.x>4)sp=mul(sp,4/sp.x);}
      V rf=sub(rd,mul(N,2*dot(rd,N))); float fr=F0+(1-F0)*powf(1-nv_,5)*.8f; V rr=env(rf);
      if(m==3)o=al; else if(m==6)o=add(mul(had(al,E),.30f),add(sp,mul(had(al,rr),(.35f+.65f*amb)*.95f))); else { o=add(had(al,E),add(sp,mul(rr,mn(ks,1.4f)*fr*(.3f+.7f*amb)*(refl[kk]?.5f:1)))); }
      if(m!=3&&m!=20) o=add(o,mul(had(al,v3(1,.86f,.7f)),.35f*powf(1-nv_,3)*amb));
      if(p->glow>0&&vo[a]>-1.5f) { float g_=gl*p->glow; o=add(mul(o,1-.45f*mn(g_,1)),mul(v3(1.9f,1.15f,.28f),g_)); } }
    col[3*kk]=o.x;col[3*kk+1]=o.y;col[3*kk+2]=o.z; }
  // reflections of the room in the paid-for floor
  float*cr=malloc(NP*12); memcpy(cr,col,NP*12);
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<=H-sf;y+=sf)for(int x=0;x<=W-sf;x+=sf){ int any=0; for(int j=0;j<sf;j++)for(int i=0;i<sf;i++)any|=refl[(size_t)(y+j)*W+x+i]; if(!any)continue; V d=add(add(mul(R,(x+.5f*sf-cx)/p->focal),mul(U,-(y+.5f*sf-cy)/p->focal)),F); size_t k0=(size_t)(y+sf/2)*W+x+sf/2; float z=1/zb[k0]; V q=add(cam,mul(d,z)); V rd=nrm(d); V rf=v3(rd.x,-rd.y,rd.z); float jt=hsh(x,y); V hit=v3(-1,0,0); float st=.12f,t=.05f+st*jt; for(int s=0;s<26;s++){ V w=sub(add(q,mul(rf,t)),cam); float wz=dot(w,F); if(wz<.1f)break; int ix=(int)(cx+p->focal*dot(w,R)/wz),iy=(int)(cy-p->focal*dot(w,U)/wz); if(ix<0||iy<0||ix>=W||iy>=H)break; size_t kq=(size_t)iy*W+ix; float zi=zb[kq]>0?1/zb[kq]:1e4f; if(wz>zi+.02f&&wz<zi+.35f+st){ hit=v3(cr[3*kq],cr[3*kq+1],cr[3*kq+2]); break; } t+=st; st*=1.09f; }
    if(hit.x<0)continue; float fr=.10f+.75f*powf(1-mx(-rd.y,0),4); fr*=ss(6,1,t); for(int j=0;j<sf;j++)for(int i=0;i<sf;i++){ size_t kq=(size_t)(y+j)*W+x+i; if(!refl[kq])continue; V o=v3(col[3*kq],col[3*kq+1],col[3*kq+2]); hit.x=mn(hit.x,1.5f);hit.y=mn(hit.y,1.5f);hit.z=mn(hit.z,1.5f); o=lerp(o,hit,fr*.75f); col[3*kq]=o.x;col[3*kq+1]=o.y;col[3*kq+2]=o.z; } }
  free(cr);
  // tone map the real part, draw ink outlines, resolve
  int ed=(int)(p->edge*sf*.5f+.5f); if(ed<1)ed=1;
  #pragma omp parallel for schedule(dynamic,8)
  for(int oy=0;oy<oh;oy++)for(int ox=0;ox<ow;ox++){ V s=v3(0,0,0);float al=0,dm=0; for(int j=0;j<sf;j++)for(int i=0;i<sf;i++){ int x=ox*sf+i,y=oy*sf+j; size_t q=(size_t)y*W+x; V o=v3(col[3*q],col[3*q+1],col[3*q+2]); if(!ink[q]){ o=aces(o); float g_=o.x*.3f+o.y*.59f+o.z*.11f; o=v3(mx(g_+(o.x-g_)*1.16f,0),mx(g_+(o.y-g_)*1.16f,0),mx(g_+(o.z-g_)*1.16f,0)); al+=1; }
        if(ink[q]){ float e=0; float z0=zb[q]; for(int k_=0;k_<4;k_++){ int xx=x+(k_==0?ed:k_==1?-ed:0),yy=y+(k_==2?ed:k_==3?-ed:0); if(xx<0||yy<0||xx>=W||yy>=H)continue; size_t r=(size_t)yy*W+xx; float z1=zb[r]; if(ib[q]<0&&ib[r]<0)continue; float zd=(z0-z1)/mx(mx(z0,z1),1e-6f); float nd=nb[3*q]*nb[3*r]+nb[3*q+1]*nb[3*r+1]+nb[3*q+2]*nb[3*r+2]; float th=.012f+.05f*(1-fabsf(nb[3*q+1]*U.y+nb[3*q]*U.x)); if(zd<-th*1.5f||zd>th*1.5f)e=1; else if(nd<.55f)e=mx(e,.85f); else if(!ink[r])e=mx(e,.6f); } 
          if(e>0){ float z=z0>0?1/z0:50; V d=add(add(mul(R,(x+.5f-cx)/p->focal),mul(U,-(y+.5f-cy)/p->focal)),F); o=lerp(o,mul(inkc(add(cam,mul(d,z)),0),.75f),e*.93f); } }
        s=add(s,o); dm+=zb[q]; } float iv=1.f/(sf*sf); size_t q=(size_t)oy*ow+ox; out[4*q]=s.x*iv;out[4*q+1]=s.y*iv;out[4*q+2]=s.z*iv;out[4*q+3]=al*iv; depth[q]=1/(dm*iv+1e-6f); }
  free(shc);free(col);free(ink);free(refl);free(nb);free(ao);free(tm);free(g1);free(g2);free(gn);free(zb);free(ib);free(bb);free(so);free(c.sm); return 0; }
