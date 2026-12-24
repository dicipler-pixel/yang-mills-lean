# SCRIPT: COMBINED-WINDOW-01
# Three dimensions, SU(2) and SU(3). Interval arithmetic (mpmath.iv): every printed digit is rounded the safe way.
# FLOOR. c*max(s, min(y*, s/kappa)), s = sqrt(D) of the extended majorant, A = first-order budget.
#   Why it proves its claim: y* is evaluated as an interval; the lower end is printed, rounded down.
# CEILING, SU(2). 4*max over chi0 of R(chi0), R = E(1-K^2/4)/Var K under the tent sin^2(chi)exp(-4t|chi-chi0|).
#   Why: two tents whose centres differ by delta have pointwise ratio within exp(4t delta). R is a quotient of two
#   integrals (Var K = min over m of the integral of (K-m)^2 p, over the integral of p), so the normalisation cancels and
#   R changes by at most exp(8t delta). Cells of half-width delta covering [0,pi/2] therefore cover every chi0; chi0 -> pi-chi0 is a symmetry.
# Kill lines: a cell that cannot be brought under the target; a floor above the exact one-square gap; a floor below the old ones;
#   a random budget matrix with an eigenvalue below y*; the control (target lowered by 1 percent) must fail.
from fractions import Fraction as F
from decimal import Decimal, ROUND_FLOOR, ROUND_CEILING
import numpy as np, mpmath
from mpmath import iv
iv.dps=30
q=lambda f:iv.mpf(f.numerator)/iv.mpf(f.denominator)
def lo(x): return mpmath.mpf(x.a)
def hi(x): return mpmath.mpf(x.b)
def dn(x,d=3): return Decimal(mpmath.nstr(lo(x),25)).quantize(Decimal(10)**-d,ROUND_FLOOR)
def up(x,d=3): return Decimal(mpmath.nstr(hi(x),25)).quantize(Decimal(10)**-d,ROUND_CEILING)
P={2:dict(cas=F(3,4),b=F(2,3),E2=F(644,13),S3=F(15456,13),S4=F(1241685,338),A=16,den=3),
   3:dict(cas=F(4,3),b=F(5,24),E2=F(91247,1122),S3=F(25240616,3927),S4=F(82986854996,2622675),A=20,den=F(16,3))}
def data(N,lam):
    p=P[N]; B=lam/p['den']; A=p['A']*B; L=A+2*p['E2']*B**2; D=(1-L)**2-4*p['b']*(p['S3']*B**3+p['S4']*B**4)
    assert L<1 and D>0
    s=iv.sqrt(q(D)); rho=(q(1-L)-s)/q(2*p['b']); c=4*p['cas']; e=-lam/2 if N==3 else F(0)
    return p,B,A,s,rho,c,e
def ystar(k,sg,AA): return (1+k*sg-iv.sqrt((1-k*sg)**2+4*k*AA))/(2*k)
def floors(N,lam):
    p,B,A,s,rho,c,e=data(N,lam); k=q(F(2,3)); y=ystar(k,s+q(A+e/c),q(A)*(1-s))
    best=max(lo(s),min(lo(y),lo(s/k))); return dn(q(c)*s),dn(q(c)*iv.mpf(best)),lo(q(c)*iv.mpf(best))
def plain(N,lam):   # STRONGER_FLOOR.md, simple majorant
    lc=F(3,32) if N==2 else F(2,15)
    if lam>lc: return None
    x=lam/lc; s=iv.sqrt(q(1-x)); c=4*P[N]['cas']; e=-lam/2 if N==3 else F(0); k=q(F(2,3))
    y=ystar(k,s+q(x/2+e/c),q(x/2)*(1-s)); return dn(q(c)*iv.mpf(max(lo(s),min(lo(y),lo(s/k)))))
def tval(N,lam):
    p,B,A,s,rho,c,e=data(N,lam); r2=iv.sqrt(iv.mpf(2))
    if N==2: return 4*q(B)+q(B*B)*(q(F(1056,13))/r2+q(F(261,26)))+2*r2/3*rho
    return 4*q(B)*iv.sqrt(q(F(1033,1000)))+q(B*B)*(q(F(44964,187))/r2+q(F(1422,85))*iv.sqrt(q(F(8,3)))+q(F(1352,99)))+3*r2/8*rho
def R(t,c0):
    a=4*t; c=iv.mpf(c0); pi=iv.pi; El=iv.exp(-a*c); Er=iv.exp(-a*(pi-c))
    I={0:(2-El-Er)/a}
    for n in (1,2,3,4): I[n]=(2*a*iv.cos(n*c)-a*El-a*Er*(-1)**n)/(a*a+n*n)
    m0=(I[0]-I[2])/2; m1=(I[1]-I[3])/2; m2=(I[0]-I[4])/2      # integrals of sin^2, sin^2*K, sin^2*K^2, K=2cos
    return (m0-m2/4)/(m2-m1*m1/m0)
def certify(t,target,limit=200000):
    tt=iv.mpf(hi(t)); T=mpmath.mpf(target); st=[(mpmath.mpf(0),mpmath.mpf('1.5708'))]; n=0
    while st:
        u,v=st.pop(); n+=1; m=(u+v)/2; dl=iv.mpf(v-u)/2; r=R(tt,m)*4
        if hi(r*iv.exp(8*tt*dl))<T: continue
        if hi(r)>=T or n>limit: return False,n
        st+=[(u,m),(m,v)]
    return True,n
def gap2(l,M=80):
    n=np.arange(1,M+1);H=np.diag((n**2-1.))+2*l*np.eye(M);i=np.arange(M-1);H[i,i+1]=H[i+1,i]=-l
    E=np.linalg.eigvalsh(H);return E[1]-E[0]
def gap3(l,M=24):
    st=[(a,b) for a in range(M) for b in range(M) if a+b<M];ix={a:i for i,a in enumerate(st)};H=np.zeros((len(st),)*2)
    for (a,b),i in ix.items():
        H[i,i]=4*(a*a+b*b+a*b+3*a+3*b)/3+3*l
        for w in ((a+1,b),(a-1,b+1),(a,b-1)):
            if w in ix: H[ix[w],i]-=l/2;H[i,ix[w]]-=l/2
    E=np.linalg.eigvalsh(H);return E[1]-E[0]
if __name__=='__main__':
    print('FLOOR  N lam | old | stronger, simple | extended | combined | one square')
    for N,LL in ((2,'0.01 0.03 0.05 0.07 0.09 0.09375 0.0997'),(3,'0.01 0.025 0.05 0.08 0.1 0.12 0.13 0.14')):
        for x in LL.split():
            lam=F(x); ext,com,v=floors(N,lam); lc=.09375 if N==2 else 2/15; old=4*float(P[N]['cas'])*max(0,1-float(lam)/lc)**.5
            g=(gap2 if N==2 else gap3)(float(lam)); pl=plain(N,lam)
            assert com>=ext and (pl is None or com>=pl) and float(v)<=g
            print('  ',N,x,'|',int(old*1000)/1000,'|',pl,'|',ext,'|',com,'| %.4f'%g)
    print('CEILING SU(2): all tent centres covered')
    for x,T in (('0.01','3.073'),('0.02','3.157'),('0.03','3.255'),('0.05','3.511'),('0.07','3.909'),('0.09375','4.991'),('0.099747','6.325')):
        t=tval(2,F(x)); ok,n=certify(t,T); bad,_=certify(t,mpmath.mpf(T)*mpmath.mpf('0.99')); mid=hi(4*R(iv.mpf(hi(t)),mpmath.pi/2))
        assert ok and not bad; print('  ',x,'gap <=',T,'PROVED with',n,'cells; centre value %.5f'%float(mid),'; control fails as it must')
    print('CEILING SU(3), Theorem 1')
    for x in '0.01 0.025 0.05 0.08 0.1 0.12 0.13 0.14'.split():
        t=tval(3,F(x)); print('  ',x,up(4*(t+iv.sqrt(q(F(4,3))+t*t))**2))
    rng=np.random.default_rng(3); worst=9; k=2/3
    for _ in range(200000):           # budgets: low column u<=b-A, u+v<=b; high column p+p2<=b
        b=rng.random()*.98; A=rng.random()*b; u=rng.random()*(b-A); v=rng.random()*(b-u); p=rng.random()*b; p2=rng.random()*(b-p)
        # (1-y)a=ua+ph, (1-ky)h=va+p2 h -> k y^2 -[(1-p2)+k(1-u)]y+(1-u)(1-p2)-pv=0
        B_=(1-p2)+k*(1-u); C_=(1-u)*(1-p2)-p*v; y=(B_-(B_*B_-4*k*C_)**.5)/(2*k)
        sg=1-b+A; ys=(1+k*sg-((1-k*sg)**2+4*k*A*b)**.5)/(2*k); worst=min(worst,y-min(ys,(1-b)/k))
    assert worst>-1e-12; print('BUDGET TEST smallest (eigenvalue - floor) over 200000 matrices: %.2e'%worst)
    b,A=.4,.25; sg=1-b+A; ys=(1+k*sg-((1-k*sg)**2+4*k*A*b)**.5)/(2*k); u,v,p=b-A,A,b
    B_=1+k*(1-u); C_=(1-u)-p*v; print('   extreme budget reaches the formula exactly: %.1e'%abs((B_-(B_*B_-4*k*C_)**.5)/(2*k)-ys))
