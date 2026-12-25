# SCRIPT: l6_sheet_and_check.py
# (1) the swings on small sheets. (2) kicked row checked another way: one long closed row, watch a reading fade.
import numpy as np, time, sys
from scipy.sparse.linalg import eigsh, LinearOperator
from scipy.linalg import expm
from l5_row_of_swings import local
t0=time.time()
def sheet(a,b,odd,d,w):
    N=a*b; loc=local(d,w); sh=(d,)*N
    bonds=[(i*b+j,i*b+j+1) for i in range(a) for j in range(b-1)]+[(i*b+j,(i+1)*b+j) for i in range(a-1) for j in range(b)]
    app=lambda A,v,i: np.moveaxis(np.tensordot(A,v,(1,i)),0,i)
    def mv(v):
        v=v.reshape(sh); y=0
        X={}
        for i in range(N): y=y+app(loc[1 if i in odd else 0][0],v,i); X[i]=app(loc[1 if i in odd else 0][1],v,i)
        for i,j in bonds: y=y+app(loc[1 if j in odd else 0][1],X[i],j)
        return y.ravel()
    v0=np.zeros(sh); v0[(0,)*N]=1
    return eigsh(LinearOperator((d**N,)*2,matvec=mv,dtype=float),1,which='SA',tol=1e-6,ncv=8,v0=v0.ravel(),return_eigenvectors=False)[0]
print('sheet, basis d, lowest per room, tick corner odd, tick middle-ish odd')
for a,b,ds in ((1,3,(6,9)),(2,2,(6,9)),(2,3,(5,)),(3,3,(3,4))):
    for d in ds:
        e0=sheet(a,b,(),d,1.9); print((a,b),d,round(e0/(a*b),4),round(sheet(a,b,(0,),d,1.9)-e0,4),round(sheet(a,b,((a//2)*b+b//2,),d,1.9)-e0,4),round(time.time()-t0),flush=True)
S=[np.eye(2),np.array([[0,1],[1,0]]),np.diag([1,-1])]
L=16; rng=np.random.default_rng(1); s=1-2*((np.arange(2**L)[:,None]>>np.arange(L))&1).astype(np.int8)
Zs=s.sum(1).astype(float); ZZ=(s*np.roll(s,1,1)).sum(1).astype(float); del s
ph=np.exp(-1j*.7*ZZ); u=expm(-1j*(.9*S[1]+.8*S[2]))
def step(v):
    v=(ph*v).reshape(-1)
    for i in range(L): v=v.reshape(2**i,2,-1); v=np.stack([u[0,0]*v[:,0]+u[0,1]*v[:,1],u[1,0]*v[:,0]+u[1,1]*v[:,1]],1)
    return v.reshape(-1)
for nm,A in (('sum Z',Zs),('sum ZZ',ZZ)):
    C=np.zeros(15)
    for sd in range(24):
        v=rng.normal(size=2**L)+1j*rng.normal(size=2**L); v/=np.linalg.norm(v); w=A*v
        for k in range(15): C[k]+=np.vdot(v,A*w).real/L/24; v=step(v); w=step(w)
    print(nm,'closed row of 16, C(t)',np.round(C,5)); print('  fade rate over 4 kicks',np.round(np.log(abs(C[:-4]/C[4:]))/4,3),round(time.time()-t0),flush=True)
