# SCRIPT: s1_few_rooms
# H = sum p_i^2 + sum over links |x_i cross x_j|^2, swings in 3 directions. Rayleigh-Ritz, so energies are upper bounds.
import numpy as np, itertools, time
from scipy.sparse.linalg import LinearOperator, eigsh
def site(K,w,par):
    n=K+3; a=np.diag(np.sqrt(np.arange(1,n)),1); x=(a+a.T)/np.sqrt(2*w); p2=-(a-a.T)@(a-a.T)*w/2
    a2=x@x
    st=[s for s in itertools.product(range(K+1),repeat=3) if sum(s)<=K and sum(s)%2==par]
    I=np.eye(n); d1=lambda A,B,C: np.array([[A[s[0],t[0]]*B[s[1],t[1]]*C[s[2],t[2]] for t in st] for s in st])
    T=d1(p2,I,I)+d1(I,p2,I)+d1(I,I,p2)
    Q=[d1(a2,I,I),d1(I,a2,I),d1(I,I,a2),d1(x,x,I),d1(x,I,x),d1(I,x,x)]
    D=a-a.T  # p = -i d, d = sqrt(w/2) (a-a^T)
    d=D*np.sqrt(w/2)
    # L_k/(-i) = x_a d_b - x_b d_a , real antisymmetric
    Ls=[d1(I,x,d)-d1(I,d,x), d1(d,I,x)-d1(x,I,d), d1(x,d,I)-d1(d,x,I)]
    return T,Q,Ls
def app(A,v,i): return np.moveaxis(np.tensordot(A,v,axes=(1,i)),0,i)
def levels(edges,pars,K,w,k=6,tol=1e-9):
    N=len(pars); S={p:site(K,w,p) for p in set(pars)}; sh=tuple(len(S[p][0]) for p in pars); dim=int(np.prod(sh))
    # |x|^2|y|^2-(x.y)^2 = sum_{a<b}(xa^2 yb^2 + xb^2 ya^2) - 2 sum_{a<b} xaxb yayb
    M=np.array([[0,1,1],[1,0,1],[1,1,0]])
    prep=[]
    for i,j in edges:
        Qi,Qj=S[pars[i]][1],S[pars[j]][1]
        prep.append((i,j,[(Qi[a],Qj[(a+1)%3]+Qj[(a+2)%3]) for a in range(3)]+[(-2*Qi[c],Qj[c]) for c in (3,4,5)]))
    def mv(v):
        v=v.reshape(sh); o=np.zeros(sh)
        for i in range(N): o+=app(S[pars[i]][0],v,i)
        for i,j,ts in prep:
            for A,B in ts: o+=app(A,app(B,v,j),i)
        return o.ravel()
    E,V=eigsh(LinearOperator((dim,dim),matvec=mv,dtype=float),k=k,which='SA',tol=tol,ncv=max(24,3*k))
    out=[]
    for m in np.argsort(E):
        v=V[:,m].reshape(sh); L2=0
        for c in range(3):
            u=sum(app(S[pars[i]][2][c],v,i) for i in range(N)); L2+=(u**2).sum()
        out.append((E[m],round((-1+np.sqrt(1+4*L2))/2,2)))
    return out,dim
if __name__=="__main__":
    pass
