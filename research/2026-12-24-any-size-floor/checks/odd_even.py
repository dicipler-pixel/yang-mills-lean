# SCRIPT: check_odd.py  (one square SU(N) by characters; U(1) sheets; second-order band matrices; refined floor)
# KILL CONDITIONS (fixed before running)
#  K1 SU(3): (odd-even)/lam -> 1 as lam->0, else the first-order claim is dead.
#  K2 N=4: (odd-even)/lam^2 -> 1/5-2/255; N>=5: -> -N/(2(N^4-1)). Else second-order claim dead.
#  K3 odd ceiling <|grad I|^2>/<I^2> must be >= exact odd gap, and <= 4C_F exp(4N^2(1-s)/(N+2)) on x<=1.
#  K4 refined floor / two-tier window must contain the exact one-square levels.
#  K5 U(1) sheets: (level-4)/(lam^2/4) must match eigenvalues of the band matrices (rule tested on real diagonalisation).
#  K6 torus d=3: lowest even < lowest odd for N=4..12; d=2: opposite for N>=5.
import numpy as np, itertools
from fractions import Fraction as Fr
def basis(N,K):
    return [p+(0,) for p in itertools.product(range(K+1),repeat=N-1) if all(p[i]>=p[i+1] for i in range(N-2))]
def cas(l,N):
    n=sum(l); return 0.5*(sum(l[i]*(l[i]+N-1-2*i) for i in range(N))-n*n/N)
def norm(l): return tuple(a-l[-1] for a in l)
def square(N,K):
    B=basis(N,K); B=[l for l in B]; ix={l:i for i,l in enumerate(B)}; n=len(B)
    A=np.zeros((n,n))                      # A = multiplication by chi_F
    for l in B:
        for i in range(N):
            if i==0 or l[i]<l[i-1]:
                m=list(l); m[i]+=1; m=norm(tuple(m))
                if m in ix: A[ix[m],ix[l]]+=1
    conj=np.array([ix[tuple(l[0]-l[N-1-i] for i in range(N))] for l in B])
    return B,ix,np.array([cas(l,N) for l in B]),A,conj
def parity(conj):
    n=len(conj); E=[];O=[]
    for i,j in enumerate(conj):
        v=np.zeros(n)
        if i==j: v[i]=1; E.append(v)
        elif i<j:
            v[i]=v[j]=2**-.5; E.append(v); w=np.zeros(n); w[i]=2**-.5; w[j]=-w[i]; O.append(w)
    return np.array(E).T,np.array(O).T
CF=lambda N:(N*N-1)/(2*N)
cache={}
for N,K in [(3,34),(4,13),(5,8),(6,6)]:
    B,ix,c,A,conj=square(N,K); E,O=parity(conj); cache[N]=(B,ix,c,A,conj,E,O)
def lev(N,lam):
    B,ix,c,A,conj,E,O=cache[N]
    H=np.diag(4*c)-lam*(A+A.T)/2
    we,ve=np.linalg.eigh(E.T@H@E); wo,_=np.linalg.eigh(O.T@H@O)
    return we-we[0],wo-we[0],E@ve[:,0]
print('basis sizes',{N:len(cache[N][0]) for N in cache})
print('--K1/K2 small lambda')
for N in cache:
    for lam in (0.02,0.05):
        e,o,_=lev(N,lam); d=o[0]-e[1]
        print(N,lam,'odd',round(o[0],8),'even',round(e[1],8),'diff/lam',round(d/lam,5),'diff/lam^2',round(d/lam**2,6))
print(' predicted: N=3 1*lam; N=4',1/5-2/255,'N=5',-5/(2*624),'N=6',-6/(2*1295))
print('--larger lambda, one square: even gap, odd gap, ratio')
for N in cache:
    print(N,[(l,round(lev(N,l)[0][1],4),round(lev(N,l)[1][0],4),round(lev(N,l)[1][0]/lev(N,l)[0][1],4)) for l in (0.5,2,5,10,20)])
for N in (5,6):
    f=lambda l:(lambda t:t[1][0]-t[0][1])(lev(N,l))
    a,b=0.5,20.
    for _ in range(50):
        m=(a+b)/2
        if f(m)<0:a=m
        else:b=m
    print('order flips on one square for N=',N,'at lam',round(a,4))
print('truncation: N=5 K=8 vs K=7, N=6 K=6 vs K=5 at lam=10')
for N,K in ((5,7),(6,5),(3,28),(4,11)):
    old=cache[N]; r1=[lev(N,10)[0][1],lev(N,10)[1][0]]
    B,ix,c,A,conj=square(N,K); E,O=parity(conj); cache[N]=(B,ix,c,A,conj,E,O)
    r2=[lev(N,10)[0][1],lev(N,10)[1][0]]; cache[N]=old; print(N,np.round(r1,6),np.round(r2,6))
print('--K3 sum-rule ceilings (one square, d=2 constants)')
viol=0
for N in (3,4,5):
    B,ix,c,A,conj,E,O=cache[N]; lc=(N*N-1)/(2*N*(N+2)); cc=4*CF(N)
    for x in (0.05,0.3,0.6,1.0,5.0):
        lam=x*lc; e,o,psi=lev(N,lam)
        R=(A+A.T)/2 @psi; J=(A-A.T)/2 @psi    # J = i * Im
        I2=J@J; R2=R@R; mR=psi@R
        # tr U^2 = chi_S - chi_A ; (trU)^2=chi_S+chi_A -> use Fierz with operators: apply chi_S,chi_A columns
        s2=tuple([2]+[0]*(N-1)); a2=norm(tuple([1,1]+[0]*(N-2)))
        # <Re tr U^2>: tr U^2 = 2 chi_S-(tr U)^2; get chi_S by double commutator: |grad I|^2 = -(1/2)[I,[C,I]]-type sum rule
        Cd=np.diag(4*c)
        Im=lambda v:(A-A.T)/2@v
        # S1 = <psi,I (H-E0) I psi>  (independent of formula)
        H=Cd-lam*(A+A.T)/2; E0=psi@H@psi; S1=J@(H@J)-E0*I2
        # formula N+Re trU^2-(2/N)R^2 by Weyl-free route: matrix of chi_S from Pieri
        CS=np.zeros_like(A)
        for l in B:
            for p in itertools.product(range(3),repeat=N):
                if sum(p)==2 and all(p[i]<=l[i-1]-l[i] for i in range(1,N)):
                    m=norm(tuple(l[i]+p[i] for i in range(N)))
                    if m in ix: CS[ix[m],ix[l]]+=1
        t2=2*(psi@CS@psi)-psi@A@A@psi
        G=N+t2-(2/N)*R2; Gev=N-t2-(2/N)*I2
        s=np.sqrt(max(0,1-x)); ex=cc*np.exp(4*N*N*(1-s)/(N+2)) if x<=1 else float('nan')
        S1R=R@(H@R)-E0*R2
        print(N,x,'odd gap',round(o[0],5),'<=',round(G/I2,5),'| S1 direct vs formula',f'{abs(S1-G):.1e}',f'{abs(S1R-Gev):.1e}','| even',round(e[1],5),'<=',round(Gev/(R2-mR**2),5),'| exp bound',round(ex,3))
        viol+= (G/I2<o[0]-1e-9) or (x<=1 and G/I2>ex+1e-9)
print('K3 violations',viol)
print('--K4 two-tier floor and window')
def tier(N,x,e,par):  # e=first order shift ; returns (lower,upper) for g, self-consistent; c2 second value
    c=4*CF(N); c2=10. if N==4 else 6*CF(N); s=np.sqrt(1-x); a=1-s-x/2
    d=s-(c+max(e,0))/c2; lo=c+e-c*(a+(1-s)**2/d) if d>0 else -np.inf
    gm=c*(2-s); d=s-gm/c2; up=c+e+c*(a+(1-s)**2/d) if d>0 else np.inf
    return max(lo,c*s),min(up,gm)
bad=0
for N in (3,4,5,6):
    lc=(N*N-1)/(2*N*(N+2))
    for x in (0.01,0.05,0.1,0.2,0.3,0.35 if N!=4 else 0.25):
        lam=x*lc; e,o,_=lev(N,lam); sh=lam/2 if N==3 else 0
        L=tier(N,x,-sh,0); U=tier(N,x,sh,1); ok=L[0]-1e-9<=e[1]<=L[1]+1e-9 and U[0]-1e-9<=o[0]<=U[1]+1e-9; bad+=not ok
        if N in(3,5): print(N,x,'old',round(4*CF(N)*np.sqrt(1-x),4),'even floor',round(L[0],4),'exact',round(e[1],4),'odd floor',round(U[0],4),'exact',round(o[0],4),ok)
print('K4 violations',bad)
for d in (2,3,4):
    lc=8/(2*(d-1)*15); xs=np.linspace(1e-5,0.3,300000); good=0
    for x in xs:
        if tier(3,x,-x*lc/2,0)[1]<tier(3,x,x*lc/2,1)[0]: good=x
        else: break
    print('SU(3) d=',d,'all even below all odd for x<',round(good,5),'lam<',round(good*lc,6))
for N in (3,4,5,8):
    c=4*CF(N); xs=np.linspace(1e-4,.6,6000); b=[x for x in xs if tier(N,x,0,0)[0]>c*np.sqrt(1-x)+1e-12]; print('N',N,'quadratic floor (no shift) better than s up to x=',round(max(b),4))
print('--K5 U(1) sheets')
def faces(nx,ny):
    return [(i,j) for i in range(nx) for j in range(ny)]
def u1(nx,ny,lam,K):
    F=faces(nx,ny); n=len(F); st=list(itertools.product(range(-K,K+1),repeat=n)); ix={s:i for i,s in enumerate(st)}
    H=np.zeros((len(st),)*2); 
    adj=[(a,b) for a in range(n) for b in range(a) if abs(F[a][0]-F[b][0])+abs(F[a][1]-F[b][1])==1]
    for s in st:
        i=ix[s]; H[i,i]=4*sum(v*v for v in s)-2*sum(s[a]*s[b] for a,b in adj)
        for a in range(n):
            t=list(s); t[a]+=1; t=tuple(t)
            if t in ix: H[i,ix[t]]=H[ix[t],i]=-lam/2
    P=np.zeros_like(H)
    for s in st: P[ix[s],ix[tuple(-v for v in s)]]=1
    adjm=np.zeros((n,n)); 
    for a,b in adj: adjm[a,b]=adjm[b,a]=1
    out={}; I=np.eye(len(st))
    w,v=np.linalg.eigh(H); 
    for nm,sg in (('even',1),('odd',-1)):
        ww=np.linalg.eigvalsh(H+1000*(I-sg*P)/2); out[nm]=ww-w[0]
    return out,adjm
al,be=1/4,-1/12
for (nx,ny,K) in ((1,1,4),(2,1,4),(3,1,3),(2,2,2)):
    lam=0.02; o,Ad=u1(nx,ny,lam,K); n=nx*ny; D=np.diag(Ad.sum(0))
    base=-1/(4*3)      # own face -> charge 2 : 16-4=12
    diag=-(al+be)*D+0*np.eye(n)
    # own-face terms, vacuum term: subtract E0 share: +2/4 (own face missing from vacuum sum)
    own=2/4-1/12
    ev=np.linalg.eigvalsh(diag-(al+be)*Ad+(own+2/4)*np.eye(n)); od=np.linalg.eigvalsh(diag-(al-be)*Ad+own*np.eye(n))
    q=lam*lam/4
    print((nx,ny),'even',np.round((o['even'][1:n+1]-4)/q,4),'pred',np.round(ev,4),'odd',np.round((o['odd'][:n]-4)/q,4),'pred',np.round(od,4))
print('--K6 band matrices on tori, units lam^2/4, common own-face terms dropped')
def ab(N): return N/(2*(N*N-1)*(2*N*N-1)),N/(2*(N*N-1)*(4*N*N-9))
def abraw(N):
    C=CF(N); v=1/(4*C)
    return (1/N**2)/(2*C)+(1-1/N**2)/(4*C+1/N)-v,(N+1)/(2*N)/(4*C+(N-1)/N)+(N-1)/(2*N)/(4*C-(N+1)/N)-v
print('closed form vs raw',max(max(abs(ab(N)[i]-abraw(N)[i]) for i in (0,1)) for N in range(3,40)))
def torus(d,L):
    F=[(s,m,n) for s in itertools.product(range(L),repeat=d) for m in range(d) for n in range(m+1,d)]
    inc={}
    for k,(s,m,n) in enumerate(F):
        def sh(t,a): t=list(t); t[a]=(t[a]+1)%L; return tuple(t)
        for l,sg in (((s,m),1),((sh(s,m),n),1),((sh(s,n),m),-1),((s,n),-1)): inc.setdefault(l,[]).append((k,sg))
    A=np.zeros((len(F),)*2); S=A.copy()
    for v in inc.values():
        for (a,x),(b,y) in itertools.permutations(v,2): A[a,b]=1; S[a,b]=-x*y   # opposite traversal -> +(alpha-beta)
    return A,S
for d,L in ((2,6),(3,6)):
    A,S=torus(d,L); ra=np.linalg.eigvalsh(A)[-1]; rs=np.linalg.eigvalsh(S)[-1]
    print('d',d,'faces',len(A),'top of adjacency',round(ra,4),'top of signed',round(rs,4))
    for N in (4,5,6,8,12):
        a,b=ab(N); de=2*N/(N**4-1)-(0.8 if N==4 else 0)
        ev=de-ra*(a+b); od=-rs*(a-b); print('  N',N,'odd-even',od-ev,'lower:', 'odd' if od<ev else 'even')
# proof-only constant-block fraction and norms
for N in (3,4,5): print('N',N,'|I^2|_*',(N*N-1)**2/2+N*N*(N*N+1)/4,'|gradI^2|_*',(N*N-1)**2/N+N*N*(N*N-1)/2)
