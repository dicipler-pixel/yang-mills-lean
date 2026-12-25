# SCRIPT: K8_PEEL_EXACT
# Exact peeling of the random trefoil/figure-eight ladder. Word = X S Y S X S Y ... in <S,U|S^2,U^3>, Y=U, X=U^(2+j), j ones between threes.
# A letter with exponent 0 lets S S cancel, so its two neighbours merge. Peel zeros of X, then of Y, and repeat; n = pairs left per step.
# x=E[w^X], y=E[w^Y], w=e^{2 pi i/3}. Merge at X zeros (prob a): n->n(1-a), x->(x-a)/(1-a), y->(1-a)y/(1-a y).
from mpmath import mp, mpf, mpc, exp, pi, sqrt, identify, findpoly
mp.dps=90
w=mpc(-0.5,sqrt(mpf(3))/2)
def flips(p,show=False):
    p=mpf(p); q=1-p; n=p; x=w**2*p/(1-q*w); y=w; k=0
    while True:
        a=(1+2*x.real)/3
        if show and k<8: print('  peel',k,'pairs/step',mp.nstr(n,12),'zero chance',mp.nstr(a,10))
        if k>1 and abs(a)<mpf(10)**(-mp.dps+6) : break
        n*=1-a; x,y=(x-a)/(1-a),(1-a)*y/(1-a*y); x,y=y,x; k+=1
        if k>20000: break
    hand=n*(x.imag+y.imag)*2/sqrt(3)
    return (hand-(2*p-2))/6,k,n
for p in ('0.2','0.35','0.5','0.7'):
    f,k,n=flips(p,p=='0.5'); print(p,mp.nstr(f,30),'peels',k,'letters left/step',mp.nstr(2*n,20),'poly',findpoly(f,3,maxcoeff=20000,tol=1e-35))
