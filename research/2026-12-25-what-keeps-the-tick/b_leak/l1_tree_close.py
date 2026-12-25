# SCRIPT: l1_tree_close.py
# Leaks at the ends of a line, at the leaves of a binary tree, and what is left when the tree is closed again.
# tick = lowest eigenvalue of the Laplacian (lowest nonzero one when nothing leaks out).
import numpy as np, scipy.sparse as sp, sys
from scipy.sparse.linalg import eigsh
rng=np.random.default_rng(3)
def lap(n,e):
    e=np.array(e); a=sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)).tocsr(); a=a+a.T
    return sp.diags(np.asarray(a.sum(1)).ravel())-a
def low(L,k=2,shift=True):
    n=L.shape[0]
    if n<900: return np.sort(np.linalg.eigvalsh(L.toarray()))[:k]
    if shift: return np.sort(eigsh(L.tocsc(),k,sigma=-1e-7,which='LM',return_eigenvectors=False))
    m=7.0; v=eigsh(m*sp.eye(n)-L,k,which='LA',tol=1e-7,return_eigenvectors=False); return np.sort(m-v)
fl=3-2*np.sqrt(2)
print('endless binary tree floor 3-2sqrt2 =',fl)
print('LINE: closed ends | s=1 at two ends | s=0.1 in every room')
for n in (50,200,800):
    P=lap(n,[(i,i+1) for i in range(n-1)]); d=np.zeros(n); d[[0,-1]]=1
    print(n,low(P)[1],low(P+sp.diags(d))[0],low(P+.1*sp.eye(n))[0])
def tree(D):
    n=2**(D+1)-1; return n,[((i-1)//2,i) for i in range(1,n)],np.arange(2**D-1,n)
print('TREE leaking s at each leaf; exact endless value E=1+s-2/(2-s) for s<2-sqrt2, else the floor')
for s in (0,.01,.1,.3,.5858,1.,2.):
    r=[]
    for D in (6,9,12,14):
        n,e,lf=tree(D); d=np.zeros(n); d[lf]=s; r.append(low(lap(n,e)+sp.diags(d),2)[1 if s==0 else 0])
    print(s,np.round(r,6),'exact',round(1+s-2/(2-s),6) if s<2-2**.5 else round(fl,6))
def rev(D): 
    j=np.arange(2**D); r=np.zeros_like(j)
    for b in range(D): r|=((j>>b)&1)<<(D-1-b)
    return r
def closed(D,how,f=0):
    n,e,lf=tree(D); m=len(lf)
    if how=='order': o=np.arange(m)
    if how=='bitrev': o=rev(D)
    if how=='random': o=rng.permutation(m)
    if how=='part':
        o=np.arange(m); w=rng.choice(m,max(2,int(f*m)),replace=False); o[w]=o[rng.permutation(w)]
    q=lf[o]; return n,e+[(q[i],q[(i+1)%m]) for i in range(m)]
print('TREE CLOSED AGAIN (leaves joined in one ring). D, rooms, tick')
for how in ('order','bitrev','random'):
    for D in (6,8,10,12,14):
        n,e=closed(D,how); L=lap(n,e); print(how,D,n,low(L,2,how=='order')[1])
print('mirror copy glued leaf to leaf')
for D in (6,8,10,12):
    n,e,lf=tree(D); m=2**D-1; e2=e+[(a+n,b+n if b<m else b) for a,b in e]; k=2*n
    A=lap(k,e2).tocsr(); keep=np.r_[np.arange(n),n+np.arange(m)]; print('mirror',D,low(A[keep][:,keep],2)[1])
print('PART SHUFFLE: share f of the leaves shuffled, D=8,10,12,14')
for f in (.02,.05,.1,.2,.5):
    r=[]
    for D in (8,10,12,14):
        n,e=closed(D,'part',f); r.append(low(lap(n,e),2,D<=12)[1])
    print(f,np.round(r,5))
