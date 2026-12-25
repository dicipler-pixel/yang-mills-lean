# SCRIPT: Q2-SIGN-TICK
# Signs on every edge of the complete web, with motion. H = -sum_e X_e + (j/(k-2)) * (odd triangles). Only gauge-invariant states.
# PREDICTION written before the run (large k, mean field): change-over at j = 8/sqrt3 = 4.6188.
#  below it: slowest tick 6 (three edges of a triangle, 2 each).
#  above it: tick 2*sqrt(1/s^2 - 2), s = the root of j*s*sqrt(1-s^2) = 2 with the smaller s; 2*sqrt2 at the change-over.
#  at it: the two pictures trade, and the tick should vanish fast in k.
import numpy as np, scipy.sparse as sp, sys
from scipy.sparse.linalg import eigsh, LinearOperator
from scipy.optimize import minimize_scalar
def sym(k):
    L=open('/tmp/cls%d.txt'%k).read().split('\n'); n=int(L[0]); N=np.zeros(n); r=[];c=[];d=[]
    for i in range(n):
        a=list(map(int,L[i+1].split())); N[i]=a[0]
        for t in range(a[1]): r.append(i);c.append(a[2+2*t]);d.append(a[3+2*t])
    W=sp.csr_matrix((np.array(d,float),(r,c)),shape=(n,n)); M=W.multiply(W.T).sqrt()
    return N,M.tocsr()
def low(N,M,k,j,m=3):
    H=-M+sp.diags(N*j/(k-2))
    if H.shape[0]<400: return np.linalg.eigvalsh(H.toarray())[:m]
    return np.sort(eigsh(H,k=m,which='SA',ncv=60,tol=1e-10)[0])
def full(k):
    # star at point 0 fixed to +; edges among the other k-1 points are the free bits
    P=[(a,b) for a in range(1,k) for b in range(a+1,k)]; ix={p:i for i,p in enumerate(P)}; m=len(P); S=np.arange(1<<m)
    bit=lambda a,b:(S>>ix[(a,b)])&1
    N=np.zeros(1<<m)
    for a,b in P: N+=bit(a,b)
    for a in range(1,k):
        for b in range(a+1,k):
            for c in range(b+1,k): N+=bit(a,b)^bit(b,c)^bit(a,c)
    masks=[1<<i for i in range(m)]+[sum(1<<ix[tuple(sorted((v,u)))] for u in range(1,k) if u!=v) for v in range(1,k)]
    return N,masks,S
def fulllow(N,masks,S,k,j,m=4):
    D=N*j/(k-2)
    def mv(x):
        x=x.ravel(); y=D*x
        for q in masks: y=y-x[S^q]
        return y
    return np.sort(eigsh(LinearOperator((len(S),)*2,matvec=mv,dtype=float),k=m,which='SA',ncv=24,tol=1e-7)[0])
def pred(j):
    if j<8/3**.5: return 6.0
    s=np.linspace(1e-6,2**-.5,200001); f=j*s*np.sqrt(1-s*s)-2; i=np.argmax(f>0); return 2*np.sqrt(1/s[i]**2-2)
if __name__=='__main__':
    js=[0,1,2,3,4,4.6188,5,6,8,12]
    print('sharing j over the k-2 triangles at a door. first tick, names-symmetric states'); print('k   '+' '.join('%8.3f'%j for j in js))
    for k in range(4,11):
        N,M=sym(k); print(k,' ',' '.join('%8.4f'%(lambda e:e[1]-e[0])(low(N,M,k,j)) for j in js),flush=True)
    print('inf ',' '.join('%8.4f'%pred(j) for j in js))
    print('all gauge-invariant states'); 
    for k in range(4,8):
        F=full(k); print(k,' ',' '.join('%8.4f'%(lambda e:e[1]-e[0])(fulllow(*F,k,j)) for j in js),flush=True)
    print('smallest tick over j (names-symmetric)')
    for k in range(4,11):
        N,M=sym(k); f=lambda j:(lambda e:e[1]-e[0])(low(N,M,k,j)); g=np.linspace(2,8,25); v=[f(x) for x in g]; i=int(np.argmin(v))
        r=minimize_scalar(f,bounds=(g[max(i-1,0)],g[min(i+1,24)]),method='bounded',options=dict(xatol=1e-4)); print(k,'j=%.4f tick=%.6f'%(r.x,r.fun),flush=True)
    print('NOT shared: fixed price J=1 a triangle (trap b)'); 
    for k in range(4,11):
        N,M=sym(k); e=low(N,M,k,1.0*(k-2)); print(k,'%.4f'%(e[1]-e[0]))
