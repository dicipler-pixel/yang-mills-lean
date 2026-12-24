
# SCRIPT: CEILING_NUMBERS
# KILL CONDITIONS (set before the run)
#  K1 a law on SU(2) or SU(3) with |grad T|<=t and D/V above the claimed R(t)      -> inequality broken
#  K2 one-square exact gap above the ceiling, or below the floor                      -> broken
#  K3 a unit pair v,w in irrep r with sum_a |<w|t_a|v>|^2 above g_r                    -> gradient constant broken
#  K4 the worst tent is not at the equator                                           -> use the scan value instead
# CONTROL: R(t/2) must FAIL on the tent with t (else test has no teeth).
import numpy as np
from fractions import Fraction as Fr
rng=np.random.default_rng(1)
xg,wg=np.polynomial.legendre.leggauss(80)
def tent(t,c0):
    I=[0,0,0]
    for a,b in((0,c0),(c0,np.pi)):
        if b-a<1e-14: continue
        x=(a+b)/2+(b-a)/2*xg; w=(b-a)/2*wg*np.sin(x)**2*np.exp(-4*t*abs(x-c0)); K=2*np.cos(x)
        for j in range(3): I[j]+=(w*K**j).sum()
    m=I[1]/I[0]; k2=I[2]/I[0]
    return (1-k2/4)/(k2-m*m)
def R2(t):
    g=np.linspace(0,np.pi,2001); v=[tent(t,c) for c in g]; i=int(np.argmax(v)); return v[i],g[i]
CS=lambda t,CF:(t+np.sqrt(CF+t*t))**2
# ---- SU(2) constants
n12=6*6*(Fr(6)/Fr(9,2)+Fr(6)/Fr(13,2)); n1=6*Fr(6)/Fr(13,2)+4*Fr(9,8)
th2=Fr(3,4)*n12+2*n1; E2=n12/2+Fr(8,9)*n1
S3=32*(Fr(3,8)*n12+Fr(2,3)*n1); S4=Fr(3,8)*n12**2+2*Fr(2,3)*n12*n1+Fr(10,9)*n1**2
print('SU2 n_half,n_1,theta2,E2,S3,S4',n12,n1,th2,E2,S3,S4,[float(z) for z in(n12,n1,th2,E2,S3,S4)])
def su2(l):
    B=l/3; b=2/3; L=16*B+2*float(E2)*B*B; D=(1-L)**2-4*b*(float(S3)*B**3+float(S4)*B**4)
    if D<0 or L>=1: return None
    rho=(1-L-np.sqrt(D))/(2*b)
    t=4*B+B*B*(float(n12)/np.sqrt(2)+float(n1))+ (2*np.sqrt(2)/3)*rho
    return D,rho,t
lo,hi=.09,.12
for _ in range(60):
    m=(lo+hi)/2
    if su2(m): lo=m
    else: hi=m
END2=np.floor(lo*1e6)/1e6; print('SU2 range end',lo)
l=Fr(int(END2*10**6),10**6);B=l/3;L=16*B+2*E2*B*B;print(' exact D at rounded end >0:',(1-L)**2-Fr(8,3)*(S3*B**3+S4*B**4)>0,float(L))
# ---- SU(3) constants
g1=max((lambda s:0.5*((s**2).sum(0)-s.sum(0)**2/3).max())(np.sin(np.array([a,b,-a-b]))) for a,b in [np.meshgrid(np.linspace(0,2*np.pi,2401),np.linspace(0,2*np.pi,2401))])
print('SU3 sup |grad Re tr U|^2 (grid)',g1)
def su3(l):
    B=3*l/16; b=5/24; E=91247/1122; L=20*B+2*E*B*B; D=(1-L)**2-4*b*(25240616/3927*B**3+82986854996/2622675*B**4)
    if D<0: return None
    rho=(1-L-np.sqrt(D))/(2*b)
    t=4*B*np.sqrt(1.033)+B*B*(44964/187/np.sqrt(2)+1422/85*np.sqrt(8/3)+1352/99)+0.75/np.sqrt(2)*rho
    return D,rho,t
def simple(l,N):
    lc=(N*N-1)/(4*N*(N+2)); s=np.sqrt(max(0,1-l/lc)); b=(N+2)/(N*(N*N-1)); th=(1-s)/(2*b)
    return s,th,np.sqrt(2)*N/(N*N-1)*th
# one-square gaps
def one2(l,n=60):
    j=np.arange(n)/2; H=np.diag(4*j*(j+1)+2*l)-l*(np.eye(n,k=1)+np.eye(n,k=-1)); w=np.linalg.eigvalsh(H); return w[1]-w[0]
def one3(l,n=14):
    ix={(p,q):i for i,(p,q) in enumerate((p,q) for p in range(n) for q in range(n))}; H=np.zeros((n*n,)*2)
    for (p,q),i in ix.items():
        H[i,i]=4*(p*p+q*q+p*q+3*p+3*q)/3+3*l
        for d in((1,0),(-1,1),(0,-1)):
            k=ix.get((p+d[0],q+d[1]))
            if k is not None: H[i,k]-=l/2; H[k,i]-=l/2
    w=np.linalg.eigvalsh(H); return w[1]-w[0]
print('SU2: lam floor(ext) t R ceiling | simple t, simple ceiling | HolleyStroock | 4CF(2-s) valid? | one square gap | t/2 control')
for l in(.001,.01,.02,.03,.041,.05,.07,3/32,END2):
    D,rho,t=su2(l); r,c=R2(t); s,th,ts=simple(l,2); rs=R2(ts)[0]
    print('%.6f %.5f t=%.5f %.6f chi0/pi=%.3f | %.5f %.5f %.5f| %.2f | %.4f %s | %.6f'%(l,3*np.sqrt(D),t,4*r,c/np.pi,ts,4*rs,4*CS(ts,.75),4*np.exp(4*th/.75),3*(2-s),l<9/25*3/32,one2(l)), 'K2 ok' if 3*np.sqrt(D)<=one2(l)<=4*r else 'K2 FAIL')
print('SU3')
for l in(.001,.01,.025,.05,.08,.1,.12,2/15,.1435416):
    D,rho,t=su3(l); s,th,ts=simple(l,3); r=CS(t,4/3)
    print('%.6f %.5f t=%.5f %.6f | %.5f %.5f | %.1f | %.4f %s | %.6f'%(l,16/3*np.sqrt(D),t,4*r,ts,4*CS(ts,4/3),6*np.exp(4*th*.75),16/3*(2-s),l<9/25*2/15,one3(l)),'K2 ok' if 16/3*np.sqrt(D)<=one3(l)<=4*r else 'K2 FAIL')
# K1 SU(2): random Lipschitz class laws
x=np.linspace(0,np.pi,4001); worst=0; ctl=0
for t in(.05,.3,.7,1.5):
    R=R2(t)[0]
    for k in range(3000):
        kn=np.sort(rng.uniform(0,np.pi,rng.integers(1,5))); sg=rng.choice([-1,1],len(kn)+1)*rng.choice([1,rng.uniform()])
        h=np.concatenate([[0],np.cumsum(4*t*sg[np.searchsorted(kn,(x[1:]+x[:-1])/2)]*np.diff(x))])
        p=np.sin(x)**2*np.exp(h); p/=p.sum(); K=2*np.cos(x); m=p@K; v=p@K**2-m*m; q=(1-p@K**2/4)/v
        worst=max(worst,q/R); ctl=max(ctl,q/R2(t/2)[0]) if k<20 else ctl
    print('K1 SU2 t=%.2f worst ratio/R so far %.6f  R=%.4f CS=%.4f control tent(t)/R(t/2)=%.3f'%(t,worst,R,CS(t,.75),R/R2(t/2)[0]))
# K1 SU(3)
G=360; a=np.arange(G)*2*np.pi/G; A,Bb=np.meshgrid(a,a,indexing='ij'); Th=np.array([A,Bb,-A-Bb]); z=np.exp(1j*Th); K=z.sum(0)
W=(abs((z[0]-z[1])*(z[0]-z[2])*(z[1]-z[2]))**2); W/=W.sum(); print('SU3 Haar E|K|^2',(W*abs(K)**2).sum())
def grad(T): # d/dA,d/dB of T(A,B) restricted to torus; dual metric
    d1=(np.roll(T,-1,0)-np.roll(T,1,0))/(2*a[1]); d2=(np.roll(T,-1,1)-np.roll(T,1,1))/(2*a[1])
    # T extended with d3=0 gauge: components (d1,d2,0) minus mean
    m=(d1+d2)/3; return np.sqrt(.5*((d1-m)**2+(d2-m)**2+m**2))
print('grad check Re K err',abs(grad(K.real)**2-.5*((np.sin(Th)**2).sum(0)-np.sin(Th).sum(0)**2/3)).max())
for t in(.05,.415,1.27,3.):
    best=0
    for k in range(300):
        c=(rng.normal()+1j*rng.normal())*rng.choice([0,.5]); e=rng.choice([.02,.2,1.]); al=rng.choice([0,0,rng.normal()])
        T=-np.sqrt(abs(K-c)**2+e)+al*(K**2).real*.2+al*.3*abs(K)**2
        T*=t/grad(T).max(); p=W*np.exp(2*(T-T.max())); p/=p.sum(); m=(p*K).sum(); k2=(p*abs(K)**2).sum(); best=max(best,.5*(3-k2/3)/(k2-abs(m)**2))
    print('K1 SU3 t=%.3f best found D/V %.4f  bound %.4f  bound(t/2) %.4f'%(t,best,CS(t,4/3),CS(t/2,4/3)))
# K3 gradient constants: alternating maximisation
gm=[]
for i in range(3):
    for j in range(i):
        m=np.zeros((3,3),complex); m[i,j]=m[j,i]=.5; gm.append(m); m=np.zeros((3,3),complex); m[i,j]=.5j; m[j,i]=-.5j; gm.append(m)
gm+= [np.diag([.5,-.5,0]).astype(complex),np.diag([1,1,-2]).astype(complex)/(2*np.sqrt(3))]
sq=[];s2=2**-.5
for i in range(3):
    for j in range(i+1):
        v=np.zeros(9); v[3*i+j]+=1; v[3*j+i]+=1; sq.append(v/np.linalg.norm(v))
S=np.array(sq); six=[S@(np.kron(g,np.eye(3))+np.kron(np.eye(3),g))@S.T for g in gm]
ad=[np.array([[2*np.trace((g@h-h@g).conj().T@k).conj() for h in gm] for k in gm]) for g in gm]
def sup(ts):
    ts=np.array(ts);n=ts.shape[1];b=0
    for _ in range(60):
        v=rng.normal(size=n)+1j*rng.normal(size=n);v/=np.linalg.norm(v);w=rng.normal(size=n)+0j;w/=np.linalg.norm(w)
        for _ in range(300):
            c=np.einsum('i,aij,j->a',w.conj(),ts,v); w=np.einsum('a,aij,j->i',c.conj(),ts,v); w/=np.linalg.norm(w)
            c=np.einsum('i,aij,j->a',w.conj(),ts,v); v=np.einsum('a,aij,i->j',c.conj(),ts,w.conj()).conj(); v/=np.linalg.norm(v)
        b=max(b,(abs(np.einsum('i,aij,j->a',w.conj(),ts,v))**2).sum())
    return b
print('K3 sup: F',sup(gm),'<=0.5; 6',sup(six),'<=2.6667; 8',sup(ad),'<=1; Casimirs',[np.trace(sum(t@t for t in q)).real/len(q[0]) for q in(gm,six,ad)])
