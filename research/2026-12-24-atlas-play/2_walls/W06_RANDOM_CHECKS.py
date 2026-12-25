# SCRIPT: W06_RANDOM_CHECKS
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, mpmath as mp
from scipy.optimize import brentq
def par(v,w,M):
    M=mp.mpc(M);E0=mp.sqrt((v+w)**2+M**2);Ep=mp.sqrt((w-v)**2+M**2)
    wp=(E0+Ep)/2;vp=(E0-Ep)/2;m=(vp/wp)**2;K=mp.ellipk(m);Kp=mp.ellipk(1-m)
    s=-1j*M*w/(w*w-vp*vp);om=1j*mp.pi/K*mp.ellipf(mp.asin(s),m)
    return complex(2*mp.pi*Kp/K),complex(om),complex(M/mp.sqrt(E0*Ep))
def F(v,w,M,L,N):
    k=2*np.pi*(np.arange(N)+.5)/N;E=np.sqrt(M*M+v*v+w*w+2*v*w*np.cos(k)+0j);E=np.where(E.real<0,-E,E)
    n=(L+1)//2;g=np.array([np.sum(np.cos(x*k)/E)/N for x in range(-n-1,n+2)])
    A=np.zeros((2*n,2*n),complex);i,j=np.indices((n,n));x=i-j+n+1
    A[::2,::2]=M*g[x];A[1::2,1::2]=-M*g[x];A[::2,1::2]=v*g[x]+w*g[x-1];A[1::2,::2]=v*g[x]+w*g[x+1]
    return A[:L,:L]
def md(z): return abs(z.real+1j*((z.imag+np.pi)%(2*np.pi)-np.pi))
rng=np.random.default_rng(7);W=[0]*4;n=0;tilt=[]
while n<60:
    v=rng.uniform(.05,.8);M=complex(rng.uniform(.03,1)*rng.choice([-1,1]),rng.uniform(0,1.3))
    kk=np.linspace(0,np.pi,2001);gap=np.sqrt(M*M+v*v+1+2*v*np.cos(kk)+0j).real.min()
    if gap<.15: continue
    D,o,G=par(v,1,M);A=F(v,1,M,121,3000);nu=np.linalg.eigvals((np.eye(121)-A)/2)
    nu=nu[(abs(nu)>1e-4)&(abs(1-nu)>1e-4)];e=np.log((1-nu)/nu)
    lad=[j*D+o for j in range(-9,10)]+[(j+.5)*D-o for j in range(-9,10)]
    miss=max(min(md(x-l) for l in lad) for x in e)
    P=1
    for j in range(-40,41):P*=np.tanh((j*D+o)/2) if j==0 else 1
    for j in range(1,41):P*=np.tanh((j*D+o)/2)*np.tanh((j*D-o)/2)
    for j in range(0,41):P*=np.tanh(((j+.5)*D-o)/2)*np.tanh(((j+.5)*D+o)/2)
    d=np.linalg.det(A);s=1 if 60%2==0 else -1
    W=[max(a,b) for a,b in zip(W,[miss,abs(P-G),abs(d-G),0])];n+=1;tilt.append(D.imag/D.real)
print('60 random complex-mass points, odd block 121: worst level miss, |ladder product-M/r|, |parity det-M/r|',W[:3],'tilt range',min(tilt),max(tilt))
print('near the wall, m=.02, block 320 levels against formula')
for v,g in((.5,.8),(.3,1.0)):
    D,o,G=par(v,1,.02+1j*g);A=F(v,1,.02+1j*g,320,60000);nu=np.linalg.eigvals((np.eye(320)-A)/2);nu=nu[(abs(nu)>1e-6)&(abs(1-nu)>1e-6)];e=np.log((1-nu)/nu)
    print(v,g,[f'j={j}: {min(md(x-j*D-o) for x in e):.1e}' for j in(-1,0,1)],'2pi/D',np.round(2*np.pi/D,4),'o/D',np.round(o/D,4))
print('filter depth law, t=.5 m=.4: gamma_exit * ln(1/delta)')
def f(g,L):
    D,o,_=par(.5,1,.4+1j*g);return max([abs((j*D+o).imag) for j in range(-400,401) if abs((j*D+o).real)<L] or [0])-np.pi/2
sl=[(par(.5,1,.4+1e-5j)[0].imag/1e-5)]
for p in(6,9,12,20,40,80,160,320,640):
    L=p*np.log(10);gs=np.linspace(1e-5,.4,1500);y=[f(x,L) for x in gs];i=next(i for i in range(1499) if y[i]<0<=y[i+1]);r=brentq(f,gs[i],gs[i+1],args=(L,));print(p,round(r,6),round(r*L,4))
D0=par(.5,1,.4)[0];print('predicted limit (pi/2) Re Delta / (dIm Delta/dgamma) =',np.pi/2*D0.real/sl[0])
