# SCRIPT: 10_RIGHT_ANGLE_AND_LEVELS
# (a) at seam angle k = pi/2 the steps point along two axes only; flipping one sublattice should leave the size alone.
# (b) nested clocks, deeper: how much turn does each level carry, and how far does the first level's bit show in the next step?
import numpy as np
from itertools import product
def off(w,t,k):
    r=np.exp(1j*k/2); c,s=np.cosh(t/2),np.sinh(t/2); a,b=1+0j,0j
    for j,x in enumerate(w):
        if j: a,b=a*r,b/r
        a,b=a*c+b*s*x,a*s*x+b*c
    return 2*np.arcsinh(abs(b))
rng=np.random.default_rng(2)
for k in (np.pi/2,1.0):
    m=0
    for _ in range(500):
        w=rng.choice([-1,1],11); v=w.copy(); v[::2]*=-1; m=max(m,abs(off(w,.7,k)-off(v,.7,k)))
    print('flip every other step, k=%.4f: largest change of offset %.2e'%(k,m))
print('levels: turn chi carried by level l, and split of the next-step offset between the two directions of the innermost word alone')
for t,k in ((0.7,1.0),(0.7,1.3),(0.4,2.0)):
    v=[-1,-1,1]; line=[]
    w=[1]; prev=0; 
    for l in range(1,9):
        # reading the block as (alpha, beta): real-beta block of the level below, chained as v
        if l==1: A,Bm,sc=np.cosh(t/2)+0j,np.sinh(t/2),0.0
        r=np.exp(1j*k/2); a,b=1+0j,0j; lg=0
        for j,x in enumerate(v):
            if j: a,b=a*r,b/r
            a,b=a*A+b*np.conj(Bm*x),a*Bm*x+b*np.conj(A)
            q=abs(a); a/=q; b/=q; lg+=np.log(q)
        # |a|^2-|b|^2 must stay consistent, keep normalised pair (ratio carries everything)
        chi=np.angle(b); A,Bm=a,abs(b); line.append((round(chi,4),round(2*np.arctanh(min(abs(b),1-1e-16)) if abs(b)<1 else np.inf,3)))
    print('  t=%.1f k=%.1f (chi, offset) by level:'%(t,k),line)
