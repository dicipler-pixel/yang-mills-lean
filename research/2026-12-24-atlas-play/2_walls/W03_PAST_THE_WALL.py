# SCRIPT: W03_PAST_THE_WALL
import numpy as np, mpmath as mp
def par(v,w,M):
    M=mp.mpc(M);E0=mp.sqrt((v+w)**2+M**2);Ep=mp.sqrt((w-v)**2+M**2)
    wp=(E0+Ep)/2;vp=(E0-Ep)/2;m=(vp/wp)**2;K=mp.ellipk(m);Kp=mp.ellipk(1-m)
    s=-1j*M*w/(w*w-vp*vp);om=1j*mp.pi/K*mp.ellipf(mp.asin(s),m)
    return complex(2*mp.pi*Kp/K),complex(om),complex(M/mp.sqrt(E0*Ep))
print('v=.5 w=1, wall segment gamma in (0.5,1.5) at m=0')
for gam in (.3,.45,.49,.499,.501,.51,.55,.6,.8,1.0,1.2,1.45,1.55,2.0):
  for m0 in (1e-9,-1e-9):
    D,o,G=par(.5,1,m0+1j*gam); print(gam,m0,'Delta',np.round(D,5),'omega',np.round(o,5),'pitch ImD/ReD',round(D.imag/D.real,5),'M/r',np.round(G,4),'|M/r|',round(abs(G),5))
def corr(v,w,M,nc,N):
    k=2*np.pi*(np.arange(N)+0.5)/N
    E=np.sqrt(M*M+v*v+w*w+2*v*w*np.cos(k)+0j);E=np.where(E.real<0,-E,E)
    d=np.arange(-nc-1,nc+2);g=(np.exp(1j*np.outer(d,k))@(1/E))/N
    F=np.zeros((2*nc,2*nc),complex);i,j=np.indices((nc,nc));x=i-j+nc+1
    F[::2,::2]=M*g[x];F[1::2,1::2]=-M*g[x];F[::2,1::2]=v*g[x]+w*g[x-1];F[1::2,::2]=v*g[x]+w*g[x+1]
    return (np.eye(2*nc)-F)/2
print('levels near centre while the gap shrinks, gamma=.8 (past) versus gamma=.5 (at the end point)')
for gam in (.8,.5):
  for m0 in (.1,.03,.01,.003):
    M=m0+1j*gam;N=int(max(8000,400/m0));kk=np.linspace(0,np.pi,200001)
    gap=abs(np.sqrt(M*M+1.25+np.cos(kk)+0j).real).min()
    D,o,G=par(.5,1,M);out=[]
    for nc in (40,160,480):
        nu=np.linalg.eigvals(corr(.5,1,M,nc,N));e=np.log((1-nu)/nu)
        out.append((sum((abs(nu)>1e-6)&(abs(1-nu)>1e-6)),np.round(sorted(e,key=abs)[0],4)))
    print('gam',gam,'m',m0,'min Re E',round(gap,5),'Delta',np.round(D,4),'omega',np.round(o,4),'block 40,160,480: count, nearest level',out)
