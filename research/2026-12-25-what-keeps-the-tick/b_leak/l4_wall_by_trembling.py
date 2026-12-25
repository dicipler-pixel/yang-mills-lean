# SCRIPT: l4_wall_by_trembling.py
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
print('no cancel'); 
for R,h in ((3,.12),(5,.12),(8,.12),(12,.12),(8,.18)): e=lo(R,h); print(R,h,np.round(e,5),'tick',round(e[1]-e[0],5))
print('cancelled partner');
for R,h in ((3,.15),(5,.15),(8,.15),(12,.15)): e=lo(R,h,opp=True); print(R,h,np.round(e,5),'tick',round(e[2]-e[0],5),'x R^2',round((e[2]-e[0])*R*R,3))
print('take away share c of the shaking')
for c in (.5,.8,.9,1.,1.1):
    r=[]
    for R in (5,8,12,16): e=lo(R,.15,c=c); r.append((round(e[0],4),round(e[1]-e[0],5)))
    print(c,r,flush=True)
