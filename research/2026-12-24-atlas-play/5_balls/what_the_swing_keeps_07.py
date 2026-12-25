# SCRIPT: WHAT-THE-SWING-KEEPS-07
# Mining SWING-ON-A-TREE-02. (1) the clean held shares; (2) up-down-up-down equals the tree; (3) a tree of finite depth, then a matched line;
# (4) phase of the return at the wall.
import numpy as np
from scipy.optimize import brentq
def run(L,rh,T,mirror=-1,pulse=0,every=1):
    M=len(rh); N=L+M; R=np.zeros(N); Lf=np.zeros(N); R[pulse]=1.; rho=np.zeros(N); rho[L-1:L-1+M]=rh; tau=np.sqrt(1-rho**2); h=np.zeros(T)
    for t in range(T):
        h[t]=(R[:L]**2+Lf[:L]**2).sum(); nR=np.zeros(N); nL=np.zeros(N)
        nR[1:]=tau[:-1]*R[:-1]+rho[:-1]*Lf[1:]; nL[:-1]=-rho[:-1]*R[:-1]+tau[:-1]*Lf[1:]; nR[0]=mirror*Lf[0]; R,Lf=nR,nL
    return h
def G_(q): return (q-1)/(q+1)
print('1. still part: two still states (rate 0 and rate half a turn) keep L/(L+1/(q-1))^2, 1/(q-1)=what the whole outside tree resists')
def rungs(L,q):
    kw=np.arcsin(G_(q)); w=lambda k:((q-1)-np.sqrt(max((q-1)**2-4*q*np.tan(k)**2,0)))/(2*q*np.tan(k)); out=[]
    # decaying inward->outward solution uses the large root W (current-like); node balance cos kL + q*W*sin... solved below for both roots
    W=lambda k:((q-1)+np.sqrt(max((q-1)**2-4*q*np.tan(k)**2,0)))/(2*q*np.tan(k))
    f=lambda k:np.cos(k*L)+q*W(k)*np.sin(k*L); ks=np.linspace(1e-6,kw-1e-10,40001); v=np.array([f(k) for k in ks])
    for i in np.where(v[:-1]*v[1:]<0)[0]:
        k=brentq(f,ks[i],ks[i+1]); 
        # energy split: in swing (u=sin kx): L ; outside: sum over generations ; per edge energy a*(u^2+u'^2/k^2), decays by factor lam each generation
        u,v0=np.sin(k*L),np.cos(k*L); v1=v0/q; E1=q*(u*u+v1*v1); u2=u*np.cos(k)+v1*np.sin(k); v2=(-u*np.sin(k)+v1*np.cos(k))/q; E2=q*q*(u2*u2+v2*v2); lam=E2/E1
        out.append((k,L/(L+E1/(1-lam)),lam))
    return out
for q in (2,3,5):
    for L in (1,2,4,10,20,40):
        h=run(L,G_(q)*np.ones(2005),4000)[-1500:].mean(); st=L/(L+1/(q-1))**2; b=rungs(L,q)
        # overlap^2 of a one-cell pulse with a +-k pair and with the pi-shifted twins: 4 * (1/(2L_tot)) * L/L_tot, L_tot=L/share
        dyn=sum(4*(s/L)/2*s for k,s,lam in b); print('  q=%d L=%2d run %.5f | still %.5f + ringing %.5f = %.5f | rungs below the wall %d'%(q,L,h,st,dyn,st+dyn,len(b)))
    print('  q=%d long swing limit (2/pi) arcsin Gamma = %.5f'%(q,2/np.pi*np.arcsin(G_(q))))
print('2. up-down-up-down against all-up, step by step, largest difference of held share:')
for L in (3,4,9,10):
    a=run(L,.6666666666666666*np.ones(1005),2000); al=2/3*np.array([1,-1]*503)[:1005]
    print('  L=%d same mirror %.1e  opposite mirror %.1e'%(L,abs(a-run(L,al,2000)).max(),abs(a-run(L,al,2000,mirror=1)).max()))
print('3. n branchings, then a plain matched line: share held after T=2e5 steps, L=10, q=5')
for n in (1,2,3,4,5,6,7,8):
    N=n+1; rh=np.r_[2/3*np.ones(n),0.]; L=10
    # one-step matrix spectral: slowest leak
    D=L+n+1; V=np.zeros((2*D,2*D)); rho=np.zeros(D); rho[L-1:L-1+n]=2/3; tau=np.sqrt(1-rho**2)
    for j in range(D):
        if j+1<D: V[j+1,j]+=tau[j]; V[j,D+j+1]+=0; 
        V[D+j,j]+=-rho[j]
        if j+1<D: V[j+1,D+j+1]+=rho[j]; V[D+j,D+j+1]+=tau[j]
    V[0,D]=-1; ev=np.linalg.eigvals(V); m=np.sort(-np.log(np.abs(ev)+1e-300)); print('  n=%d leak rates (amplitude per step) slowest: still %.4e  x4^... ; then %s'%(n,m[0],['%.3e'%x for x in m[2:8:2]]))
print('4. phase of the return below the wall, Smith point e^{i th} (reference 1/sqrt q); slope of phase against distance to the wall')
q=5; kw=np.arcsin(2/3); W=lambda k:((q-1)+np.sqrt((q-1)**2-4*q*np.tan(k)**2))/(2*q*np.tan(k))*np.sqrt(q); th=lambda k:2*np.arctan(1/W(k))
for d in (1e-2,1e-3,1e-4,1e-5): 
    e=d*1e-3; k=kw-d; sl=(th(k+e)-th(k-e))/(2*e); print('  distance %.0e phase %.5f deg (wall 90) delay %.3f  delay*sqrt(distance) %.5f'%(d,np.degrees(th(k)),sl,sl*np.sqrt(d)))
