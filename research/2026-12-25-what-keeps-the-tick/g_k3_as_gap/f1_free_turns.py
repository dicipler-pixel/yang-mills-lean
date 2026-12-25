# SCRIPT: F1-FREE-TURNS
# Doors carry turns of a circle or of SU(2) on the complete web. ratio = (cost of triangles)/(cost of best gauge). Always >= k/3 (star count, any fair cost).
# Near the vacuum with squared cost it is k for every direction. How low does it go far away?
import numpy as np, sys
rng=np.random.default_rng(1)
qm=lambda a,b:np.stack([a[...,0]*b[...,0]-(a[...,1:]*b[...,1:]).sum(-1)]+[a[...,0]*b[...,i]+a[...,i]*b[...,0]+a[...,1+(i%3)]*b[...,1+((i+1)%3)]-a[...,1+((i+1)%3)]*b[...,1+(i%3)] for i in (1,2,3)],-1)
cj=lambda a:a*np.array([1,-1,-1,-1.])
nrm=lambda a:a/np.linalg.norm(a,axis=-1,keepdims=True)
# cost (1-w)/2 with w the real part: circle = quaternions with last two entries 0
def setup(k):
    E=[(a,b) for a in range(k) for b in range(a+1,k)]; ix={e:i for i,e in enumerate(E)}
    T=np.array([(ix[(a,b)],ix[(b,c)],ix[(a,c)]) for a in range(k) for b in range(a+1,k) for c in range(b+1,k)]); return np.array(E),T
def regauge(U,E,k,starts,circ):
    full=np.zeros((k,k,4)); full[E[:,0],E[:,1]]=U; full[E[:,1],E[:,0]]=cj(U); best=None
    for s in range(starts):
        g=np.zeros((k,4)); g[:,0]=1
        if s: g=rng.normal(size=(k,4)); 
        if circ: g[:,2:]=0
        g=nrm(g); last=1e9
        for it in range(400):
            for v in range(k):
                m=qm(full[v],g); m[v]=0; h=m.sum(0); r=np.linalg.norm(h)
                if r>1e-12: g[v]=h/r
            if it%10==9:
                w=qm(qm(cj(g[E[:,0]]),U),g[E[:,1]]); D=((1-w[:,0])/2).sum()
                if last-D<1e-12: break
                last=D
        if best is None or D<best[0]-1e-13: best=(D,w)
    return best
def Nc(U,T): 
    a,b,c=U[T[:,0]],U[T[:,1]],cj(U[T[:,2]]); ab=qm(a,b); W=qm(ab,c); return ((1-W[:,0])/2).sum(),(a,b,c)
def run(k,circ,tries,steps=250):
    E,T=setup(k); best=9e9
    for t in range(tries):
        U=rng.normal(size=(len(E),4)); 
        if t%2: U=np.zeros((len(E),4)); U[:,0]=rng.choice([1,-1],size=len(E)); U+=0.1*rng.normal(size=U.shape)
        if circ: U[:,2:]=0
        U=nrm(U); D,U=regauge(U,E,k,4,circ); lr=0.5
        r=Nc(U,T)[0]/D
        for s in range(steps):
            n,(a,b,c)=Nc(U,T); r=n/D
            # gradient of real part of abc by each factor: conj of the rest
            G=np.zeros_like(U); np.add.at(G,T[:,0],cj(qm(b,c))); np.add.at(G,T[:,1],cj(qm(c,a))); np.add.at(G,T[:,2],qm(a,b))
            G=-G/2; G[:,0]+=r/2       # d(N - r D)
            if circ: G[:,2:]=0
            G-=(G*U).sum(-1,keepdims=True)*U
            V=nrm(U-lr*G/ k); D2,V=regauge(V,E,k,1 if s%20 else 4,circ)
            if D2>1e-6 and Nc(V,T)[0]/D2<r-1e-12: U,D=V,D2; lr=min(lr*1.3,4)
            else:
                lr/=2
                if lr<1e-5: break
        D,U=regauge(U,E,k,12,circ); r=Nc(U,T)[0]/D
        if r<best: best=r; keep=(Nc(U,T)[0],D,np.sort((1-qm(qm(U[T[:,0]],U[T[:,1]]),cj(U[T[:,2]]))[:,0])/2))
    return best,keep
for k in (3,4,5,6,7,8):
    for circ in (True,False):
        b,(n,D,h)=run(k,circ,6 if k<7 else 4,150); print('k=%d %-6s lowest ratio %.5f  k/3=%.4f k=%d  N=%.4f D=%.4f  triangles full turned/closed/between %d/%d/%d'%(k,'circle' if circ else 'SU(2)',b,k/3,k,n,D,(h>.999).sum(),(h<.001).sum(),((h>=.001)&(h<=.999)).sum()),flush=True)
