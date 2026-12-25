# SCRIPT: R2C_W_LIB  own rebuild of the opened chain, from the definition of h(k) in the paper, nothing from the maker's scripts
# h = [[M, v+w/z],[v+w z, -M]], z=e^{ik}. Q=(1-h/E)/2. C = block of Q. level nu -> eps=log((1-nu)/nu).
from mpmath import *
def E2(v,w,M,z): return v*v+w*w+M*M+v*w*(z+1/z)
def coeffs(v,w,M,n):
    # Fourier coefficients of 1/E on the circle, trapezoid rule (converges geometrically off the wall)
    a=(v*v+w*w+M*M)/(v*w); r=(-a+sqrt(a*a-4))/2; r=min(abs(r),1/abs(r))
    N=max(int(mp.prec*log(2)/-log(r))+4*n,64); N+=N%2
    vals=[]; s=None
    for j in range(N):
        e=sqrt(E2(v,w,M,expjpi(mpf(2)*j/N)))
        if s is not None and (e*conj(s)).real<0: e=-e
        s=e; vals.append(1/e)
    if vals[0].real<0: vals=[-x for x in vals]
    ws=[expjpi(mpf(-2)*j/N) for j in range(N)]
    return [fsum(vals[j]*ws[(j*m)%N] for j in range(N))/N for m in range(n+1)]   # even in m
def block(v,w,M,L,odd=False):
    g=coeffs(v,w,M,L+1); G=lambda m:g[abs(m)]
    n=2*L-(1 if odd else 0); C=matrix(n,n)
    for i in range(n):
        for j in range(n):
            c,d=i//2,j//2; m=c-d     # coefficient of z^{c-d}: r(z)=sum r_c z^c
            if i%2==j%2: x=(M if i%2==0 else -M)*G(m)
            elif i%2==0: x=v*G(m)+w*G(m-1)   # bond w joins (c,b) and (c+1,a)
            else: x=v*G(m)+w*G(m+1)
            C[i,j]=((1 if i==j else 0)-x)/2
    return C
def levels(C):
    ev=eig(C,left=False,right=False); return sorted([log((1-x)/x) for x in ev if 0<abs(x) and abs(1-x)>0],key=lambda t:abs(t.real))
def formula(v,w,M):
    """the paper's elliptic form with i u -> M"""
    M=mpc(M); a=(v*v+w*w+M*M)/(v*w); r=sqrt(a*a-4); z1=(-a+r)/2; z2=(-a-r)/2
    if abs(z1)>1: z1,z2=z2,z1
    E0=sqrt(E2(v,w,M,1)); Ep=sqrt(E2(v,w,M,-1))
    if E0.real<0:E0=-E0
    if Ep.real<0:Ep=-Ep
    W=(E0+Ep)/2; V=(E0-Ep)/2; k2=(V/W)**2
    K=ellipk(k2); Kp=ellipk(1-k2); D=2*pi*Kp/K
    sn=-1j*M*w/(w*w-V*V)     # iu -> M, so u -> -iM
    om=1j*pi/K*ellipf(asin(sn),k2)
    return D,om,E0,Ep
