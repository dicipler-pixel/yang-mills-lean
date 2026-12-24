# SCRIPT: break_C_u1.py   own test of referee C's Lemma R / C2 with a CONTINUOUS group, U(1), flux basis.
# KILL (fixed before running): for a mirror T of a symmetric open sheet, x left, y right (or on plane):
#   2F(x,y;t)-F(x,Tx;t)-F(Ty,y;t) < -1e-8 (F=-log G of the L-shaped line) or 2V(x,y)-V(x,Tx)-V(Ty,y) < -1e-8 kills Lemma R / C2.
#   mean energy of a line state != number of links kills the ceiling in (a).
#   Off-centre claim: it is dead for U(1) unless some left-edge ladder has an increasing step.
import numpy as np, itertools
def run(nx,ny,K,lam):
    V=[(i,j) for i in range(nx+1) for j in range(ny+1)]
    L=[((i,j),0) for i in range(nx) for j in range(ny+1)]+[((i,j),1) for i in range(nx+1) for j in range(ny)]
    li={l:k for k,l in enumerate(L)}; F=[(i,j) for i in range(nx) for j in range(ny)]
    B=np.zeros((len(F),len(L)))
    for a,(i,j) in enumerate(F):
        B[a,li[((i,j),0)]]+=1;B[a,li[((i+1,j),1)]]+=1;B[a,li[((i,j+1),0)]]-=1;B[a,li[((i,j),1)]]-=1
    M=np.array(list(itertools.product(range(-K,K+1),repeat=len(F)))); ix={tuple(m):k for k,m in enumerate(M)}
    S=np.zeros((len(M),)*2)
    for m,k in ix.items():
        for a in range(len(F)):
            t=list(m);t[a]+=1;t=tuple(t)
            if t in ix:S[k,ix[t]]=S[ix[t],k]=-lam/2
    def path(x,y):                      # vertical first on the side of x, then horizontal
        n=np.zeros(len(L));i,j=x
        while j!=y[1]:
            s=1 if y[1]>j else -1; n[li[((i,min(j,j+s)),1)]]+=s;j+=s
        while i!=y[0]:
            s=1 if y[0]>i else -1; n[li[((min(i,i+s),j),0)]]+=s;i+=s
        return n
    def spec(n0): return np.linalg.eigh(np.diag(((M@B+n0)**2).sum(1))+S)
    w0,v0=spec(np.zeros(len(L)));psi=v0[:,0];E0=w0[0];ts=np.array([.05,.2,.5,1,2,5,10,30.]);c={}
    def dat(x,y):
        if (x,y) not in c:
            n=path(x,y);w,v=spec(n);p=(v.T@psi)**2
            c[x,y]=(w[0]-E0,-np.log((p*np.exp(-np.outer(ts,w-E0))).sum(1)),p@(w-E0),abs(n).sum(),p[0])
        return c[x,y]
    T=lambda v:(nx-v[0],v[1]); wF=wV=9;n=0
    for x in V:
        for y in V:
            if 2*x[0]<=nx<=2*y[0] and y!=T(x):
                a=dat(x,y)
                if x[1]!=y[1] and 2*x[0]==nx: continue   # line would lie in the plane first: still fine but skip
                p,q=dat(x,T(x)),dat(T(y),y);n+=1
                wV=min(wV,2*a[0]-p[0]-q[0])
                if x[1]==y[1]: wF=min(wF,(2*a[1]-p[1]-q[1]).min())
    mean=max(abs(d[2]-d[3]) for d in c.values()); see=min(d[4] for d in c.values())
    lad=[dat((0,0),(R,0))[0] for R in range(nx+1)]
    print((nx,ny),'K',K,'lam',lam,'pairs',n,'min F-defect %.2e'%wF,'min V-defect %.2e'%wV,'mean-energy err %.1e'%mean,'least overlap with bottom %.3f'%see,'steps from left edge',np.round(np.diff(lad),5))
for a in ((4,1,2,.2),(4,1,2,1.),(4,1,2,3.),(3,1,4,1.),(3,1,4,4.),(2,2,2,1.),(2,2,2,3.),(3,1,3,1.)): run(*a)
