import os,tl
import cairocffi as cr, numpy as np, cv2
S=96; X0,Z0,WX,WZ=-16,-20,48,64; W,H=WX*S,WZ*S
sf=cr.ImageSurface(cr.FORMAT_RGB24,W,H); c=cr.Context(sf); c.set_source_rgb(.925,.925,.865); c.paint(); c.scale(S,S); c.translate(-X0,-Z0)
TE,IN,PL,OC=(.08,.36,.24),(.20,.27,.25),(.30,.34,.30),(.45,.50,.30)  # green-grey certificate inks
def curve(x,y,col,w=.022,a=1.):
    c.new_path(); c.move_to(x[0],y[0])
    for i in range(1,len(x)): c.line_to(x[i],y[i])
    c.set_source_rgba(*col,a); c.set_line_width(w); c.stroke()
def rosette(cx,cz,R,col,col2,n=12,k=9,a=.8):
    t=np.linspace(0,2*np.pi,1600)
    for i in range(k):
        r=R*(.62+.30*np.sin(n*t+i*2*np.pi/k)*np.cos(3*t*0+0)+.08*np.sin(2*n*t)); curve(cx+r*np.cos(t),cz+r*np.sin(t),col,.026,a)
    for i in range(k):
        r=R*(.30+.17*np.sin((n-4)*t+i*2*np.pi/k)); curve(cx+r*np.cos(t),cz+r*np.sin(t),col2,.022,a)
    for q in (.98,1.02,1.09): curve(cx+R*q*np.cos(t),cz+R*q*np.sin(t),col,.03,a)
# faint waves all over
u=np.linspace(X0,X0+WX,1500)
for i in range(150):
    z=Z0+i*WZ/150; curve(u,z+.55*np.sin(u*.42+i*.11)+.18*np.sin(u*1.3-i*.2),TE if i%2 else PL,.020,.20)
# frame of the note
def band(x0,z0,x1,z1,col,n,amp=.42):
    L=np.hypot(x1-x0,z1-z0); s=np.linspace(0,1,int(L*30)); dx,dz=(x1-x0)/L,(z1-z0)/L
    for k in range(7):
        o=amp*np.sin(s*n*2*np.pi+k*2*np.pi/7); curve(x0+s*(x1-x0)-dz*o,z0+s*(z1-z0)+dx*o,col,.028,.85)
    for o in (-.62,.62,.72,-.72): curve(np.array([x0-dz*o,x1-dz*o]),np.array([z0+dx*o,z1+dx*o]),col,.03,.9)
xa,xb,za,zb=-8.5,24.5,-13,38.5
band(xa,za,xb,za,TE,16);band(xa,zb,xb,zb,TE,16);band(xa,za,xa,zb,IN,25);band(xb,za,xb,zb,IN,25)
for x in (xa,xb):
    for z in (za,zb): rosette(x,z,2.6,PL,TE)
rosette(-4.2,8,2.9,TE,PL,10); rosette(20.2,8,2.9,TE,PL,10); rosette(-4.2,21,2.0,IN,OC,8); rosette(20.2,21,2.0,IN,OC,8)
# plinth round the house
c.set_source_rgba(.05,.30,.33,.95); c.set_line_width(.05)
for o in (.55,.70): c.rectangle(-o,-o,16+2*o,25+2*o); c.stroke()
im=np.frombuffer(sf.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy() # bgr
# lettering, filled with fine ruling like a real engraved title
from ty import mask
def text(s,fam,size,cx,cz,col,fill=.62):
    m=np.pad(mask(s,fam,int(size*S)),20); h,w=m.shape
    er=cv2.erode(m,np.ones((5,5))); edge=np.clip(m-er,0,1); yy=np.arange(h)[:,None]; g=np.linspace(.35,.85,h)[:,None]; rul=(np.abs((yy%9)-4)/4.5<g).astype(np.float32); a=np.clip(edge+er*rul,0,1)
    x=int((cx-X0)*S-w/2);y=int((cz-Z0)*S-h/2); r=im[y:y+h,x:x+w].astype(np.float32); C=np.array(col[::-1])*255; im[y:y+h,x:x+w]=(r*(1-a[...,None]*.92)+C*a[...,None]*.92)
for q in tl.spec.NOTE: text(*q[:5],dict(I=IN,T=TE,P=PL)[q[5]])
cv2.imwrite(tl.D+'/note.png',cv2.resize(im,None,fx=.2,fy=.2,interpolation=cv2.INTER_AREA))
rgb=im[...,::-1]; b=bytearray(); m=rgb.astype(np.uint8)
for l in range(6): b+=np.ascontiguousarray(m).tobytes(); m=cv2.resize(m,(m.shape[1]//2,m.shape[0]//2),interpolation=cv2.INTER_AREA)
np.save(tl.D+'/au/note.npy',np.frombuffer(bytes(b),np.uint8)); print(W,H)
