# SCRIPT: R2C_W3_DERIVATION  tests of the hand derivation of the ladder (see CHECK.md)
#  B  Delta = 2 pi i U2/U0 from two plain integrals, against the elliptic formula and the raw levels
#  C  epsilon_j from polygon products of the band projector (7_shapes) with no eigenvalue solve of the block
from w_lib import *
mp.dps=30
def setup(v,w,M):
    a=(v*v+w*w+M*M)/(v*w); r=sqrt(a*a-4); z1=(-a+r)/2; z2=(-a-r)/2
    return (z1,z2) if abs(z1)<1 else (z2,z1)
def walk(f,pts,Efun,E_start,n=40):
    """integrate f(z,E) along polyline with E continued by hand (Gauss-Legendre on pieces)"""
    import mpmath
    nodes=GL; tot=0;E=E_start
    for p,q in zip(pts,pts[1:]):
        N=n
        for s in range(N):
            A=p+(q-p)*mpf(s)/N;B=p+(q-p)*mpf(s+1)/N
            for x,wt in nodes:
                z=(A+B)/2+(B-A)/2*x; e=sqrt(Efun(z)); 
                if (e*conj(E)).real<0:e=-e
                E=e; tot+=wt*(B-A)/2*f(z,E)
    return tot,E
def gl(n):
    out=[]
    for i in range(n):
        x=cos(pi*(i+mpf(3)/4)/(n+mpf(1)/2))
        for _ in range(8):
            p0,p1=mpf(1),x
            for k in range(2,n+1):p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1);x-=p1/dp
        out.append((x,2/((1-x*x)*dp*dp)))
    return sorted(out)
GL=gl(16)
def ladder_by_integrals(v,w,M):
    z1,z2=setup(v,w,M); Ef=lambda z:E2(v,w,M,z)
    # endpoints are square-root points: use loops instead. loop a = unit circle (goes round 0,z1) ; loop b goes round z1 and z2.
    f1=lambda z,E:1/(z*E); f3=lambda z,E:-M*w/((v+w*z)*E)      # dU and dJ ; exponent 2W = 2 lam U + J
    circ=[expjpi(mpf(2)*i/64) for i in range(65)]; E0=sqrt(Ef(1)); E0=E0 if E0.real>0 else -E0
    a1,_=walk(f1,circ,Ef,E0,4); a3,_=walk(f3,circ,Ef,E0,4)
    # b: from z=1-circle start go round z1 and z2 in a thin box: cross the circle at angle of a point near z1, then back
    return a1,a3,E0,circ,Ef,f1,f3,z1,z2
def bloop(v,w,M,z1,z2,avoid):
    # polygon that encloses z1,z2, not 0, not -v/w and not -w/v : an ellipse-like tube round the segment z1..z2
    c=(z1+z2)/2; d=(z2-z1)/2; best=None
    pts=[]
    for i in range(97):
        t=mpf(2)*i/96; u=(expjpi(t)*R+expjpi(-t)/R)/2; pts.append(c+d*u)
    return pts
R=mpf('1.12')
import numpy as np
def polyturn(v,w,M,pts):
    # 7_shapes toy 2: ordered projector product, forward over backward = kept over dropped; its log -> the turn J round the loop
    e=None;P=[]
    for z in pts:
        x=np.sqrt(v*v+w*w+M*M+v*w*(z+1/z)+0j); x=-x if (e is not None and (x*np.conj(e)).real<0) else x; e=x
        if len(P)==0 and x.real<0 and False: x=-x
        P.append((np.eye(2)+np.array([[M,v+w/z],[v+w*z,-M]])/x)/2)
    def tr(Q):
        A=np.eye(2,dtype=complex)
        for q in Q:A=A@q
        return np.trace(A)
    return tr(P[::-1])/tr(P)
for (v,M) in [(mpf('.5'),mpc('.4','.27')),(mpf('.35'),mpc('.25','.3')),(mpf('.6'),mpc('-.3','.2')),(mpf('.45'),mpc('.6','.1'))]:
    w=mpf(1); a1,a3,E0,circ,Ef,f1,f3,z1,z2=ladder_by_integrals(v,w,M); D,om,_,_=formula(v,w,M)
    pts=bloop(v,w,M,z1,z2,None)
    zz=-v/w; wind=sum(arg((q-zz)/(p-zz)) for p,q in zip(pts,pts[1:]))/(2*pi)
    wind0=sum(arg(q/p) for p,q in zip(pts,pts[1:]))/(2*pi); windi=sum(arg((q-1/zz)/(p-1/zz)) for p,q in zip(pts,pts[1:]))/(2*pi)
    e=sqrt(Ef(pts[0])); b1,_=walk(f1,pts,Ef,e,4); b3,_=walk(f3,pts,Ef,e,4)
    Db=2*pi*1j*b1/a1; s=1 if Db.real>0 else -1; b1,b3=s*b1,s*b3
    print('v=%s M=%s  Delta/formula-1 = %s'%(nstr(v,3),nstr(M,3),nstr(2j*pi*b1/a1/D-1,3)),' tube winds round 0,-v/w,-w/v:',nint(wind0),nint(wind),nint(windi))
    # loop b runs out on one sheet and back on the other: full loop integral = 2 * int_{z1}^{z2}
    # on the unit circle: lam*a1 + a3/2 = whole number of 2 pi i (or half); eps = c + lam*b1 + b3/2
    # unknown integer bookkeeping: search shift (n integer or half) that puts eps on the formula; report the best and the miss for 5 levels
    best=None
    for h in (0,mpf(1)/2):
        for c in (0,1j*pi):
            for sg in (1,-1):
              for sb in (1,-1):
                tot=0
                for n in range(-2,3):
                    l=(2j*pi*(n+h)-sg*a3/2)/a1; ep=c+l*b1+sb*b3/2
                    m=min(abs(mpc(x.real,(x.imag+pi)%(2*pi)-pi)) for x in [ep-(j*D+om) for j in range(-7,8)]+[ep-((j+.5)*D-om) for j in range(-7,8)])
                    tot=max(tot,m)
                if best is None or tot<best[0]:best=(tot,h,c,sg,sb)
    print('   five levels from loop integrals, worst miss',nstr(best[0],3),' bookkeeping',best[1],nstr(best[2],3),best[3:])
    # C: the same two turns read from polygons of projectors
    vf,Mf=float(v),complex(M)
    for n in (500,1000,2000):
        ca=np.exp(2j*np.pi*np.arange(n)/n); t=np.exp(2j*np.pi*np.arange(n)/n); c0,d0=complex((z1+z2)/2),complex((z2-z1)/2); Rf=float(R)
        cb=c0+d0*(t*Rf+1/(t*Rf))/2
        ra,rb=polyturn(vf,1.,Mf,ca),polyturn(vf,1.,Mf,cb); 
        ea,eb=complex(exp(a3)),complex(exp(b3))
        pick=lambda r,e:min(abs(r/e-1),abs(1/r/e-1))
        print('   corners',n,' polygon turn against exp(integral): circle %.2e  tube %.2e'%(pick(ra,ea),pick(rb,eb)))
