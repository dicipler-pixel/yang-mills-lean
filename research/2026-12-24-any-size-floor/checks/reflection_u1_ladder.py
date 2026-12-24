# SCRIPT: break_C_ladder.py   U(1), 4x1 open squares, lines from the left edge; is the last step really larger?
# KILL (fixed before): if the increase disappears as the cutoff K grows, the off-centre example does not extend to U(1).
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
def E(nx,K,lam,R):
    k=2*K+1; d=np.arange(-K,K+1.); I=sp.identity(k); 
    def op(A,a):
        r=sp.identity(1)
        for b in range(nx): r=sp.kron(r,A if a==b else I,format='csr')
        return r
    D=[op(sp.diags(d),a) for a in range(nx)]; one=sp.identity(k**nx,format='csr'); H=0*one
    for a in range(nx): H=H+(D[a]+(one if a<R else 0*one))**2+D[a]**2        # bottom link carries the line, top link
    H=H+D[0]**2+D[-1]**2
    for a in range(nx-1): H=H+(D[a]-D[a+1])**2
    for a in range(nx): H=H-lam/2*op(sp.diags([np.ones(k-1)]*2,[1,-1]),a)
    return sl.eigsh(H.tocsr(),k=1,which='SA',tol=1e-12)[0][0]
for lam in (1.,2.,3.,5.):
    for K in (2,3,4,5):
        e=[E(4,K,lam,R) for R in range(5)]; print(lam,K,np.round(np.diff(e),7))
