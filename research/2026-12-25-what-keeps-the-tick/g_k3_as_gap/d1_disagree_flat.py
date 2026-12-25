# SCRIPT: D1-DISAGREE-FLAT
# Flat triangle mesh, L x L, closed round. SU(2) on every door as a BACKGROUND (put in by hand: trap a). Slowest small swing around it.
#  'turn only' : misfit^2 carried by the background + gauge directions stiffened.   'true': full second variation of the triangle price.
# The flat mesh reads cos 60 = 1/2 in every neighbourhood: floor 0. Do disagreeing doors push the reading under 1/2, and does the floor then stay?
import numpy as np, scipy.sparse as sp, sys
from scipy.sparse.linalg import eigsh
sys.path.insert(0,'.'); from w1_tight_webs import flat
s=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def ex(v): 
    r=np.linalg.norm(v,axis=-1)[:,None,None]; return np.cos(r)*np.eye(2)+1j*np.sinc(r/np.pi)*np.einsum('ni,iab->nab',v,s)
Ad=lambda U:np.real(np.einsum('iab,nbc,jcd,nad->nij',s,U,s,U.conj()))/2
def ops(L,v):
    d0,d1=flat(L,2); ne=d0.shape[0]; U=ex(v); d1=d1.tocsr()
    d0c=d0.tocoo(); src=np.zeros(ne,int); dst=np.zeros(ne,int); src[d0c.row[d0c.data<0]]=d0c.col[d0c.data<0]; dst[d0c.row[d0c.data>0]]=d0c.col[d0c.data>0]
    nt=d1.shape[0]; T=np.zeros((nt,3),int)
    for t in range(nt):
        ii=d1.indices[d1.indptr[t]:d1.indptr[t+1]]; dd=d1.data[d1.indptr[t]:d1.indptr[t+1]]; c=ii[dd<0][0]; p=ii[dd>0]
        T[t]=(p[0],p[1],c) if src[p[0]]==src[c] and dst[p[0]]==src[p[1]] else (p[1],p[0],c)
    W=U[T[:,0]]@U[T[:,1]]@U[T[:,2]].conj().transpose(0,2,1); w0=np.real(np.trace(W,axis1=1,axis2=2))/2; w=np.stack([np.real(np.trace(-1j*W@s[i],axis1=1,axis2=2))/2 for i in range(3)],1)
    B=[np.tile(np.eye(3),(nt,1,1)),Ad(U[T[:,0]]),-Ad(W)]
    I3=np.arange(3)
    def blk(rows,cols,M,shape): r=(3*rows[:,None,None]+I3[None,:,None]+0*M).astype(int).ravel(); c=(3*cols[:,None,None]+I3[None,None,:]+0*M).astype(int).ravel(); return sp.csr_matrix((M.ravel(),(r,c)),shape=shape)
    X=[blk(np.arange(nt),T[:,i],B[i],(3*nt,3*ne)) for i in range(3)]
    D1=X[0]+X[1]+X[2]; G=blk(np.arange(ne),src,np.tile(np.eye(3),(ne,1,1)),(3*ne,3*L*L))+blk(np.arange(ne),dst,-Ad(U),(3*ne,3*L*L))
    eps=np.zeros((3,3,3)); 
    for a,b,c in((0,1,2),(1,2,0),(2,0,1)): eps[a,b,c]=1;eps[b,a,c]=-1
    K=blk(np.arange(nt),np.arange(nt),np.einsum('ni,iab->nab',w,eps),(3*nt,3*nt)) # x.K.y = w.(x cross y)
    C=sum(X[i].T@K@X[j] for i in range(3) for j in range(i+1,3)); H=D1.T@sp.diags(np.repeat(w0,3))@D1-(C+C.T)
    return D1.T@D1+G@G.T, H+G@G.T, (1-w0).mean(),(G.T@G)
def lo(A):
    from scipy.linalg import eigh
    return eigh(A.toarray(),eigvals_only=True,subset_by_index=[0,0])[0]
rng=np.random.default_rng(3)
def bg(kind,a,L,ne):
    d=np.tile(np.arange(3),ne//3) # order of the three directions inside flat()
    if kind=='agree': return a*np.array([[0,0,1.],[0,0,1.],[0,0,0]])[d]
    if kind=='disagree': return a*np.array([[1.,0,0],[0,1.,0],[1/2**.5,0,1/2**.5]])[d]
    if kind=='random': v=rng.normal(size=(ne,3)); return a*v/np.linalg.norm(v,axis=1)[:,None]
print('kind, strength a, L, price per triangle, floor(turn only), floor(true)')
for kind in('agree','disagree','random'):
    for a in (0.2,0.4,0.8):
        for L in (4,8,12,16):
            ne=3*L*L; A,H,p,_=ops(L,bg(kind,a,L,ne)); print('%-9s a=%.1f L=%2d price %.5f turn-only %.5f  true %.5f'%(kind,a,L,p,lo(A),lo(H)),flush=True)
