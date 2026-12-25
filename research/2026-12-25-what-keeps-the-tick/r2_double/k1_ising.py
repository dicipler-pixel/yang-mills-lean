# SCRIPT: K1_ISING
# Doubling cost on the Ising square torus by Kaufman's closed sum (own code), checked against brute row-step.
import numpy as np, itertools
def lnZ(K,L,M):
    # ring of L rooms, M rows. returns ln Z
    Ks=np.arctanh(np.exp(-2*K))
    c=np.cosh(2*K)/np.tanh(2*K)
    l=np.arange(2*L)
    g=np.arccosh(np.maximum(c-np.cos(np.pi*l/L),1.0))
    g[0]=2*K-2*Ks
    go=g[1::2]; ge=g[0::2]
    def lc(gs): return np.sum(M*np.abs(gs)/2+np.log1p(np.exp(-M*np.abs(gs))))
    def ls(gs):
        s=np.prod(np.sign(gs)); return np.sum(M*np.abs(gs)/2+np.log1p(-np.exp(-M*np.abs(gs)))), s
    t=[(lc(go),1.0),ls(go),(lc(ge),1.0),ls(ge)]
    m=max(a for a,_ in t)
    tot=sum(s*np.exp(a-m) for a,s in t)
    return 0.5*L*M*np.log(2*np.sinh(2*K))+m+np.log(tot/2)
def tick(K,L):
    Ks=np.arctanh(np.exp(-2*K)); c=np.cosh(2*K)/np.tanh(2*K)
    l=np.arange(2*L); g=np.arccosh(np.maximum(c-np.cos(np.pi*l/L),1.0)); g[0]=2*K-2*Ks
    return 0.5*(np.sum(g[1::2])-np.sum(g[0::2]))
def brute(K,L):
    S=np.array(list(itertools.product([1,-1],repeat=L)))
    h=K*np.sum(S*np.roll(S,1,axis=1),axis=1)
    T=np.exp(h[:,None]/2+h[None,:]/2+K*S@S.T)
    return np.sort(np.linalg.eigvalsh(T))[::-1]
if __name__=="__main__":
    Kc=0.5*np.log(1+np.sqrt(2))
    print("A. check Kaufman against brute row-step (max abs difference of ln Z, and tick)")
    for K in (0.3,Kc,0.6):
        for L in (2,3,4,5,8):
            ev=brute(K,L); d=0
            for M in (1,2,3,4,7,8,16):
                d=max(d,abs(np.log(np.sum(ev**M))-lnZ(K,L,M)))
            print(f" K={K:.4f} L={L} dlnZ={d:.2e} tick brute={np.log(ev[0]/abs(ev[1])):.8f} formula={tick(K,L):.8f} min level={ev[-1]:.3e}")
    X=lambda K,L: 2*lnZ(K,L,L)-lnZ(K,L,2*L)
    print("B. cost x(L)=2F(L,L)-F(L,2L)")
    Ls=[1,2,3,4,6,8,12,16,24,32,48,64,128]
    print(" beta   "+" ".join(f"{L:>9d}" for L in Ls))
    for K in (0.30,0.38,0.42,0.43,0.438,0.44,Kc,0.4415,0.445,0.46,0.60):
        print(f" {K:.5f} "+" ".join(f"{X(K,L):9.6f}" for L in Ls))
    print("C. proved pieces at each size: x_T(L,2L)<=x(L) ; x(2L)<=y(L)=2F(L,2L)-F(2L,2L) ; brick 3F(L,2L)<=2F(L,L)+F(2L,2L) (needed)")
    for K in (0.30,0.38,0.42,0.44,Kc,0.46,0.60):
        for L in (2,4,8,16,32):
            a=lnZ(K,L,L);b=lnZ(K,L,2*L);c=lnZ(K,2*L,2*L);d=lnZ(K,2*L,4*L);e=lnZ(K,L,4*L)
            x=2*a-b;x2=2*c-d;y=2*b-c;xT=2*b-e
            print(f" K={K:.5f} L={L:2d} x={x:.6f} xT(L,2L)={xT:.6f} y={y:.6f} x(2L)={x2:.6f} brick slack={(2*a+c-3*b):+.6f} x(2L)/x^2={x2/x**2:.4f} x(2L)<=x:{x2<=x}")
    print("D. hunt: largest x(L) with x(2L)>=x(L) (the cost not falling), and largest x(2L)/x(L)^2, scan beta, L=1..64")
    best=(0,);bestK=(0,);bl={}
    for K in np.linspace(0.05,1.2,2301):
        for L in (1,2,3,4,5,6,8,12,16,32,64):
            x=X(K,L);x2=X(K,2*L)
            if x>1e-8:
                r=x2/x**2
                if r>bestK[0]: bestK=(r,K,L,x,x2)
            if x2>=x and x<np.log(2)-1e-3:
                if L not in bl or x<bl[L][0]: bl[L]=(x,K,x2)
    print(" largest squaring ratio:",bestK)
    print(" for each L: the LOWEST cost x(L) that still fails to fall at the next doubling (x, beta, x(2L)):")
    for L in sorted(bl): print("  L=%d x=%.6f beta=%.5f x(2L)=%.6f"%(L,*bl[L]))
    print("E. one-size bounds against the true row-step tick (T=L): plain (1/L)ln[e^-x/(1-e^-x)], sharper (1/L)ln[(1+s)/(1-s)], s=sqrt(2e^-x-1)")
    for K in (0.2,0.30,0.38,0.42):
        for L in (4,8,12,16,32):
            x=X(K,L); p=np.exp(-x); s=np.sqrt(max(2*p-1,0))
            print(f" K={K} L={L} x={x:.6f} plain={np.log(p/(1-p))/L:.6f} sharper={np.log((1+s)/(1-s))/L:.6f} true={tick(K,L):.6f}")
