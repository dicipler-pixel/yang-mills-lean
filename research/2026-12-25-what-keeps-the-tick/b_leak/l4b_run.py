# SCRIPT: l4b_run.py (last step c to 1)
# Two swings: H = p_x^2 + p_y^2 + x^2 y^2 - c(|x|+|y|).  Endless valleys, no mass. Box half-width R only for computing.
# opp: the partner version p^2 + x^2 y^2 + x sz + y sx, whose shaking cancels.
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
def ops(R,h):
    n=int(2*R/h); x=(np.arange(n)+.5)*2*R/n-R; h=x[1]-x[0]
    K=sp.diags([np.full(n,5/2),np.full(n-1,-4/3),np.full(n-1,-4/3),np.full(n-2,1/12),np.full(n-2,1/12)],[0,1,-1,2,-2])/h**2
    return x,K
def lo(R,h,c=0,opp=False,k=6):
    x,K=ops(R,h); n=len(x); I=sp.eye(n); X,Y=np.meshgrid(x,x,indexing='ij'); X=X.ravel();Y=Y.ravel()
    H=sp.kron(K,I)+sp.kron(I,K)+sp.diags(X**2*Y**2-c*(abs(X)+abs(Y)))
    if opp: H=sp.bmat([[H+sp.diags(X),sp.diags(Y)],[sp.diags(Y),H-sp.diags(X)]])
    return np.sort(eigsh(H.tocsc(),k,sigma=(-.3 if opp else -1.5-3*c),which='LM',return_eigenvectors=False))

for c in (.95,1.,1.05):
    for R in (5,8,12): e=lo(R,.2,c=c); print(c,R,np.round(e,4),'tick',round(e[1]-e[0],4),flush=True)
# one room, wall |x| + the leak squared 1/(8x^2): levels of p^2+|x|(+1/8x^2)
x,K=ops(14,.01); n=len(x)
for nm,V in (('|x| only',abs(x)),('|x|+1/(8x^2)',abs(x)+1/(8*x*x))): print(nm,np.round(np.sort(eigsh((K+sp.diags(V)).tocsc(),4,sigma=0,return_eigenvectors=False)),4))
