# SCRIPT: W05_WALL_IDENTITIES_LOOPS_LONG_HOP
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, mpmath as mp
mp.mp.dps=30
def par(v,w,M):
    M=mp.mpc(M);E0=mp.sqrt((v+w)**2+M**2);Ep=mp.sqrt((w-v)**2+M**2)
    wp=(E0+Ep)/2;vp=(E0-Ep)/2;m=(vp/wp)**2;K=mp.ellipk(m);Kp=mp.ellipk(1-m)
    s=-1j*M*w/(w*w-vp*vp);om=1j*mp.pi/K*mp.ellipf(mp.asin(s),m)
    return 2*mp.pi*Kp/K,om,E0,Ep,s,vp/wp
print('B. 300 points on the wall m=0+, levels only defined mod 2 pi i so Delta may move by 4 pi i')
rng=np.random.default_rng(1);bad=[0]*6;ex=0
for _ in range(300):
    v=rng.uniform(.05,.95);g=rng.uniform(1-v,1+v);D,o,E0,Ep,s,k=par(mp.mpf(v),1,mp.mpc('1e-25',g))
    if g*g>1+v*v and D.imag<0: D+=4j*mp.pi; ex+=1
    x=2*mp.pi/D;y=o/D;e2=abs(Ep)**2/(4*v);b=mp.ellipk(1-e2)/(2*mp.ellipk(e2))
    t=[abs(x.imag+.5),abs(y.real-.25),abs(x.real-b),abs(abs(s)-1),abs(abs(k)-1),abs(abs(D-2j*mp.pi)-2*mp.pi)]
    bad=[max(p,q) for p,q in zip(bad,t)]
print(' sheet moves',ex,'worst |Im+1/2|, |Re-1/4|, |beta-hidden|, ||s|-1|, ||k|-1|, circle:',[mp.nstr(b,3) for b in bad])
print('C. loops round E(pi)=0 at M0=i(w-v), following Delta by continuation')
v=mp.mpf('.5');M0=.5j;R=.2
def ks(M,E0p,Epp):
    M=mp.mpc(M);a=mp.sqrt((v+1)**2+M*M);b=mp.sqrt((1-v)**2+M*M)
    a=a if abs(a-E0p)<abs(a+E0p) else -a; b=b if abs(b-Epp)<abs(b+Epp) else -b
    return a,b
# pair (A,B)=(K(rho'),2K(rho)) are periods of dx/sqrt((1-x^2)(1-l x^2)); follow by integrating the period ODE
M=mp.mpc(R)+M0;E0=mp.sqrt((v+1)**2+M*M);Ep=mp.sqrt((1-v)**2+M*M)
def per(E0,Ep):
    m=(Ep/E0)**2;return mp.ellipk(1-m)/(2*mp.ellipk(m))
base=per(E0,Ep);prev=base;shift=0;rr=mp.sqrt(E0*Ep);G0=M/rr;S=1200
for n in range(1,S*4+1):
    M=M0+R*mp.expjpi(mp.mpf(2)*n/S);E0,Ep=ks(M,E0,Ep);c=per(E0,Ep)
    best=min(range(-3,4),key=lambda q:abs(c+1j*q+1j*shift-prev))
    shift+=best;c2=c+1j*shift;prev=c2
    r2=mp.sqrt(E0*Ep);rr=r2 if abs(r2-rr)<abs(r2+rr) else -r2
    if n%S==0:
        print(' loop',n//S,'E_pi/start',mp.nstr(Ep/mp.sqrt((1-v)**2+(M0+R)**2),6),'2pi/Delta - start',mp.nstr(c2-base,8),'G/start',mp.nstr(M/rr/G0,6))
print('D. longer hopping: parity and offset, and arg as m->0+ past the wall')
def F(hop,M,L,N):
    k=2*np.pi*(np.arange(N)+.5)/N;q=sum(t*np.exp(-1j*k*r) for r,t in hop.items());E=np.sqrt(M*M+abs(q)**2+0j);E=np.where(E.real<0,-E,E)
    n=(L+1)//2;d=np.arange(-n-4,n+5);g=np.array([np.sum(np.cos(x*k)/E)/N for x in d]);o=n+4
    A=np.zeros((2*n,2*n),complex);i,j=np.indices((n,n));x=i-j+o
    A[::2,::2]=M*g[x];A[1::2,1::2]=-M*g[x]
    A[::2,1::2]=sum(t*g[x-r] for r,t in hop.items());A[1::2,::2]=sum(t*g[x+r] for r,t in hop.items());return A[:L,:L]
h2={0:.5,1:1.,2:.3};h1={0:.5,1:1.}
for hop in (h1,h2,{0:.5,1:1.,2:.9}):
    for M in (.4,.02+.7j,.005+.7j,.4j):
        N=20000 if abs(M)>.4 and np.real(M)<.1 else 4000
        A=F(hop,M,61,N);I=np.eye(61);out=[]
        # offset in moderate block with 40-digit determinants
        A9=mp.matrix(F(hop,M,13,N).tolist());z=mp.det((mp.eye(13)+A9)/2)/mp.det((mp.eye(13)-A9)/2);t=(z-1)/(z+1)
        S0=sum(hop.values());Sp=sum(a*(-1)**k for k,a in hop.items());p=np.linalg.det(A)
        print(hop,M,'parity',np.round(p,6),'arg',round(np.degrees(np.angle(p)),3),'tanh(tau/2) L=13',mp.nstr(t,6),'M/sqrt(E0Epi)',np.round(M/np.sqrt(np.sqrt(M*M+S0**2+0j)*np.sqrt(M*M+Sp**2+0j)),6))
