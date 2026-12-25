# SCRIPT: b2_row1d_natural.py
# row number again: full tensor space, room functions taken from the 4-room answer, plain Lanczos
import numpy as np, time
from scipy.sparse.linalg import eigsh, LinearOperator
def ho(M,w):
    n=np.arange(M); a=np.diag(np.sqrt(n[1:]),1)
    return (a+a.T)/np.sqrt(2*w), (-(a.T-a)@(a.T-a)*w/2)
def basis(K,par,c=1.4,M=160,w=1.6):
    x,p2=ho(M+4,w); x2=x@x
    ev,U=np.linalg.eigh(x); absx=(U*abs(ev))@U.T
    idx=np.arange(par,M,2); f=np.ix_(idx,idx)
    e,V=np.linalg.eigh((p2+c*absx)[f]); V=V[:,:K]
    return V.T@p2[f]@V, V.T@x2[f]@V
def solve(TX,k=1):
    # pair operator applied to the two front rooms, then the front room is rotated to the back
    N=len(TX); dims=[t.shape[0] for t,x in TX]; n=int(np.prod(dims)); H=[]
    for i in range(N):
        t,x=TX[i]; t2,x2=TX[(i+1)%N]; m=np.kron(t,np.eye(len(t2)))
        if i<N-1: m=m+np.kron(x,x2)
        H.append(m)
    def mv(v):
        v=v.ravel(); r=np.zeros(n)
        for i in range(N):
            r=r+(H[i]@v.reshape(len(H[i]),-1)).ravel()
            v=v.reshape(dims[i],-1).T.ravel(); r=r.reshape(dims[i],-1).T.ravel()
        return r
    v0=np.zeros(n);v0[0]=1; v0+=1e-3*np.random.default_rng(0).normal(size=n)/np.sqrt(n)
    w,v=eigsh(LinearOperator((n,n),mv,dtype=float),k=k,which='SA',v0=v0,ncv=max(12,2*k+8),tol=1e-7)
    o=np.argsort(w); return w[o],v[:,o],dims
def rho(v,dims,i):
    t=np.moveaxis(v.reshape(dims),i,0).reshape(dims[i],-1); return t@t.T
KB=14; E=basis(KB,0); O=basis(KB,1)
w0,v0,d=solve([E]*4,1); w1,v1,_=solve([O,E,E,E],1)
print('4 rooms, 14 functions: E0',w0[0],'end-odd tick',w1[0]-w0[0],flush=True)
R=[rho(v0[:,0],d,i) for i in range(4)]; S=[rho(v1[:,0],d,i) for i in range(4)]
def cut(op,r,K):
    e,U=np.linalg.eigh(r); U=U[:,::-1][:,:K]; return U.T@op[0]@U, U.T@op[1]@U
def run(N,K):
    end=cut(E,R[0]+S[3],K); odd=cut(O,S[0],K); inn=cut(E,R[1]+S[1]+S[2],K)
    a=solve([end]+[inn]*(N-2)+[end])[0][0]; b=solve([odd]+[inn]*(N-2)+[end])[0][0]
    return a,b-a
for N,Ks in ((4,(4,5,6,8)),(6,(4,5,6)),(8,(4,5,6)),(10,(4,))):
    for K in Ks:
        t=time.time();a,b=run(N,K);print(N,K,round(a,5),'tick',round(b,5),round(time.time()-t,1),flush=True)
