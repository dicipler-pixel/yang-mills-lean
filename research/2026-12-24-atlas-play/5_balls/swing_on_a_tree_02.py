# SCRIPT: SWING-ON-A-TREE-02
# His swing (SWING_TEST_01: a line of cells, a mirror at one end, one face) opened onto the ever-branching tree:
# after the swing every cell ends in the same face of step z = q (one line in, q out). Nothing ever reflects from an end:
# the tree is made longer than light can travel in the run. Compare: one face then a matched load (his T2), alternating faces.
import numpy as np
from scipy.optimize import brentq
def run(L,q,signs,T,mirror=-1,pulse=0):
    # energy-normalised right and left movers, face k with rho=sign*(q-1)/(q+1), first face after cell L-1
    M=len(signs); N=L+M; R=np.zeros(N); Lf=np.zeros(N); R[pulse]=1.
    rho=np.zeros(N); rho[L-1:L-1+M]=np.array(signs)*(q-1)/(q+1)   # face after cell j
    tau=np.sqrt(1-rho**2); h=[]
    for t in range(T):
        h.append((R[:L]**2+Lf[:L]**2).sum())
        nR=np.zeros(N); nL=np.zeros(N)
        # amplitude conv: u*sqrt(a). inner side reflection -rho, outer side +rho
        nR[1:]=tau[:-1]*R[:-1]+rho[:-1]*Lf[1:]; nL[:-1]=-rho[:-1]*R[:-1]+tau[:-1]*Lf[1:]
        nR[0]=mirror*Lf[0]; R,Lf=nR,nL
    return np.array(h)
def bound(L,q):
    # standing light in the swing that never leaves: clamp at 0, tree beyond. in the wall band the tree returns all of it.
    # u = sin kx on (0,L); at the first node slope inward side s1=-(u'/ku) = -cot kL ; tree edge seen after node: w0/q... use Y=iw
    G=(q-1)/(q+1); kw=np.arcsin(G); out=[]
    def w(k,sgn=1):   # input reactance of ONE outward line: Y=i w, stable (decaying) root of q t w^2-(q-1)w+t=0
        t=np.tan(k); r=[((q-1)+e*np.sqrt(max((q-1)**2-4*q*t*t,0)))/(2*q*t) for e in(1,-1)]
        return r
    def f(k,e):       # slope balance at node: k cos kL = q*(slope outward) ; outward slope/u/k = -w
        return np.cos(k*L)+q*w(k)[e]*np.sin(k*L)
    for e in(0,1):
        ks=np.linspace(1e-6,kw-1e-9,20001); v=np.array([f(k,e) for k in ks]); 
        for i in np.where(v[:-1]*v[1:]<0)[0]: out.append((e,brentq(f,ks[i],ks[i+1],args=(e,))))
    return kw,out
T=6000
for q in (2,3,5):
    G=(q-1)/(q+1)
    for L in (1,2,4,10,20,40):
        h=run(L,q,[1]*(T//2+5),T); late=h[-1500:]
        kw,b=bound(L,q)
        print('q=%d L=%2d  held late mean %.6f min %.6f max %.6f | one half earlier %.6f | matched load would hold %.1e | wall %.4f  k_wall L/pi=%.3f bound modes (decaying root e=0): %s'%(q,L,late.mean(),late.min(),late.max(),h[2500:3000].mean(),G**(2*(T//(2*L))),kw,kw*L/np.pi,[round(x[1],4) for x in b if x[0]==0]))
q=5; L=10
for name,s in {'all up (the tree)':[1]*3005,'all down (tree run backwards)':[-1]*3005,'up,down,up,down':[1,-1]*1503,'up,up,down,down':[1,1,-1,-1]*752,'random signs':list(np.random.default_rng(1).choice([1,-1],3005)),'three up then plain line':[1,1,1]+[0]*3002,'one up then plain (his T2)':[1]+[0]*3004}.items():
    for mir in(-1,1):
        h=run(L,q,s,T,mirror=mir); print('%-32s inner end %-7s held: t=100 %.4f  t=1000 %.4f  late %.6f'%(name,'clamped' if mir<0 else 'open',h[90:110].mean(),h[950:1050].mean(),h[-1500:].mean()))
