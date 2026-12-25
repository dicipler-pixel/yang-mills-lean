# SCRIPT: b7_check.py
# two rooms in three directions, growing room set, against the path run; settles full-space 1.55 against paths 1.45 for the odd end room
import numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator
from b4_row3d import raw, M
def two(a,b,target,k=1):
    P,Q,l,_=a; P2,Q2,l2,_=b; n=(len(l),len(l2)); mask=(l[:,None]^l2[None])==target
    A=np.einsum('ab,bij->aij',M,Q2)
    def mv(v):
        v=v.reshape(n)*mask; return ((P@v+v@P2+sum(Q[i]@v@A[i] for i in range(6)))*mask).ravel()
    return np.sort(eigsh(LinearOperator((n[0]*n[1],)*2,mv,dtype=float),k=k,which='SA',v0=(np.random.default_rng(0).normal(size=n)*mask).ravel(),tol=1e-6,ncv=30)[0])
for Nm in (6,8,10,12,14):
    for w in (1.5,2.0):
        E=raw(0,Nm,w);O=raw(1,Nm+1,w); g=two(E,E,0,2); q=two(E,E,6); d=two(O,E,4)
        print(Nm,w,len(E[2]),'E0 %.5f end-odd %.5f turn %.5f plain %.5f'%(g[0],d[0]-g[0],q[0]-g[0],g[1]-g[0]),flush=True)
