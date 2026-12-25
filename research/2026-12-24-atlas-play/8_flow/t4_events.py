# SCRIPT: t4_events.py
# Let a field of flux 3/2 (w^3) or a wild one relax between turning doors. Look just before and just after each event.
import sys; sys.path.insert(0,'../8_flow')
import numpy as np
from t2_exact import field,nvec,rolln,E
def tri(a,b,c):
    return 2*np.arctan2(np.sum(a*np.cross(b,c),-1),1+np.sum(a*b,-1)+np.sum(b*c,-1)+np.sum(c*a,-1))
def faces(n):
    x=rolln(n,0); y=rolln(n,1); z=rolln(x,1); return tri(n,x,z)+tri(n,z,y)       # solid angle per face
def back(n,ax):
    q=np.roll(n,1,ax).copy()
    if ax==0:q[0]*=np.array([-1,-1,1])
    else:q[:,0]*=np.array([1,-1,-1])
    return q
def run(n,T,dt=.1,tag=''):
    ev=[];hist=[];q0=None;prev=None
    for t in range(T):
        f=faces(n); q=f.sum()/(4*np.pi); e=E(n); b=np.max(abs(f))
        if q0 is not None and abs(q-q0)>.4: ev.append((t,round(q0,3),round(q,3),prev,(round(e,4),round(b/(2*np.pi),3))))
        q0=q; prev=(round(e,4),round(b/(2*np.pi),3)); hist.append(e)
        h=rolln(n,0)+rolln(n,1)+back(n,0)+back(n,1); n=n+dt*(h-n*np.sum(n*h,-1,keepdims=True)); n/=np.linalg.norm(n,axis=-1,keepdims=True)
        if t>200 and hist[-200]-e<1e-9: break
    return n,ev,hist,q0
if __name__=='__main__':
    print('event = (step, flux before, flux after, (E, largest face as part of a full sphere half) before, after)')
    for L in (8,12,16,24):
        for p in (3,5):
            w,_=field(L,L,p,sh=(.31,.17)); rng=np.random.default_rng(1); n=nvec(w); n=n+.02*rng.normal(size=n.shape); n/=np.linalg.norm(n,axis=-1,keepdims=True)
            n,ev,h,q=run(n,60000); print('L',L,'start w^%d'%p,'E0 %.4f'%h[0],'end E %.5f flux %.3f'%(h[-1],q),'steps',len(h),'events',ev,flush=True)
    ends={}
    for s in range(40):
        rng=np.random.default_rng(100+s); n=rng.normal(size=(12,12,3)); n/=np.linalg.norm(n,axis=-1,keepdims=True)
        n,ev,h,q=run(n,20000); key=(round(h[-1],4),round(q,2)); ends[key]=ends.get(key,0)+1
    print('40 wild starts L=12, resting places (E,flux):count',ends)
