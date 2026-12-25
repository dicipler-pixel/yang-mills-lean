# SCRIPT: l5_row_of_swings.py
# Row of N swings, H = sum p_i^2 + sum x_i^2 x_{i+1}^2. No mass, no box, coupling 1, two neighbours at most.
# Every x_i -> -x_i is a symmetry, so each room is even or odd for good. Tick a: one room odd. Tick b: next level with all even.
import numpy as np, sys, time
from scipy.sparse.linalg import eigsh, LinearOperator
def local(d,w,c=0.):
    m=4*d+60; a=np.diag(np.sqrt(np.arange(1,m)),1); x=(a+a.T)/np.sqrt(2*w); p=(a-a.T)*np.sqrt(w/2); 
    X2=x@x; K=-(p@p)*-1; K=-(p@p) 
    out=[]
    for par in (0,1):
        i=np.arange(par,2*d,2); out.append((K[np.ix_(i,i)]*1.0,X2[np.ix_(i,i)]))
    return out
def dmrg(N,odd,d,w,D,sweeps=8,orth=(),seed=0):
    loc=local(d,w); rng=np.random.default_rng(seed)
    Ws=[]
    for i in range(N):
        h,x2=loc[1 if i in odd else 0]; W=np.zeros((3,3,d,d)); W[0,0]=W[2,2]=np.eye(d); W[0,1]=x2; W[1,2]=x2; W[0,2]=h; Ws.append(W)
    M=[]; 
    for i in range(N):
        l=min(D,d**min(i,N-i,6)); r=min(D,d**min(i+1,N-i-1,6)); A=rng.normal(size=(l,d,r))*.02; A[0,0,0]=1; M.append(A)
    for i in range(N-1,0,-1):
        l,_,r=M[i].shape; q,R=np.linalg.qr(M[i].reshape(l,-1).T); M[i]=q.T.reshape(-1,d,r); M[i-1]=np.einsum('abc,dc->abd',M[i-1],R)
    L=[None]*(N+1); Rr=[None]*(N+1); L[0]=np.zeros((1,3,1)); L[0][0,0,0]=1; Rr[N]=np.zeros((1,3,1)); Rr[N][0,2,0]=1
    ov=[[np.ones((1,1))]+[None]*N for _ in orth]; ovR=[[None]*N+[np.ones((1,1))] for _ in orth]
    def goR(i):
        T=np.tensordot(M[i],Rr[i+1],(2,0)); T=np.einsum('asWb,vWst->atvb',np.einsum('aswb->aswb',T),Ws[i],optimize=True); Rr[i]=np.einsum('atvb,ctb->avc',T,M[i],optimize=True)
        for q,o in enumerate(orth): ovR[q][i]=np.einsum('asb,csd,bd->ac',M[i],o[i],ovR[q][i+1],optimize=True)
    def goL(i):
        T=np.einsum('avc,asb->vcsb',L[i],M[i],optimize=True); T=np.einsum('vcsb,vwst->cbwt',T,Ws[i],optimize=True); L[i+1]=np.einsum('cbwt,ctd->bwd',T,M[i],optimize=True)
        for q,o in enumerate(orth): ov[q][i+1]=np.einsum('ac,asb,csd->bd',ov[q][i],M[i],o[i],optimize=True)
    for i in range(N-1,0,-1): goR(i)
    E=None
    for sw in range(sweeps):
        for dr in (1,-1):
            for i in (range(N-1) if dr==1 else range(N-1,0,-1)):
                sh=M[i].shape; A=L[i];B=Rr[i+1];W=Ws[i]
                pen=[np.einsum('ac,csd,bd->asb',ov[q][i],o[i],ovR[q][i+1],optimize=True).ravel() for q,o in enumerate(orth)]
                AW=np.einsum('avc,vwst->acwst',A,W,optimize=True)
                def mv(v):
                    T=np.tensordot(v.reshape(sh),B,(2,0)); y=np.einsum('acwst,aswd->ctd',AW,T,optimize=['einsum_path',(0,1)]).ravel()
                    for q in pen: y=y+40*q*(q@v.ravel())
                    return y
                n=int(np.prod(sh))
                if n<40: H=np.array([mv(e) for e in np.eye(n)]); e,v=np.linalg.eigh((H+H.T)/2); E=e[0]; v=v[:,0]
                else: e,v=eigsh(LinearOperator((n,n),matvec=mv,dtype=float),1,which='SA',v0=M[i].ravel(),ncv=6,tol=1e-7); E=e[0]; v=v[:,0]
                v=v.reshape(sh)
                if dr==1: q,R=np.linalg.qr(v.reshape(-1,sh[2])); M[i]=q.reshape(sh[0],d,-1); M[i+1]=np.tensordot(R,M[i+1],(1,0)); goL(i)
                else: q,R=np.linalg.qr(v.reshape(sh[0],-1).T); M[i]=q.T.reshape(-1,d,sh[2]); M[i-1]=np.tensordot(M[i-1],R,(2,1)); goR(i)
    return E,M
if __name__=='__main__':
    t=time.time(); 
    print('two rooms, grid gave 1.10822, tick 1.27039'); 
    for d,w in ((8,1.),(14,1.),(22,1.)): e0=dmrg(2,(),d,w,d)[0]; e1=dmrg(2,(0,),d,w,d)[0]; print(d,w,round(e0,5),round(e1-e0,5))
    print('N, basis d, bond D, lowest per room, tick a (middle odd), tick a (end odd), tick b (all even)')
    for N,d,D in ((4,10,10),(4,16,16),(8,10,10),(8,16,14),(16,10,10),(16,14,14),(32,10,10),(64,10,10)):
        e0,M=dmrg(N,(),d,1.6,D,4); e1=dmrg(N,(N//2,),d,1.6,D,4)[0]; e2=dmrg(N,(0,),d,1.6,D,4)[0]; b=dmrg(N,(),d,1.6,D,8,[M],1)[0] if N<=32 else np.nan
        print(N,d,D,round(e0/N,5),round(e1-e0,5),round(e2-e0,5),round(b-e0,5),round(time.time()-t),flush=True)
