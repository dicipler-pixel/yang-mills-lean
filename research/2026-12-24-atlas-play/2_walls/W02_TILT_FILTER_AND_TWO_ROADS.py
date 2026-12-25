# SCRIPT: W02_TILT_FILTER_AND_TWO_ROADS
import numpy as np, mpmath as mp
from scipy.optimize import brentq
def par(v,w,M):
    M=mp.mpc(M);E0=mp.sqrt((v+w)**2+M**2);Ep=mp.sqrt((w-v)**2+M**2)
    wp=(E0+Ep)/2;vp=(E0-Ep)/2;m=(vp/wp)**2;K=mp.ellipk(m);Kp=mp.ellipk(1-m)
    s=-1j*M*w/(w*w-vp*vp);om=1j*mp.pi/K*mp.ellipf(mp.asin(s),m)
    s2=-1j*M*v/(v*v-vp*vp) if v else 0
    return 2*mp.pi*Kp/K,om,mp.sqrt(E0*Ep),wp,vp,s,K,m
print('A closed form of the end product: P0 = i sqrt(k1) s/sqrt(1-s^2)?')
for a in [(.5,1,.3j),(.5,1,.4),(.5,1,.4+.6j),(.3,1,-.2+.5j)]:
    D,om,r,wp,vp,s,K,m=par(*a); M=mp.mpc(a[2])
    P=mp.tanh(om/2)
    for j in range(1,40):P*=mp.tanh((j*D+om)/2)*mp.tanh((j*D-om)/2)
    g=1j*mp.sqrt(r/wp)*s/mp.sqrt(1-s*s)
    print(a,mp.nstr(P,12),mp.nstr(g,12),'other end M/(r P0)',mp.nstr(M/r/P,10),'sqrt k1',mp.nstr(mp.sqrt(r/wp),8))
print('B filter exits for t1=.5,m=.4: first gamma where a level with |Re eps|<ln(1/d) has |Im|=pi/2')
def g(gam,L,m0=.4,t=.5):
    D,om,r,*_=par(t,1,m0+1j*gam);D=complex(D);om=complex(om)
    return max([abs((s*(j*D+om)).imag) for j in range(-6,7) for s in(1,) if abs((j*D+om).real)<L] or [0])-np.pi/2
for d in (1e-6,1e-8,1e-9,1e-10,1e-12,1e-20,1e-40):
    L=np.log((1-d)/d); gs=np.linspace(.001,.9,900); f=[g(x,L) for x in gs]
    i=next(i for i in range(899) if f[i]<0<=f[i+1]); print(d,round(brentq(g,gs[i],gs[i+1],args=(L,)),6))
print('his table: 0.271637 0.271637 0.169170 0.169170 0.122722')
for t,m0 in ((1.5,.4),(1.5,.8)):
    # t>1: exchange roles
    pass
print('C two roads, 60 digits, Hermitian and opened, odd blocks')
mp.mp.dps=60
def Cmp(v,w,M,L,N=360):
    M=mp.mpc(M);ks=[2*mp.pi*(n+mp.mpf(1)/2)/N for n in range(N)]
    E=[mp.sqrt(v*v+w*w+M*M+2*v*w*mp.cos(k)) for k in ks]
    nc=(L+1)//2
    G=[sum(mp.cos(d*k)/e for k,e in zip(ks,E))/N for d in range(nc+2)]
    g=lambda d:G[abs(d)]
    A=mp.matrix(L,L)
    for i in range(L):
        for j in range(L):
            d=i//2-j//2
            if i%2==j%2: A[i,j]=(M if i%2==0 else -M)*g(d)
            elif i%2==0: A[i,j]=v*g(d)+w*g(d-1)
            else: A[i,j]=v*g(d)+w*g(d+1)
    return A   # A = 1-2C
for (v,w,M) in ((mp.mpf('.5'),1,mp.mpf('.4')),(mp.mpf('.5'),1,mp.mpc(0,'.3')),(mp.mpf('.5'),1,mp.mpc('.4','.6'))):
    r=par(v,w,M)[2]
    for L in (1,3,5,9,13):
        A=Cmp(v,w,M,L);I=mp.eye(L);C=(I-A)/2
        z=mp.det(I-C)/mp.det(C)
        print('M',mp.nstr(M,3),'L',L,'parity det',mp.nstr(mp.det(A),16),'tanh(tau/2)',mp.nstr((z-1)/(z+1),16),'M/r',mp.nstr(mp.mpc(M)/r,16))
