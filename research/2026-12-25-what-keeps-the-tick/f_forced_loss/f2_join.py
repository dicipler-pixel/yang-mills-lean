# SCRIPT: F2_JOIN
# One joining: bs rooms in a row (coefficients r_l -> r_l^bs), then bp rows side by side (kernel -> kernel^bp).
# Turning space S^(n-1). Exact on the diamond ladder; only a stand-in for a flat sheet.
# Derived by hand first: ledger W=1/t goes to (bp/bs) W - (bp-1)(n-2)/6, up to small t.
import numpy as np
from scipy.special import eval_gegenbauer, roots_gegenbauer, ive
class Turn:
    def __init__(s,n,lmax=80,N=400):
        s.n=n;s.l=np.arange(lmax+1)
        if n==2:
            th=np.pi*(np.arange(N)+.5)/N; s.w=np.ones(N)/N; s.P=np.cos(np.outer(s.l,th)); s.dim=np.where(s.l==0,1,2.); s.x=np.cos(th)
        else:
            a=(n-2)/2; s.x,w=roots_gegenbauer(N,a); s.w=w/w.sum()
            s.P=np.array([eval_gegenbauer(l,a,s.x)/eval_gegenbauer(l,a,1.) for l in s.l]); s.dim=1/(s.P**2@s.w)
    def coef(s,logf):
        f=np.exp(logf-logf.max()); c=s.P@(s.w*f); return np.clip(c/c[0],1e-300,None)
    def ker(s,r): return np.clip((s.dim*r)@s.P,1e-300,None)
    def heat(s,t): return np.exp(-s.l*(s.l+s.n-2)*t/2)
    def step(s,r,bs=2,bp=2,order='row'):
        if order=='row': return s.coef(bp*np.log(s.ker(r**bs)))
        return s.coef(bp*np.log(s.ker(r)))**bs
    def W(s,r): return (s.n-1)/(-2*np.log(r[1]))
T={n:Turn(n) for n in (2,3,4,6)}
print('A. ledger lost in one joining from a heat kernel; predicted (b-1)(n-2)/6')
for n in (2,3,4,6):
    for b in (2,3): print('n',n,'b',b,'pred',round((b-1)*(n-2)/6,5),[(t,round(float(1/t-T[n].W(T[n].step(T[n].heat(t),b,b))),5)) for t in (.4,.2,.1,.05)])
def run(n,beta,k=60,bs=2,bp=2,order='row'):
    r=T[n].coef(beta*T[n].x); Ws=[T[n].W(r)]; m=[-np.log(r[1])]
    for j in range(1,k+1):
        r=T[n].step(r,bs,bp,order)
        if r[1]<1e-12: break
        Ws.append(T[n].W(r)); m.append(-np.log(r[1])/bs**j)
    return Ws,m
print('B. cosine rooms: ledger after each joining; tick per original room; last three ticks')
for n in (2,3,4,6):
    for beta in (1.,2.,4.):
        Ws,m=run(n,beta); print('n',n,'beta',beta,'W',np.round(Ws[:12],3).tolist(),'ticks',['%.5g'%x for x in m[-3:]],len(m)-1)
print('C. n=2: loss per joining, against exp(-pi^2/(2t))')
for t in (2.,1.5,1.2,1.,.8,.6): print(t,float(1/t-T[2].W(T[2].step(T[2].heat(t)))),np.exp(-np.pi**2/(2*t)))
print('D. d ln(1/tick)/d beta; predicted 6 ln2/(n-2) for joinings by 2; flat sheet one-loop 2pi/(n-2)')
for n in (3,4,6):
    L=[np.log(1/run(n,b)[1][-1]) for b in (3,4,5,6,8)]; print(n,np.round(np.diff(L)/np.array([1,1,1,2]),4),round(6*np.log(2)/(n-2),4),round(2*np.pi/(n-2),4))
print('E. variants, n=4 beta=3')
for kw in (dict(),dict(order='side'),dict(bs=3,bp=3),dict(bs=4,bp=4),dict(bs=2,bp=3),dict(bs=2,bp=4),dict(bs=3,bp=2)):
    Ws,m=run(4,3.,**kw); print(kw,np.round(Ws[:9],3).tolist(),'tick %.4g steps %d'%(m[-1],len(m)-1))
print('F. more rows than row length 3 against 2, n=4, balance point predicted W=4/3')
for beta in (0.8,1.,1.1,1.2,1.4,1.7,2.): Ws,m=run(4,beta,12,2,3); print(beta,np.round(Ws[:9],3).tolist())
b=3.; print('G. second way: start against Bessel', T[4].coef(b*T[4].x)[1:4], [float(ive(l+1,b)/ive(1,b)) for l in (1,2,3)])
th=np.arccos(T[4].x); t=.1; lk=np.log(th/np.sin(th))-th**2/(4*t); print('one joining t=.1 from the closed kernel', 1/t-T[4].W(T[4].coef(2*lk)))
print('H. S^1: closed row-and-side answer by summing images, t=1:'); th=np.arccos(T[2].x); k=sum(np.exp(-(th+2*np.pi*q)**2/4) for q in range(-6,7)); print(1-T[2].W(T[2].coef(2*np.log(k))))

