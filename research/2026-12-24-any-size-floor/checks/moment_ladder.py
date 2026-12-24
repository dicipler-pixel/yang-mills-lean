# SCRIPT: ladder_checks
# KILL CONDITIONS (written before the run). Any one of these kills the matching statement:
#  K1: S1/S0 >= S0/S-1 >= S-1/S-2 >= (lowest gap seen by K) violated by more than 1e-8 (relative).
#  K2: Temple value tau_k above the lowest gap seen by K, or tau_(-2) < tau_(-1), when its hypotheses hold.
#  K3: a strong-coupling coefficient or tail larger than the proved bound |A|_* c_k x^k.
#  K4: two-square model: the two plaquette multiplications fail to commute (> 1e-9 on low states).
#  K5: resolvent identity S-1 = <conj(f) u> from the series differs from the level sum beyond the bound.
import numpy as np, math
from math import comb, factorial
np.set_printoptions(linewidth=140)

# ---------- one square ----------
def su2(n=80):                       # spin j = i/2
    C = np.array([ (i/2)*(i/2+1) for i in range(n)])
    M = np.zeros((n,n))
    for i in range(n-1): M[i,i+1]=M[i+1,i]=1
    return dict(N=2, C=C, K=M, W=M, dim=np.arange(1,n+1))
def su3(P=34):
    lab=[(p,q) for t in range(P+1) for p in range(t+1) for q in [t-p]]
    ix={l:i for i,l in enumerate(lab)}; n=len(lab)
    F=np.zeros((n,n))
    for (p,q),i in ix.items():
        for m in [(p+1,q),(p-1,q+1),(p,q-1)]:
            if m in ix: F[ix[m],i]=1
    Fb=F.T
    C=np.array([(p*p+q*q+p*q+3*p+3*q)/3 for p,q in lab])
    dim=np.array([(p+1)*(q+1)*(p+q+2)//2 for p,q in lab])
    W=(F+Fb)/2
    return dict(N=3,C=C,K=W,W=W,Kodd=(F-Fb)/(2j),dim=dim,lab=lab,F=F)

def moments(E,V,K,ks=(-3,-2,-1,0,1,2)):
    a=V.conj().T@(K@V[:,0]); D=E-E[0]
    w=np.abs(a)**2; w[0]=0
    S={k:float(np.sum(w[1:]*D[1:]**float(k))) for k in ks}
    seen=D[(w>1e-16*w.sum())&(D>1e-9)].min()
    return S,seen,D,w

def temple(S,k,a):
    r=S[k+1]/S[k]
    if r>=a: return float('nan')
    return (a*S[k+1]-S[k+2])/(a*S[k]-S[k+1])

def row(label,H,K,a,floor):
    E,V=np.linalg.eigh(H)
    S,seen,D,w=moments(E,V,K)
    r1,r0,rm=S[1]/S[0],S[0]/S[-1],S[-1]/S[-2]
    t1,t2=temple(S,-1,a),temple(S,-2,a)
    bad = not (r1>=r0*(1-1e-8) and r0>=rm*(1-1e-8) and rm>=seen*(1-1e-8))
    second=np.sort(D[(w>1e-12*w.sum())&(D>1e-9)])
    tbad = (t1>seen*(1+1e-8)) or (t2>seen*(1+1e-8)) or (t2<t1-1e-8) if (a>0 and second.size>1 and second[1]>=a) else False
    print(f"{label:>22} gap={D[1]:9.5f} seen={seen:9.5f} S1/S0={r1:9.5f} S0/S-1={r0:9.5f} S-1/S-2={rm:9.5f} floor={floor:8.5f} a={a:7.3f} 2ndseen={second[1]:8.3f} tau-1={t1:9.5f} tau-2={t2:9.5f}"+(" KILL1" if bad else "")+(" KILL2" if tbad else ""))

def lamc(N,m=2): return (N*N-1)/(m*N*(N+2))
xs=[0.01,0.05,0.2,0.36,0.6,0.9]
for G,CF,c2 in [(su2(),0.75,8.0),(su3(),4/3,12.0)]:
    N=G['N']; lc=lamc(N)
    print(f"\n=== SU({N}) one square, K = Re tr U,  lambda_c(d=2)={lc:.5f} ===")
    for lam in [x*lc for x in xs]+[2.0,10.0]:
        x=lam/lc; s=math.sqrt(1-x) if x<1 else 0
        H=np.diag(4*G['C'])+lam*(N*np.eye(len(G['C']))-G['W'])
        row(f"x={x:5.2f} lam={lam:6.3f}",H,G['K'],c2*s,4*CF*s)
    if N==3:
        print("--- SU(3) K = Im tr U (odd under charge conjugation) ---")
        for x in [0.05,0.36]:
            lam=x*lc; H=np.diag(4*G['C'])+lam*(3*np.eye(len(G['C']))-G['W'])
            row(f"odd x={x}",H,G['Kodd'],0.0,4*CF*math.sqrt(1-x))

# ---------- two squares sharing a link, SU(2) ----------
def sixj(a,b,c,d,e,f):      # arguments are twice the spins
    def tri(a,b,c):
        if (a+b+c)%2 or c<abs(a-b) or c>a+b: return None
        return factorial((a+b-c)//2)*factorial((a-b+c)//2)*factorial((-a+b+c)//2)/factorial((a+b+c)//2+1)
    ts=[tri(a,b,c),tri(a,e,f),tri(d,b,f),tri(d,e,c)]
    if any(t is None for t in ts): return 0.0
    lo=max(a+b+c,a+e+f,d+b+f,d+e+c)//2; hi=min(a+b+d+e,a+c+d+f,b+c+e+f)//2
    tot=0
    from fractions import Fraction
    for t in range(lo,hi+1):
        tot+=Fraction((-1)**t*factorial(t+1), factorial(t-(a+b+c)//2)*factorial(t-(a+e+f)//2)*factorial(t-(d+b+f)//2)*factorial(t-(d+e+c)//2)*factorial((a+b+d+e)//2-t)*factorial((a+c+d+f)//2-t)*factorial((b+c+e+f)//2-t))
    return float(tot)*math.sqrt(ts[0]*ts[1]*ts[2]*ts[3])
def twosq(J2):   # states (a,b,c): outer path 1 (3 links), outer path 2 (3 links), shared link; twice spins
    st=[(a,b,c) for a in range(J2+1) for b in range(J2+1) for c in range(abs(a-b),min(a+b,J2)+1,2)]
    ix={s:i for i,s in enumerate(st)}; n=len(st)
    C=np.array([3*(a/2)*(a/2+1)+3*(b/2)*(b/2+1)+(c/2)*(c/2+1) for a,b,c in st])
    def loop(which):
        M=np.zeros((n,n))
        for (a,b,c),i in ix.items():
            o,sp=(a,b) if which==0 else (b,a)
            for o2 in (o-1,o+1):
                for c2 in (c-1,c+1):
                    key=(o2,b,c2) if which==0 else (a,o2,c2)
                    if key in ix:
                        sg=(-1)**(((o+o2+c+c2)//2+sp)%2)   # phase convention, tested by commutation below
                        v=sixj(o,c,sp,c2,o2,1)
                        M[ix[key],i]=sg*math.sqrt((o+1)*(o2+1)*(c+1)*(c2+1))*v*v
        return M
    return st,C,loop(0),loop(1)
st,C,L,R=twosq(14)
low=[i for i,(a,b,c) in enumerate(st) if max(a,b,c)<=8]
comm=np.abs((L@R-R@L)[:,low]).max()
print(f"\n=== SU(2) two squares: {len(st)} states, commutator on low states = {comm:.2e}", "KILL4" if comm>1e-9 else "ok",
      "| spectrum of one plaquette:", np.round(np.linalg.eigvalsh(L)[[0,-1]],4))
lc=lamc(2)
for x in [0.01,0.05,0.2,0.36,0.6,0.9]:
    lam=x*lc; s=math.sqrt(1-x); H=np.diag(C)+lam*(4*np.eye(len(st))-L-R)
    row(f"x={x} K=L+R",H,L+R,6*0.75*s,3*s)
    row(f"x={x} K=L only",H,L,6*0.75*s,3*s)
for lam in [2.0,5.0]:
    H=np.diag(C)+lam*(4*np.eye(len(st))-L-R); row(f"lam={lam} K=L+R",H,L+R,0.0,0.0)

# ---------- strong-coupling iteration on one square, with the proved error bound ----------
print("\n=== series on one square: T_k, then u(A) with L_T u = A - <A> ===")
def series(G,Kmat,lam_over_lc,order=14):
    n=len(G['C']); N=G['N']; C=4*G['C']; d=G['dim']; W=G['W']
    # a class function is a coefficient vector in characters; products use fusion matrices
    mats={}
    if N==2:
        fus=[np.eye(n),W.copy()]
        for i in range(2,n): fus.append(W@fus[-1]-fus[-2])
        mat=lambda f: sum(f[i]*fus[i] for i in np.nonzero(f)[0]) if np.any(f) else np.zeros((n,n))
    else:
        import scipy.sparse as sp
        F=sp.csr_matrix(G['F']);lab=G['lab'];ix={l:i for i,l in enumerate(lab)};cache={(0,0):sp.identity(n,format='csr')}
        def chi(p,q):
            if p<0 or q<0: return sp.csr_matrix((n,n))
            if (p,q) not in cache:
                if p>0: cache[(p,q)]=F@chi(p-1,q)-chi(p-2,q+1)-chi(p-1,q-1)
                else: cache[(p,q)]=cache_T(chi(q,0))
            return cache[(p,q)]
        cache_T=lambda M:M.T
        mat=lambda f: sum(f[i]*chi(*lab[i]) for i in np.nonzero(f)[0]) if np.any(f) else sp.csr_matrix((n,n))
    prod=lambda f,g: mat(f)@g
    grad=lambda f,g: (prod(f,C*g)+prod(g,C*f)-C*prod(f,g))/2
    Cinv=np.where(C>0,1/np.where(C>0,C,1),0)
    e0=np.zeros(n);e0[0]=1
    lam=lam_over_lc*lamc(N)
    T=[np.zeros(n), Cinv*(Kmat['S']@e0)*lam]
    for k in range(2,order+1):
        T.append(Cinv*sum(grad(T[i],T[k-i]) for i in range(1,k)))
    return T,prod,grad,Cinv,e0,lam
for G,CF in [(su2(40),0.75),(su3(30),4/3)]:
    N=G['N']
    for x in [0.05,0.36,0.6]:
        order=12
        T,prod,grad,Cinv,e0,lam=series(G,{'S':G['W']},x,order)
        d2=(G['dim'].astype(float))**2; C=4*G['C']
        def solve(A):
            u=[Cinv*A]; a=[A[0]]
            for k in range(1,order+1):
                g=sum(2*grad(T[j],u[k-j]) for j in range(1,k+1))
                a.append(g[0]); u.append(Cinv*g)
            return u,a
        A=G['K']@e0; Astar=float(np.sum(np.abs(A[1:])*d2[1:]))
        u,a=solve(A)
        c=[comb(2*k,k)/4**k for k in range(order+1)]
        worstM=max(np.sum(C*np.abs(u[k])*d2)/(Astar*c[k]*x**k) for k in range(order+1))
        worsta=max(abs(a[k])/(Astar*c[k]*x**k) for k in range(1,order+1))
        H=np.diag(C)+lam*(N*np.eye(len(C))-G['W']); E,V=np.linalg.eigh(H); psi=V[:,0]
        beta_true=psi@G['K']@psi
        S,seen,D,w=moments(E,V,G['K'])
        K_=6
        beta=sum(a[:K_+1]); uu=sum(u[:K_+1])
        f=A-beta*e0
        Gsrc=prod(f,uu); v,av=solve(Gsrc); Sm1=sum(av[:K_+1])
        RK=c[K_+1]*x**(K_+1)/(1-x); s=math.sqrt(1-x); cmin=4*CF
        Gstar=float(np.sum(np.abs(Gsrc[1:])*d2[1:])); supf=N+abs(beta)
        err=Astar*RK*Astar/(s*cmin)+supf*Astar*RK/cmin+Gstar*RK
        print(f"SU({N}) x={x}: |A|_*={Astar:.1f} worst M(u_k)/bound={worstM:.3f} worst a_k/bound={worsta:.3f}",
              "KILL3" if max(worstM,worsta)>1+1e-9 else "",
              f"| <K>: order6={beta:.9f} exact={beta_true:.9f} bound={Astar*RK:.2e}",
              f"| S-1: order6={Sm1:.9f} exact={S[-1]:.9f} bound={err:.2e}",
              "KILL5" if abs(Sm1-S[-1])>err+1e-9 or abs(beta-beta_true)>Astar*RK+1e-9 else "ok")

# ---------- explicit first-order bracket, SU(2), d=3, any box ----------
print("\n=== SU(2), d=3, any box: rigorous bracket from first order + remainder ===")
for x in [0.001,0.01,0.05,0.1,0.2,0.3]:
    lam=x*3/32; E2=(1-x)**-0.5-1-x/2
    hi=(3+9*E2)/(1-9*E2-(2*lam/3+4*E2)**2) if 9*E2+(2*lam/3+4*E2)**2<1 else float('inf')
    print(f"x={x:6.3f} lambda={lam:.6f}: floor {3*math.sqrt(1-x):.6f}  <= gap <= ratio ceiling {hi:.6f}   (band ceiling 3(2-s) = {3*(2-math.sqrt(1-x)):.6f})")
