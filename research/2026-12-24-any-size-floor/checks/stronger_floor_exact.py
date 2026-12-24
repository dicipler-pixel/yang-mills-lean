# SCRIPT: referee_round2.py
# KILL: an exact level below D's floor C or below the sharpened floor y* where its hypotheses hold.
# CONTROL: pair at a corner (two shortest paths). There the straight-line hypothesis fails and the floor must be violated.
import numpy as np, itertools, math
from collections import deque
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
def ystar(x,k,ec=0.):   # floor / c ; k=c/c2 ; ec=e/c
    s=math.sqrt(1-x); g=s+x/2+ec
    y=(1+k*g-math.sqrt((1-k*g)**2+2*k*x*(1-s)))/(2*k)
    return max(s,min(y,s/k))
def dfloor(x,k,ec=0.):
    s=math.sqrt(1-x); d=s-k*(1+max(ec,0))
    return 1+ec-((1-s-x/2)+(1-s)**2/d) if d>0 else -9
def scan(f): 
    xs=np.linspace(1e-4,.9999,99990); g=[f(x)>math.sqrt(1-x)+1e-13 for x in xs]
    return xs[g.index(False)-1] if False in g else 1.
print('D floor better than s up to: general',scan(lambda x:dfloor(x,2/3)),'closed',1-((-7+145**.5)/6)**2,' N=4',scan(lambda x:dfloor(x,3/4)))
xs=np.linspace(1e-3,.999,999)
print('sharpened minus s, minimum on (0,1): general %.2e N=4 %.2e; never below D floor: %s'%(min(ystar(x,2/3)-math.sqrt(1-x) for x in xs),min(ystar(x,.75)-math.sqrt(1-x) for x in xs),all(ystar(x,k)>=dfloor(x,k)-1e-12 for x in xs for k in(2/3,.75))))
for x in (.05,.1,.2,.3,.5,.8): print('x',x,'s %.4f D %.4f sharpened %.4f N=4 %.4f'%(math.sqrt(1-x),dfloor(x,2/3),ystar(x,2/3),ystar(x,.75)))
for d in (2,3):   # Theorem B range, D radius and sharpened radius, units of c
    lc=4/(15*(d-1)); out=[]
    for sharp in (0,1):
        good=0
        for x in np.linspace(1e-5,.35,350000):
            s=math.sqrt(1-x); gp=2/3*(2-s)
            den=s-gp
            r=(1-s-x/2)+((1-s)*x/2/(1-gp) if sharp else (1-s)**2/den)
            if den>0 and r<x*lc*3/32: good=x
            else: break
        out.append(round(good,5))
    print('Theorem B, d',d,'x range D',out[0],'sharpened',out[1])
# --- one square SU(3), even and odd, d=2
def su3(lam,M=26):
    L=[(p,q) for p in range(M) for q in range(M-p)]; ix={v:i for i,v in enumerate(L)}
    H=np.diag([4*(p*p+q*q+p*q+3*p+3*q)/3 for p,q in L]); P=np.zeros_like(H)
    for (p,q),i in ix.items():
        P[i,ix[(q,p)]]=1
        for a,b in ((1,0),(-1,1),(0,-1),(0,1),(1,-1),(-1,0)):
            j=ix.get((p+a,q+b)); 
            if j is not None: H[i,j]-=lam/2
    w,v=np.linalg.eigh(H); par=np.einsum('ij,ij->j',v,P@v); g=w-w[0]
    return g[1:][par[1:]>0][0],g[par<0][0]
bad=0
for x in (.01,.05,.1,.2,.36,.6,.9,1.):
    lam=x*4/15; ev,od=su3(lam); c=16/3; fe,fo=c*ystar(x,2/3,-lam/2/c),c*ystar(x,2/3,lam/2/c)
    bad+=ev<fe-1e-9 or od<fo-1e-9
    print('SU3 one square x %.2f even %.5f >= %.5f odd %.5f >= %.5f  first order (even-c)/lam %.4f (odd-c)/lam %.4f'%(x,ev,fe,od,fo,(ev-c)/lam,(od-c)/lam))
# --- two squares sharing a link, SU(2), spin networks (doubled spins); 6j by sympy
from sympy.physics.wigner import wigner_6j
from sympy import Rational as Q
from functools import lru_cache
@lru_cache(None)
def six(a,b,c,d,e,f): return float(wigner_6j(*[Q(t,2) for t in (a,b,c,d,e,f)]))
J=7
B=[(a,b,k) for a in range(J+1) for b in range(J+1) for k in range(abs(a-b),a+b+1,2)]
ix={v:i for i,v in enumerate(B)}; n=len(B); Lm=np.zeros((n,n)); Rm=np.zeros((n,n))
for (a,b,k),i in ix.items():
    for da in (1,-1):
        for dk in (1,-1):
            j=ix.get((a+da,b,k+dk))
            if j is not None:
                a2,k2=a+da,k+dk
                Lm[j,i]=math.sqrt((a+1)*(a2+1)*(k+1)*(k2+1))*six(a,a2,1,k2,k,b)**2   # one 6j per corner of the shared link
Lm*=np.sign(Lm[ix[(1,0,1)],ix[(0,0,0)]])
sw=np.array([ix[(b,a,k)] for a,b,k in B]); Rm=Lm[np.ix_(sw,sw)]
low=[i for v,i in ix.items() if max(v[0],v[1])<=J-2]
print('SU2 two squares: states',n,'symmetric',abs(Lm-Lm.T).max(),'commutator on safe states',abs((Lm@Rm-Rm@Lm)[np.ix_(low,low)]).max(),'<L^2>,<L^4>,<L^2R^2> Haar 1 2 1:',(Lm@Lm)[0,0],(Lm@Lm@Lm@Lm)[0,0],(Lm@Lm@Rm@Rm)[0,0])
cas=np.array([(3*a*(a+2)+3*b*(b+2)+k*(k+2))/4 for a,b,k in B])
for x in (.05,.2,.36,.6,.9,1.):
    w=np.linalg.eigvalsh(np.diag(cas)-x*3/16*(Lm+Rm)); g=w[1]-w[0]; f=3*ystar(x,2/3); bad+=g<f-1e-9
    print('SU2 two squares x %.2f gap %.6f >= sharpened %.5f (old %.5f, D %.5f)'%(x,g,f,3*math.sqrt(1-x),3*dfloor(x,2/3)))
# --- U(1): any graph of faces, link fluxes by search; optional unit charge path
def box(dim):
    d=len(dim); F=[]
    for s in itertools.product(*[range(t+1) for t in dim]):
        for m in range(d):
            for nn in range(m+1,d):
                if s[m]<dim[m] and s[nn]<dim[nn] :
                    up=lambda t,a: tuple(v+(i==a) for i,v in enumerate(t))
                    F.append((((s,m),1),((up(s,m),nn),1),((up(s,nn),m),-1),((s,nn),-1)))
    E=sorted({l for f in F for l,_ in f}); return F,E
def u1(dim,path,cut):
    F,E=box(dim); ie={l:i for i,l in enumerate(E)}
    fv=[]
    for f in F:
        v=[0]*len(E)
        for l,sg in f: v[ie[l]]+=sg
        fv.append(np.array(v))
    st=[0]*len(E)
    for l in path: st[ie[l]]=1
    st=tuple(st); ids={st:0}; q=deque([st]); r=[];c=[]
    while q:
        t=q.popleft()
        for v in fv:
            for sg in (1,-1):
                u=tuple(int(z) for z in np.array(t)+sg*v)
                if sum(z*z for z in u)>cut: continue
                if u not in ids: ids[u]=len(ids); q.append(u)
                r.append(ids[t]); c.append(ids[u])
    diag=np.array([sum(z*z for z in t) for t in ids],float); n=len(ids)
    return diag,coo_matrix((np.ones(len(r)),(r,c)),shape=(n,n)).tocsr()
from scipy.sparse import diags
def low(D,A,lam,k):
    H=diags(D)-lam/2*A
    return np.sort(np.linalg.eigvalsh(H.toarray()))[:k] if len(D)<1500 else np.sort(eigsh(H,k=k,which='SA')[0])
cases=[('2x2 sheet',(2,2),22),('cube',(1,1,1),18),('2x1x1 box',(2,1,1),14)]
for nm,dim,cut in cases:
    d=len(dim); lc=1/(2*(d-1)); D0,A0=u1(dim,[],cut); z=(0,)*d
    paths={'straight 1':[(z,0)]}
    if dim[0]==2: paths['straight 2']=[(z,0),((1,)+(0,)*(d-1),0)]
    paths['CORNER control']=[(z,0),((1,)+(0,)*(d-1),1)]
    P={k:u1(dim,p,cut) for k,p in paths.items()}
    for x in (.05,.2,.5,.9):
        lam=x*lc; e=low(D0,A0,lam,3); g=e[1]-e[0]; f=4*ystar(x,2/3); bad+=g<f-1e-9
        msg='U1 %s (%d) x %.2f gap %.5f >= %.5f'%(nm,len(D0),x,g,f)
        for k,(D1,A1) in P.items():
            V=low(D1,A1,lam,1)[0]-e[0]; n=2 if k!='straight 1' else 1; f=n*ystar(x,n/(n+2)); ok=V>=f-1e-9
            if 'CORNER' not in k: bad+=not ok
            msg+=' | %s V %.5f floor %.5f %s'%(k,V,f,'ok' if ok else 'VIOLATED')
        print(msg)
print('KILLS',bad)
