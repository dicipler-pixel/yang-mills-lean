# SCRIPT: W01_LADDER_COMPLEX_MASS
import numpy as np, mpmath as mp
def corr(v,w,M,nc,N=6000):
    k=2*np.pi*(np.arange(N)+0.5)/N
    q=v+w*np.exp(-1j*k); qb=v+w*np.exp(1j*k)
    E=np.sqrt(M*M+q*qb+0j); E=np.where(E.real<0,-E,E)
    P=np.empty((N,2,2),complex)
    P[:,0,0]=.5*(1-M/E);P[:,1,1]=.5*(1+M/E);P[:,0,1]=-.5*q/E;P[:,1,0]=-.5*qb/E
    d=np.arange(-nc,nc+1); F=np.exp(1j*np.outer(d,k))/N
    R=np.einsum('dk,kab->dab',F,P)
    C=np.zeros((2*nc,2*nc),complex)
    for a in range(2):
        for b in range(2):
            i,j=np.indices((nc,nc)); C[a::2,b::2]=R[(i-j)+nc,a,b]
    return C
def form(v,w,M):
    E0=mp.sqrt((v+w)**2+mp.mpc(M)**2);Ep=mp.sqrt((w-v)**2+mp.mpc(M)**2)
    wp=(E0+Ep)/2;vp=(E0-Ep)/2;m=(vp/wp)**2
    K=mp.ellipk(m);Kp=mp.ellipk(1-m)
    s=mp.mpc(M)*w/(w*w-vp*vp)          # M=iu gives i*s_paper
    om=mp.pi/K*mp.ellipf(mp.asin(-1j*s),m)*1j   # i*theta
    return complex(2*mp.pi*Kp/K),complex(om),complex(mp.sqrt(E0*Ep))
for (v,w,M) in [(.5,1,.3j),(.5,1,.4),(.5,1,.4+.17j),(.5,1,.4+.6j),(.3,1,-.2+.5j),(.5,1,.1+.8j)]:
    D,om,r=form(v,w,M)
    nu=np.linalg.eigvals(corr(v,w,M,30))
    nu=nu[(abs(nu)>1e-8)&(abs(1-nu)>1e-8)]
    e=np.log((1-nu)/nu)
    print('v,w,M',v,w,M,'Delta',np.round(D,6),'omega',np.round(om,6),'r',np.round(r,5))
    print('  levels', np.round(sorted(e,key=lambda x:x.real),5)[:14])
    print('  pred +-', np.round([s*(j*D+om) for s in(1,-1) for j in (-1,0,1)],5))
    pr=1
    for j in range(1,60): pr*=np.tanh((j*D+om)/2)*np.tanh((j*D-om)/2)
    pr*=np.tanh(om/2)
    print('  product of ladder Gammas',pr,' M/r',M/r)
    for nc in (10,20,40):
        C=corr(v,w,M,nc);A=np.eye(2*nc)-2*C
        Co=C[:-1,:-1] # drop last b: odd
        odd=np.linalg.det(np.eye(2*nc-1)-2*Co)
        s1,l1=np.linalg.slogdet(np.eye(2*nc-1)-Co);s2,l2=np.linalg.slogdet(Co)
        z=s1/s2*np.exp(l1-l2)
        print('  nc',nc,'det(1-2C)',np.round(np.linalg.det(A),8),'-(M/r)^2',np.round(-(M/r)**2,8),'odd det',np.round(odd,8),'odd offset Gamma',np.round((z-1)/(z+1),8))
