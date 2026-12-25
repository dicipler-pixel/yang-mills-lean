# SCRIPT: a1_coin_proof
# Exact proof steps for the coin of trefoil (T=1) and figure-eight (T=3) steps, plus an independent run.
import sympy as S, numpy as np, ctypes, subprocess, math
p,D,F=S.symbols('p D F',real=True)   # p = chance of a trefoil step
w=S.Rational(-1,2)+S.sqrt(3)/2*S.I
# one block: S a S a^m, m = 2 + (number of trefoil steps) mod 3 ; chances m=2:1, m=0:p, m=1:p^2 over 1+p+p^2
Mh=(w**2+p+p**2*w)/(1+p+p**2); Eh=w
X=Mh/(1-Mh); Y=Eh/(1-Eh)
imX=S.factor(S.simplify(S.im(S.radsimp(S.simplify(X))))) if False else None
def reim(z,sub=None):
    n,d=S.fraction(S.together(S.expand(z))); n=S.expand(n); d=S.expand(d); dc=S.expand(S.conjugate(d))
    N=S.expand(n*dc); Q=S.expand(d*dc)
    return S.factor(S.simplify(S.re(N)/S.re(Q))), S.factor(S.simplify(S.im(N)/S.re(Q)))
xr,xi=reim(X); yr,yi=reim(Y)
print('X = M/(1-M): re',xr,' im',xi); print('Y = E/(1-E): re',yr,' im',yi)
print('im X + im Y =',S.factor(S.simplify(xi+yi)))
# one peel stage, symbolic: E=(e0,e1,e2) loses its zeros, M is summed over the runs
e0,mr,mi,er,ei=S.symbols('e0 mr mi er ei',real=True)
M=mr+S.I*mi; E=er+S.I*ei
M2=(1-e0)*M/(1-e0*M); E2=(E-e0)/(1-e0)
print('stage: X2 - (1-e0) X =',S.simplify(M2/(1-M2)-(1-e0)*M/(1-M)),';  (Y2+1) - (1-e0)(Y+1) =',S.simplify(E2/(1-E2)+1-(1-e0)*(E/(1-E)+1)))
# end of the peel: no zeros left. M = -1/2 + i sqrt3/2 D, E = -1/2 + i sqrt3/2 F, D=m1-m2, F=e1-e2
def end(D):
    d=S.sqrt(3)/2*D; q=S.Rational(9,4)+d**2
    return -(S.Rational(3,4)+d**2)/q, d/q
xrE,xiE=end(D); yrE,yiE=end(F)
# fair coin
h=S.Rational(1,2)
J=S.simplify(((xr+yr+1)/yi).subs(p,h)); print('fair coin: conserved J =',J)
sol=S.solve(S.numer(S.together(((xrE+yrE+1)/yiE).subs(D,-F)-J)),F); print('F = e1-e2 at the end:',[S.simplify(s) for s in sol])
f=[s for s in sol if 0<s<=1][0]
print('letters per step =',S.radsimp(S.simplify(2*h*(yiE.subs(F,f)/yi))), ' target (sqrt13-1)/4', float((S.sqrt(13)-1)/4), float(2*h*(yiE.subs(F,f)/yi)))
# any p: polynomial for flips.  rho=share of pairs that stay; hand per step = q rho (D+F); flips=(2p+hand)/6? sum(T-3)=-2p per step
R,Fl=S.symbols('R Fl')
rows=[]
for pv in [S.Rational(1,4),S.Rational(1,3),h,S.Rational(2,3),S.Rational(3,4)]:
    x0r,x0i,y0r,y0i=[S.nsimplify(v.subs(p,pv)) if hasattr(v,'subs') else v for v in (xr,xi,yr,yi)]
    fD=lambda D,F,R:(float(0),)
    g=S.lambdify((D,F,R),[xiE-R*x0i,yiE-R*y0i,xrE+yrE+1-R*(x0r+y0r+1)],'mpmath')
    import mpmath as mp; mp.mp.dps=40
    best=None
    for r0 in (.2,.4,.6,.8):
        try:
            s=mp.findroot(lambda a,b,c:g(a,b,c),(-.5,.5,r0))
            if 0<s[2]<1.0001 and abs(s[0])<=1 and abs(s[1])<=1: best=s
        except Exception as ex: pass
    q=1-pv; hand=mp.mpf(q.p)/q.q*best[2]*(best[0]+best[1]); fl=(2*mp.mpf(pv.p)/pv.q+hand)/6
    rows.append((pv,fl,hand,2*(mp.mpf(q.p)/q.q)*best[2])); print('trefoil chance',pv,'flips',mp.nstr(fl,18),'hand per step',mp.nstr(hand,12),'letters',mp.nstr(rows[-1][3],15), 'poly deg<=3:',mp.findpoly(fl,3,maxcoeff=100000,tol=1e-25))
# independent run
rng=np.random.default_rng(1)
def run(pv,Tb,n=4000,m=20000):
    r=rng.uniform(1.1,2.9,m)*np.sqrt(2)/1.3; f=np.zeros(m)
    for k in range(200): r=np.where(rng.random(m)<pv,1.,float(Tb))-1/r
    for k in range(n): r=np.where(rng.random(m)<pv,1.,float(Tb))-1/r; f+=r<0
    f/=n; return f.mean(),f.std()/m**.5
for pv in (1/4,1/3,1/2,2/3,3/4): print('run T=1/3 trefoil chance %.4f flips %.7f +- %.7f'%((pv,)+run(pv,3)))
for Tb in (4,5,9):
    for q in (.5,.7): print('run T=1/%d trefoil chance %.2f flips %.7f +- %.7f'%((Tb,q)+run(q,Tb,1000)),'formula',(1-q)*q*q/(1-q**3))
