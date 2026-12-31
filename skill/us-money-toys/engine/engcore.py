# maths, camera and curves shared by everything
import numpy as np, cv2, re
nrm=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def sm(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def lerp(a,b,t): return np.asarray(a,float)*(1-t)+np.asarray(b,float)*t
def smoother(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x**3*(x*(6*x-15)+10)
def keys(t,ks,ease=True):
    """ks: [(t,val)], monotone cubic (Catmull) through arrays"""
    ts=np.array([k[0] for k in ks],float); vs=np.array([np.atleast_1d(k[1]) for k in ks],float)
    if t<=ts[0]: r=vs[0]
    elif t>=ts[-1]: r=vs[-1]
    else:
        i=np.searchsorted(ts,t)-1; h=ts[i+1]-ts[i]; u=(t-ts[i])/h
        def m(k):
            if k==0 or k==len(ts)-1: return np.zeros_like(vs[0]) if ease else (vs[min(k+1,len(ts)-1)]-vs[max(k-1,0)])/(ts[min(k+1,len(ts)-1)]-ts[max(k-1,0)])
            return (vs[k+1]-vs[k-1])/(ts[k+1]-ts[k-1])
        r=(2*u**3-3*u**2+1)*vs[i]+(u**3-2*u**2+u)*h*m(i)+(-2*u**3+3*u**2)*vs[i+1]+(u**3-u**2)*h*m(i+1)
    return r if len(r)>1 else float(r[0])

def Rx(a):c,s=np.cos(a),np.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(a):c,s=np.cos(a),np.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(a):c,s=np.cos(a),np.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def TM(R=np.eye(3),p=(0,0,0)): M=np.eye(4);M[:3,:3]=R;M[:3,3]=p;return M

def look(p,t,roll=0.,up=(0,1.,0)):
    p=np.asarray(p,float);f=nrm(np.asarray(t,float)-p); r=nrm(np.cross(f,up)); u=np.cross(r,f); c,s=np.cos(roll),np.sin(roll); return p,r*c+u*s,u*c-r*s,f

