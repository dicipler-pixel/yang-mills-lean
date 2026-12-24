
# SCRIPT: CEILING_EVERY_COUPLING
# Q(lam) = min over tau of exp(m*lam*v*tau) * max p_tau / min p_tau ; ceiling 2N Q^2, and SU(2) best-set version.
# KILL: one-square (m=1) exact oscillation of psi above Q, or exact gap above the ceiling, at any tested coupling.
# CONTROL: Q with the coupling divided by 40 in the exponent AND tau optimised must be broken somewhere (teeth).
import numpy as np
x=np.linspace(0,np.pi,2001)[1:-1]; j=np.arange(0,240)/2
chi=np.sin(np.outer(2*j+1,x))/np.sin(x)
def P2(tau):
    c=(2*j+1)*np.exp(-j*(j+1)*tau); mx=(c*(2*j+1)).sum(); mn=(c*(2*j+1)*(-1)**(2*j)).sum()
    return mx,mn,(c@chi).min()
taus=np.geomspace(.12,60,400)
pp=[]
for t in taus:
    a,b,c=P2(t); pp.append(a/b if b>1e-9*a else np.inf)
    if b>1e-9*a and c<b*(1-1e-6): print('SU2 min not at -1',t,b,c)
pp=np.array(pp)
# SU(3)
G=240;a=np.arange(G)*2*np.pi/G+np.pi/G/7; A,B=np.meshgrid(a,a,indexing='ij'); z=np.exp(1j*np.array([A,B,-A-B]))
den=(z[0]-z[1])*(z[0]-z[2])*(z[1]-z[2]); ok=abs(den)>1e-3
n=26; tab=[]
for p in range(n):
    for q in range(n):
        l=[p+q+2,q+1,0]
        num=sum(s*z[0]**l[i]*z[1]**l[k]*z[2]**l[r] for (i,k,r),s in {(0,1,2):1,(1,2,0):1,(2,0,1):1,(0,2,1):-1,(2,1,0):-1,(1,0,2):-1}.items())
        d=(p+1)*(q+1)*(p+q+2)//2; tab.append((d,(p*p+q*q+p*q+3*p+3*q)/3,np.where(ok,num/np.where(ok,den,1),np.nan).ravel()[::7]))
d3=np.array([t[0] for t in tab]);c3=np.array([t[1] for t in tab]);X3=np.array([t[2] for t in tab]).real
def P3(tau):
    w=d3*np.exp(-c3*tau); mn=np.nanmin(w@X3); mx=(w*d3).sum(); return mx/mn if mn>1e-9*mx else np.inf
t3=np.geomspace(.15,40,160); pp3=np.array([P3(t) for t in t3])
xx=(np.arange(4000)+.5)*np.pi/4000; hw=np.sin(xx)**2; K=2*np.cos(xx)
def bath(M):
    best=0
    for c in np.linspace(-2,2,81):
        o=np.argsort(abs(K-c)); w=hw[o];k=K[o]
        def cs(f): s=np.cumsum(f); return (M-1)*s+s[-1]
        Z=cs(w);k1=cs(w*k)/Z;k2=cs(w*k*k)/Z; best=max(best,((1-k2/4)/(k2-k1**2)).max())
    return best
def Q(l,N,m): 
    v=4. if N==2 else 4.5
    T,PP=(taus,pp) if N==2 else (t3,pp3); q=np.exp(m*l*v*T)*PP; i=int(np.argmin(q)); return q[i],T[i]
def one2(l,n=160):
    J=np.arange(n)/2; H=np.diag(4*J*(J+1)+2*l)-l*(np.eye(n,k=1)+np.eye(n,k=-1)); w,v=np.linalg.eigh(H)
    s=np.arange(1,n+1); psi1=abs((v[:,0]*s).sum()); psim=abs((v[:,0]*s*(-1)**(s-1)).sum()); return w[1]-w[0],psi1/psim
print('d=3 (m=4): lam  Q2 tau 4Q^2 best-set | Q3 tau 6Q^2')
for l in(.001,.003,.01,.03,3/32,2/15,.3,1.):
    q,t=Q(l,2,4);r,u=Q(l,3,4); print('%.4f %.4g %.2f %.4g %.4g | %.4g %.2f %.4g'%(l,q,t,4*q*q,4*bath(q*q) if q<1e6 else np.nan,r,u,6*r*r))
print('one square SU2 m=1: lam gap osc(psi) Q  4*best-set  verdict | control osc with lam/40')
for l in(.01,.1,.5,1.,2.,5.,10.):
    g,o=one2(l);q,_=Q(l,2,1);c,_=Q(l/40,2,1); B4=4*bath(q*q) if q<1e6 else 4*q*q
    print(l,round(g,4),'%.4g %.4g %.4g'%(o,q,B4),'ok' if o<=q and g<=B4 else 'FAIL','control', 'broken as it should' if o>c else 'not broken',round(c,4))
