# SCRIPT: d5_clock_shift.py
# Fibre C^r, doors clock and shift^d, rank k. Own minimiser on complex frames. Cases include ones not in the maker's table.
import os
for q in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[q]="1"
import numpy as np
from scipy.optimize import minimize
def run(r,d,k,L,seed):
    C=np.diag(np.exp(2j*np.pi*np.arange(r)/r));S=np.linalg.matrix_power(np.roll(np.eye(r),1,0).astype(complex),d)
    Ux=np.tile(np.eye(r,dtype=complex),(L,1,1));Ux[-1]=C;Uy=np.tile(np.eye(r,dtype=complex),(L,1,1));Uy[-1]=S
    rng=np.random.default_rng(seed)
    def f(v):
        V=(v[:v.size//2]+1j*v[v.size//2:]).reshape(L,L,r,k);Vh=V.conj().swapaxes(-1,-2)
        Si=np.linalg.inv(Vh@V);P=V@Si@Vh
        a=Ux[:,None]@np.roll(P,-1,0)@Ux[:,None].conj().swapaxes(-1,-2)
        b=Uy[None]@np.roll(P,-1,1)@Uy[None].conj().swapaxes(-1,-2)
        E=4*k*L*L-2*np.sum(P.conj()*(a+b)).real
        Q=np.roll(Ux[:,None].conj().swapaxes(-1,-2)@P@Ux[:,None],1,0)+np.roll(Uy[None].conj().swapaxes(-1,-2)@P@Uy[None],1,1)
        G=(a+b+Q)@V@Si;G=-4*(G-P@G);G=G.ravel()
        return E,np.concatenate([G.real,G.imag])
    v=rng.normal(size=2*L*L*r*k)
    for _ in range(2):
        o=minimize(f,v,jac=True,method='L-BFGS-B',options=dict(maxiter=1500,maxfun=2500,ftol=1e-15,gtol=1e-8,maxcor=20));v=o.x
    return o.fun
for r,d,k in [(2,1,1),(3,1,1),(5,2,1),(5,2,2),(7,3,2),(7,3,3),(8,3,3),(8,3,4),(4,2,1),(4,2,3),(6,2,1),(6,4,2),(6,3,2)]:
    al=[sorted(run(r,d,k,L,s) for s in range(8)) for L in (4,5,6)];E=[a[0] for a in al]
    h=np.array([1/16,1/25,1/36]);ext=np.linalg.solve(np.vander(h,3),E)[2]
    x=k*d/r;print((r,d,k),'L=4,5,6:',np.round(E,5),'carried on %.4f'%ext,'4pi*dist %.4f'%(4*np.pi*abs(x-round(x))),'other resting places at L=6 over 4pi',np.unique(np.round(np.array(al[2])/4/np.pi,3)),'distances to whole numbers',np.round(np.sort([abs(x-m) for m in range(-1,k+2)])[:4],3),flush=True)
# record-low ranks against continued fraction denominators
def cf(d,r):
    q0,q1=0,1;a,b=r,d;q=[1]    # d/r=[0;a1,..]
    while b: t=a//b;a,b=b,a-t*b;q0,q1=q1,t*q1+q0;q.append(q1)
    return q
from math import gcd
bad=0;tot=0
for r in range(2,200):
    for d in range(1,r):
        if gcd(r,d)>1: continue
        best=2*r;rec=[]
        for k in range(1,r+1):
            m=(k*d)%r;m=min(m,r-m)
            if m<best: best=m;rec.append(k)
        tot+=1;c=sorted(set(cf(d,r)));bad+= rec!=c
print('record-low ranks = convergent denominators:',tot-bad,'of',tot,'; 3/8:',cf(3,8))
