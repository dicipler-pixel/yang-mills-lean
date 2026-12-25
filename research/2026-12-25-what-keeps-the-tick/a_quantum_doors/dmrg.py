# SCRIPT: dmrg.py   small two-site matrix product code for spin one-half rooms, any bond list, several levels
import numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator
Sx=np.array([[0,.5],[.5,0]]);Sy=np.array([[0,-.5],[.5,0]]) # Sy here = -i*(true), real; true SySy = -Sy Sy
Sz=np.diag([.5,-.5]);I2=np.eye(2)
def mpo(N,B,J=1.):
    # channels: (site i, axis a) alive from i+1 until last partner
    from collections import defaultdict
    part=defaultdict(lambda:defaultdict(float))
    for i,j,r in B:
        if i>j:i,j=j,i
        for a in range(3): part[(i,a)][j]+=J*r[a]*(-1 if a==1 else 1)
    for k in list(part):
        part[k]={j:c for j,c in part[k].items() if abs(c)>1e-14}
        if not part[k]: del part[k]
    ops=[Sx,Sy,Sz];last={k:max(v) for k,v in part.items()}
    ch=[[k for k in part if k[0]<=n<last[k]] for n in range(N)]  # alive on bond n|n+1
    W=[]
    for n in range(N):
        L=[] if n==0 else ch[n-1];R=ch[n] if n<N-1 else []
        w=np.zeros((len(L)+2,len(R)+2,2,2));w[0,0]=I2;w[-1,-1]=I2
        ri={k:m+1 for m,k in enumerate(R)}
        for k in R:
            if k[0]==n:w[0,ri[k]]=ops[k[1]]
        for m,k in enumerate(L):
            if k in ri:w[m+1,ri[k]]=I2
            if n in part[k]:w[m+1,-1]=part[k][n]*ops[k[1]]
        if n==0:w=w[:1]
        if n==N-1:w=w[:,-1:]
        W.append(w)
    return W
def dmrg(W,chi=60,sweeps=8,prev=(),pen=20.,seed=0,noise=1e-4):
    N=len(W);rng=np.random.default_rng(seed)
    D=[1]+[min(8,2**min(n,N-n)) for n in range(1,N)]+[1]
    A=[rng.normal(size=(D[n],2,D[n+1])) for n in range(N)]
    for n in range(N-1,0,-1):
        q,r=np.linalg.qr(A[n].reshape(D[n],-1).T);A[n]=q.T.reshape(-1,2,D[n+1]);D[n]=A[n].shape[0];A[n-1]=np.tensordot(A[n-1],r.T,1)
    A[0]/=np.linalg.norm(A[0])
    gL=lambda E,a,w:np.einsum('xwy,xsu->wysu',E,a).transpose(1,0,2,3) if 0 else None
    def left(E,a,w,b):
        t=np.tensordot(E,b,(2,0)) # x w s v
        t=np.tensordot(t,w,([1,2],[0,3])) # x v w' s'
        return np.tensordot(a,t,([0,1],[0,3])).transpose(0,2,1)
    def right(E,a,w,b):
        t=np.tensordot(b,E,(2,2)) # y s x' w'
        t=np.tensordot(t,w,([1,3],[3,1])) # y x' w s'
        return np.tensordot(a,t,([1,2],[3,1])).transpose(0,2,1)
    one=[np.ones((1,1,1,1))*0+np.eye(2)[None,None] for _ in range(N)]
    R=[None]*(N+1);Lx=[None]*(N+1);R[N]=np.ones((1,1,1));Lx[0]=np.ones((1,1,1))
    for n in range(N-1,1,-1):R[n]=right(R[n+1],A[n],W[n],A[n])
    PR=[[None]*(N+1) for _ in prev];PL=[[None]*(N+1) for _ in prev]
    for p,B in enumerate(prev):
        PR[p][N]=np.ones((1,1));PL[p][0]=np.ones((1,1))
        for n in range(N-1,1,-1):PR[p][n]=np.einsum('asb,csd,bd->ac',A[n],B[n],PR[p][n+1],optimize=True)
    e=0
    for sw in range(sweeps):
        cx=min(chi,20*2**sw)
        for d in (0,1):
            for n in (range(N-1) if d==0 else range(N-2,-1,-1)):
                th=np.tensordot(A[n],A[n+1],1);sh=th.shape;EL,ER,w1,w2=Lx[n],R[n+2],W[n],W[n+1]
                ps=[np.einsum('ac,csd,dtf,bf->astb',PL[p][n],B[n],B[n+1],PR[p][n+2],optimize=True) for p,B in enumerate(prev)]
                def mv(v):
                    v=v.reshape(sh);t=np.tensordot(EL,v,(2,0))
                    t=np.tensordot(t,w1,([1,2],[0,3])) # x s2 y w s1'
                    t=np.tensordot(t,w2,([3,1],[0,3])) # x y s1' w' s2'
                    t=np.tensordot(t,ER,([1,3],[2,1])) # x s1' s2' x'
                    for q in ps:t=t+pen*q*np.vdot(q,v)
                    return t.ravel()
                m=th.size
                if m<80:
                    H=np.array([mv(x) for x in np.eye(m)]);ev,V=np.linalg.eigh((H+H.T)/2);e=ev[0];v=V[:,0]
                else:
                    # short Lanczos
                    q=th.ravel()/np.linalg.norm(th);Q=[q];al=[];be=[]
                    for k in range(10):
                        x=mv(Q[-1]);al.append(Q[-1]@x);x=x-al[-1]*Q[-1]-(be[-1]*Q[-2] if be else 0)
                        for y in Q:x-=y*(y@x)
                        b=np.linalg.norm(x)
                        if b<1e-9:break
                        be.append(b);Q.append(x/b)
                    k=len(al);ev,V=np.linalg.eigh(np.diag(al)+np.diag(be[:k-1],1)+np.diag(be[:k-1],-1));e=ev[0];v=sum(V[i,0]*Q[i] for i in range(k))
                th=v.reshape(sh[0]*2,2*sh[3])
                if noise and sw<sweeps//2: th=th+noise*4.0**-sw*rng.normal(size=th.shape)
                U,S,V=np.linalg.svd(th,full_matrices=False);k=min(cx,int((S>1e-9).sum()));tr=1-(S[:k]**2).sum()/(S**2).sum();S=S[:k]/np.linalg.norm(S[:k])
                if d==0:
                    A[n]=U[:,:k].reshape(sh[0],2,k);A[n+1]=(S[:,None]*V[:k]).reshape(k,2,sh[3]);Lx[n+1]=left(EL,A[n],w1,A[n])
                    for p,B in enumerate(prev):PL[p][n+1]=np.einsum('ac,asb,csd->bd',PL[p][n],A[n],B[n],optimize=True)
                else:
                    A[n]=(U[:,:k]*S).reshape(sh[0],2,k);A[n+1]=V[:k].reshape(k,2,sh[3]);R[n+1]=right(ER,A[n+1],w2,A[n+1])
                    for p,B in enumerate(prev):PR[p][n+1]=np.einsum('asb,csd,bd->ac',A[n+1],B[n+1],PR[p][n+2],optimize=True)
    return e,A,tr
def lev(N,B,J=1.,k=4,chi=60,sweeps=8):
    W=mpo(N,B,J);P=[];E=[]
    for s in range(k):
        e,A,tr=dmrg(W,chi,sweeps,P,seed=s);P.append(A);E.append(e)
    return np.sort(E),tr
if __name__=='__main__':
    B=[(i,i+1,(1,1,1)) for i in range(11)]
    import time;t=time.time()
    from q1_ed import levels
    print(np.round(lev(12,B)[0],7),np.round(levels(12,B,k=5),7),time.time()-t)
