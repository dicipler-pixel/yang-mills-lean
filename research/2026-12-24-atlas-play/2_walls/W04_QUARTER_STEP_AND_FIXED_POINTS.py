# SCRIPT: W04_QUARTER_STEP_AND_FIXED_POINTS
import numpy as np, mpmath as mp
def corr(hop,M,L,N,rev=False):
    # hop: dict r->t : amplitude a_c - b_{c-r}: q=sum t e^{-ikr}
    k=2*np.pi*(np.arange(N)+0.5)/N
    q=sum(t*np.exp(-1j*k*r) for r,t in hop.items());qb=sum(t*np.exp(1j*k*r) for r,t in hop.items())
    E=np.sqrt(M*M+q*qb+0j);E=np.where(E.real<0,-E,E)
    nc=(L+1)//2;d=np.arange(-nc-6,nc+7);g=(np.exp(1j*np.outer(d,k))@(1/E))/N;o=nc+6
    F=np.zeros((2*nc,2*nc),complex);i,j=np.indices((nc,nc));x=i-j+o
    F[::2,::2]=M*g[x];F[1::2,1::2]=-M*g[x]
    F[::2,1::2]=sum(t*g[x-r] for r,t in hop.items());F[1::2,::2]=sum(t*g[x+r] for r,t in hop.items())
    return F[:L,:L],E
def par(v,w,M):
    M=mp.mpc(M);E0=mp.sqrt((v+w)**2+M**2);Ep=mp.sqrt((w-v)**2+M**2)
    wp=(E0+Ep)/2;vp=(E0-Ep)/2;m=(vp/wp)**2;K=mp.ellipk(m);Kp=mp.ellipk(1-m)
    s=-1j*M*w/(w*w-vp*vp);om=1j*mp.pi/K*mp.ellipf(mp.asin(s),m)
    return complex(2*mp.pi*Kp/K),complex(om)
print('A. measured from raw block levels only: 2pi/Delta and omega/Delta just past the wall')
for v,g in ((.5,.55),(.5,.8),(.5,1.0),(.3,.9),(.8,1.1),(.5,.4),(.3,.5)):
    M=1e-3+1j*g; F,E=corr({0:v,1:1.},M,320,120000)
    nu=np.linalg.eigvals((np.eye(320)-F)/2)
    e=np.log((1-nu)/nu); e=e[abs(e.real)<13]
    D,o=par(v,1,M)
    # pick measured nearest to om and om+D (mod 2pi i)
    def near(t):
        d=(e-t+0j);d=d.real+1j*((d.imag+np.pi)%(2*np.pi)-np.pi);return t+d[np.argmin(abs(d))]
    e0=near(o);e1=near(o+D);Dm=e1-e0
    print('v',v,'gamma',g,'2pi/Delta',np.round(2*np.pi/Dm,5),'omega/Delta',np.round(e0/Dm,5),'miss',f'{abs(e0-o):.1e} {abs(Dm-D):.1e}')
print('B. exact limit m=0+: Im(2pi/Delta), Re(omega/Delta), avg vs closed chain sqrt(4vw)')
rng=np.random.default_rng(1);bad=[0,0,0]
for _ in range(300):
    v=rng.uniform(.05,.95);g=rng.uniform(1-v,1+v);D,o=par(v,1,mp.mpc(1e-14,g))
    x=2*np.pi/D;y=o/D
    ep=np.sqrt(g*g-(1-v)**2)/np.sqrt(4*v);b=float(mp.ellipk(1-ep**2)/(2*mp.ellipk(ep**2)))
    bad=[max(bad[0],abs(abs(x.imag)-.5)),max(bad[1],min(abs(abs(y.real)-.25),1)),max(bad[2],abs(x.real-b))]
print('worst of 300',bad)
print('C. other end (cut through v): odd block levels vs guess')
for M in (.4,.3j,.4+.17j):
    F,E=corr({0:.5,1:1.},M,61,4000);nu=np.linalg.eigvals((np.eye(61)-F)/2);e=np.log((1-nu)/nu);e=e[abs(e.real)<14]
    D,o=par(.5,1,M);print(M,'Delta',np.round(D,5),'omega',np.round(o,5),'levels',np.round(sorted(e,key=lambda x:x.real),5))
print('D. longer hopping: does the odd block parity see only k=0 and k=pi?')
for hop in ({0:.5,1:1.},{0:.5,1:1.,2:.3},{0:.5,1:1.,2:.3,-1:-.2},{0:1.,1:.5},{0:.2,1:1.,2:.6,3:-.25},{0:.3,1:.4,2:1.},{-1:1.,0:.3,1:.2}):
  for M in (.4,.3+.15j,.02+.7j):
    r=[]
    for L in (61,121,201):
        F,E=corr(hop,M,L,20000);r.append(np.linalg.det(F))
    S0=sum(hop.values());Sp=sum(t*(-1)**k for k,t in hop.items())
    pr=np.sqrt(M*M+S0**2+0j)*np.sqrt(M*M+Sp**2+0j)
    print(hop,M,'gap',round(E.real.min(),4),'det',np.round(r,5),'M/sqrt(E0Epi)',np.round(M/np.sqrt(pr),5))
