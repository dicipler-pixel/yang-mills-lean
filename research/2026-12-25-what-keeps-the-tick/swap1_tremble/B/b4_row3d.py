# SCRIPT: b4_row3d.py
# row of swings in three directions, H = sum p^2 + sum |x_i cross x_{i+1}|^2, open ends.
# room functions carry reflection labels (3 bits). Small rows: full space Lanczos. Long rows: density matrix sweeps, sector by label.
import numpy as np, itertools, time, sys
from scipy.sparse.linalg import eigsh, LinearOperator
rng=np.random.default_rng(1)
M=np.zeros((6,6)); M[:3,:3]=1-np.eye(3); M[3,3]=M[4,4]=M[5,5]=-2
def ho1(m,w):
    a=np.diag(np.sqrt(np.arange(1,m)),1); return (a+a.T)/np.sqrt(2*w), -(a.T-a)@(a.T-a)*w/2
def raw(parity,Nm,w=1.5,c=2.6):
    x,p2=ho1(Nm+6,w); x2=x@x
    S=[s for s in itertools.product(range(Nm+1),repeat=3) if sum(s)<=Nm and sum(s)%2==parity]
    A=np.array(S); lab=(A[:,0]%2)*4+(A[:,1]%2)*2+A[:,2]%2
    I=[(A[:,[j]]==A[:,[j]].T).astype(float) for j in range(3)]
    f=lambda m,j:m[np.ix_(A[:,j],A[:,j])]
    P=f(p2,0)*I[1]*I[2]+f(p2,1)*I[0]*I[2]+f(p2,2)*I[0]*I[1]
    Q=np.array([f(x2,0)*I[1]*I[2],f(x2,1)*I[0]*I[2],f(x2,2)*I[0]*I[1],f(x,0)*f(x,1)*I[2],f(x,0)*f(x,2)*I[1],f(x,1)*f(x,2)*I[0]])
    e,U=np.linalg.eigh(Q[0]+Q[1]+Q[2]); r=(U*np.sqrt(np.maximum(e,0)))@U.T
    return P,Q,lab,P+c*r
def pick(P,Q,lab,G,num,sign):   # num: label->count ; lowest (sign=1) of G in each label
    B=[];L=[]
    for l,n in num.items():
        i=np.where(lab==l)[0]; e,U=np.linalg.eigh(sign*G[np.ix_(i,i)]); V=np.zeros((len(lab),min(n,len(i)))); V[i]=U[:,:V.shape[1]]
        B.append(V);L+=[l]*V.shape[1]
    B=np.hstack(B); return B.T@P@B, np.array([B.T@q@B for q in Q]), np.array(L), B
def lanc(rooms,target,k=1):
    N=len(rooms); dims=[len(r[2]) for r in rooms]; n=int(np.prod(dims)); H=[]
    for i in range(N):
        P,Q,_,_=rooms[i]; P2,Q2,_,_=rooms[(i+1)%N]; m=np.kron(P,np.eye(len(P2)))
        if i<N-1: m=m+sum(M[a,b]*np.kron(Q[a],Q2[b]) for a in range(6) for b in range(6) if M[a,b])
        H.append(m)
    l=np.zeros(1,int)
    for r in rooms: l=np.bitwise_xor.outer(l,r[2]).ravel()
    mask=l==target
    def mv(v):
        v=v.ravel()*mask; r=np.zeros(n)
        for i in range(N):
            r=r+(H[i]@v.reshape(len(H[i]),-1)).ravel()
            v=v.reshape(dims[i],-1).T.ravel(); r=r.reshape(dims[i],-1).T.ravel()
        return r*mask+1e3*0
    v0=rng.normal(size=n)*mask*np.exp(-np.arange(n)/n*0)
    w,v=eigsh(LinearOperator((n,n),mv,dtype=float),k=k,which='SA',v0=v0,ncv=20+2*k,tol=1e-7)
    o=np.argsort(w); return w[o],v[:,o].reshape(dims+[k])
def rho(v,i): t=np.moveaxis(v,i,0).reshape(v.shape[i],-1); return t@t.T
def sym(*r): return sum(r)
EV={0:1,6:1,5:1,3:1}; OD={4:1,2:1,1:1,7:1}
def nat(big,small,Nm=14):
    RE=raw(0,Nm); RO=raw(1,Nm+1)
    e=pick(*RE,{0:big[0],6:big[1],5:big[1],3:big[1]},1); o=pick(*RO,{4:big[2],2:big[2],1:big[2],7:big[3]},1)
    g,vg=lanc([e]*4,0,2); q,vq=lanc([e]*4,6,1); d,vd=lanc([o,e,e,e],4,1)
    print('4 rooms big',len(e[2]),'E0 %.5f  L=2 tick %.5f  plain tick %.5f  end-odd tick %.5f'%(g[0],q[0]-g[0],g[1]-g[0],d[0]-g[0]),flush=True)
    # average over the xy, xz, yz copies by relabelling is left to the equal counts per label
    ge=rho(vg,0)+rho(vq,0)+rho(vq,3)+rho(vd,3); gi=sum(rho(vg,i)+rho(vq,i)+rho(vd,i) for i in(1,2))
    ne={0:small[0],6:small[1],5:small[1],3:small[1]}
    mk=lambda b,r,n:pick(b[0],b[1],b[2],r,n,-1)
    # use the best represented mixed label (6) for all three by symmetry of the raw set: permute axes
    return mk(e,ge,ne),mk(e,gi,ne),mk(o,rho(vd,0),{4:small[2],2:small[3],1:small[3],7:small[3]})
if __name__=='__main__':
    t=time.time()
    for small in ((3,1,3,1),(4,2,4,1),(5,3,5,2)):
        end,inn,odd=nat((9,5,6,2),small)
        for N in (2,3,4,5,6):
            if len(inn[2])**N>1.2e6: continue
            R=[end]+[inn]*(N-2)+[end]
            g,_=lanc(R,0,2);q=[lanc(R,l,1)[0][0]-g[0] for l in ((6,5,3) if N<5 else (6,))];d,_=lanc([odd]+R[1:],4,1)
            print(small,'rooms',N,'E0 %.5f'%g[0],'L=2 ticks',np.round(q,5),'plain %.5f'%(g[1]-g[0]),'end-odd %.5f'%(d[0]-g[0]),'%.0fs'%(time.time()-t),flush=True)
