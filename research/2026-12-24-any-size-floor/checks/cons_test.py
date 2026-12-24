# SCRIPT: cons_test.py -- numerical attack on the consequences (bands, locality, clustering, box limit)
import numpy as np, itertools, json, time, functools
print=functools.partial(print,flush=True)
import scipy.sparse as sp, scipy.sparse.linalg as sl
from collections import defaultdict
from fractions import Fraction as Fr
t0=time.time(); OUT={}
S=lambda x: np.sqrt(1-x)
# ---------- 1. BANDS, U(1): basis = closed integer fluxes with sum n^2 <= Ecut
def lattice(box,per):
    d=len(box); L={}; lk=lambda l:L.setdefault(l,len(L)); sq=[]
    nm=lambda x: tuple(c%b for c,b in zip(x,box)) if per else tuple(x)
    for i,j in itertools.combinations(range(d),2):
        for x in itertools.product(*[range(b if per else b+1) for b in box]):
            a=list(x);a[i]+=1;b=list(x);b[j]+=1
            if not per and (a[i]>box[i] or b[j]>box[j]): continue
            sq.append([(lk((nm(x),i)),1),(lk((nm(a),j)),1),(lk((nm(b),i)),-1),(lk((nm(x),j)),-1)])
    wind=[]
    if per:
        for i in range(d):
            for x in itertools.product(*[range(b) if k!=i else [0] for k,b in enumerate(box)]):
                w=[]
                for t in range(box[i]): y=list(x);y[i]=t; w.append((lk((tuple(y),i)),1))
                wind.append(w)
    M=lambda ws: np.array([[sum(s for a,s in w if a==l) for l in range(len(L))] for w in ws],np.int8).reshape(len(ws),len(L))
    return M(sq),M(wind)
def u1low(gen,faces,lams,Ecut,k):
    st=[tuple(s*r) for r in gen.astype(int) for s in(1,-1)]
    st=np.array(st); z=np.zeros(gen.shape[1],int); ix={z.astype(np.int8).tobytes():0}; B=[z]; q=[z]
    while q:
        c=q.pop()
        for n in c+st:
            if n@n<=Ecut:
                key=n.astype(np.int8).tobytes()
                if key not in ix: ix[key]=len(B);B.append(n);q.append(n)
    B=np.array(B);n=len(B);r=[];c=[]
    for f in faces.astype(int):
        for i,v in enumerate((B+f).astype(np.int8)):
            j=ix.get(v.tobytes())
            if j is not None: r+=[i,j];c+=[j,i]
    A=sp.csr_matrix((np.ones(len(r)),(r,c)),(n,n)); E=(B**2).sum(1).astype(float); res=[]
    for l in lams:
        H=sp.diags(E+l*len(faces))-l/2*A
        res.append(np.sort(sl.eigsh(H.tocsr(),k=min(k,n-1),which='SA',tol=1e-8,ncv=min(n,max(80,3*k)))[0]) if n>3000 else np.linalg.eigvalsh(H.toarray())[:k])
    return res,n
print('BANDS: count = levels of H-E0 in (0, midpoint of the empty window); c1=4, c2=6 for U(1)')
xs=[.05,.2,.34,.359]
def bandrow(name,gen,faces,d,Ecut,claim,naive):
    k=claim+4; res,n=u1low(gen,faces,[x/(2*(d-1)) for x in xs],Ecut,k); rows=[]
    for x,w in zip(xs,res):
        g=w-w[0]; s=S(x); mid=((2-s)*4+6*s)/2; cnt=int((g[1:]<mid).sum()); b1=g[1:cnt+1]
        rows.append(dict(x=x,count=cnt,lo=float(b1.min()),hi=float(b1.max()),next=float(g[cnt+1]),in_band=bool(b1.min()>=4*s-1e-9 and b1.max()<=4*(2-s)+1e-9),next_ok=bool(g[cnt+1]>=6*s)))
        print(f'{name:26s} dim {n:6d} x {x:5.3f} count {cnt} squares-count {claim} "2F" {naive} band [{b1.min():.4f},{b1.max():.4f}] in [{4*s:.3f},{4*(2-s):.3f}] next {g[cnt+1]:.3f} >= {6*s:.3f} ok {rows[-1]["in_band"] and rows[-1]["next_ok"]}',flush=True)
    OUT[name]=dict(rows=rows,claim=claim,two_F=naive)
sq,_=lattice((6,1),False); bandrow('chain of 6 squares',sq,sq,2,14,12,12)
sq,_=lattice((3,2),False); bandrow('3x2 sheet',sq,sq,2,16,12,12)
sq,_=lattice((1,1,1),False); bandrow('cube',sq,sq,3,24,12,12)
bandrow('cube, one face left out',sq,sq[:5],3,24,12,10)
sq,w=lattice((4,4),True); bandrow('4x4 torus',np.vstack([sq,w[:1],w[4:5]]) if 0 else np.vstack([sq,w]),sq,2,8,48,32)
# ---------- 1b. one square, SU(N) class functions: spectrum and the N=4 exception
def oneface(N,lam,lev):
    P=[p for n in range(lev+1) for p in itertools.product(range(lev+1),repeat=N-1) if n==0 and all(p[i]>=p[i+1] for i in range(N-2))]; P=sorted(set(P)); ix={p:i for i,p in enumerate(P)}
    def cas(p): n=sum(p); return (n*N-n*n/N+sum(p[i]*(p[i]+1-2*(i+1)) for i in range(N-1)))/2
    M=np.diag([4*cas(p)+lam*N for p in P])
    for p in P:
        q=list(p)+[0]
        for i in range(N):
            r=q[:];r[i]+=1
            if i and r[i]>r[i-1]: continue
            r=tuple(a-r[-1] for a in r[:-1])
            if r in ix: M[ix[r],ix[p]]-=lam/2; M[ix[p],ix[r]]-=lam/2
    return np.linalg.eigvalsh(M),sorted(set(round(4*cas(p),6) for p in P))[:4]
for N in(2,3,4,5,6):
    CF=(N*N-1)/(2*N); lc=(N*N-1)/(2*N*(N+2)); c2=10 if N==4 else 6*CF; thr=13/49 if N==4 else 9/25
    for x in(.5*thr,.999*thr):
        w,cs=oneface(N,x*lc,14 if N<4 else (9 if N==4 else 6)); g=w-w[0]; s=S(x); mid=(4*CF*(2-s)+c2*s)/2; cnt=int((g[1:]<mid).sum())
        print(f'one square SU({N}) Casimirs/4C_F {[round(c/4/CF,4) for c in cs]} x {x:.3f} count {cnt} expected {1 if N==2 else 2} band ok {g[1]>=4*CF*s and g[cnt]<=4*CF*(2-s)} next {g[cnt+1]:.3f} >= {c2*s:.3f} {g[cnt+1]>=c2*s}; empty window width {s*c2-(2-s)*4*CF:.4f}')
        OUT[f'oneface SU({N}) x={x:.3f}']=dict(count=cnt,next=float(g[cnt+1]),floor2=c2*s)
# ---------- 1c. SU(2), two squares sharing a link: theta network labels (j1,j2,j12) doubled
from math import factorial as f_
def sixj(a,b,c,d,e,f):   # doubled integers
    def tri(a,b,c): return Fr(f_((a+b-c)//2)*f_((a-b+c)//2)*f_((-a+b+c)//2),f_((a+b+c)//2+1))
    ok=lambda a,b,c:(a+b+c)%2==0 and abs(a-b)<=c<=a+b
    if not(ok(a,b,c) and ok(a,e,f) and ok(d,b,f) and ok(d,e,c)): return 0.
    tt=tri(a,b,c)*tri(a,e,f)*tri(d,b,f)*tri(d,e,c); s=0
    for t in range(max(a+b+c,a+e+f,d+b+f,d+e+c)//2,min(a+b+d+e,b+c+e+f,a+c+d+f)//2+1):
        s+=Fr((-1)**t*f_(t+1),f_(t-(a+b+c)//2)*f_(t-(a+e+f)//2)*f_(t-(d+b+f)//2)*f_(t-(d+e+c)//2)*f_((a+b+d+e)//2-t)*f_((b+c+e+f)//2-t)*f_((a+c+d+f)//2-t))
    return float(s)*np.sqrt(float(tt))
J=8; Bs=[(a,b,c) for a in range(J+1) for b in range(J+1) for c in range(abs(a-b),min(a+b,J)+1,2)]; ix={b:i for i,b in enumerate(Bs)}; n=len(Bs)
W1=np.zeros((n,n));W2=np.zeros((n,n)); cz=lambda j:j*(j+2)/4
for a,b,c in Bs:
    for da in(1,-1):
        for dc in(1,-1):
            t=(a+da,b,c+dc)
            if t in ix: W1[ix[t],ix[a,b,c]]=np.sqrt((a+1)*(a+da+1)*(c+1)*(c+dc+1))*sixj(a,c,b,c+dc,a+da,1)**2
            t=(a,b+da,c+dc)
            if t in ix: W2[ix[t],ix[a,b,c]]=np.sqrt((b+1)*(b+da+1)*(c+1)*(c+dc+1))*sixj(b,c,a,c+dc,b+da,1)**2
low=[i for i,b in enumerate(Bs) if max(b)<=J-3]
chk=(W1@W2-W2@W1)[np.ix_(low,low)]; print('SU(2) two squares: dim',n,'tr1,tr2 commute defect',abs(chk).max(),'norm of tr1 (<2)',abs(np.linalg.eigvalsh(W1)).max(),'<1|tr^2|1>',(W1@W1)[0,0])
E=np.diag([3*cz(a)+3*cz(b)+cz(c) for a,b,c in Bs]); lc=3/16
for x in(.1,.3,.359,.9):
    w,v=np.linalg.eigh(E+x*lc*(4*np.eye(n)-W1-W2)); g=w-w[0]; s=S(x); p=v[:,0]; cov=p@W1@W2@p-(p@W1@p)*(p@W2@p); mid=(3*(2-s)+4.5*s)/2; cnt=int((g[1:]<mid).sum())
    print(f'SU(2) two squares x {x} levels {np.round(g[1:6],4)} band1 [{3*s:.3f},{3*(2-s):.3f}] next>= {4.5*s:.3f} count {cnt if x<.36 else "bands overlap"} (expected 2; "2F" would be 4); cov {cov:.5f}, clustering bound at R=0: {8/s:.2f} (larger than the trivial 4: empty information)')
    OUT[f'SU2 two squares x={x}']=dict(levels=g[1:6].tolist(),count=cnt,cov=float(cov))
# ---------- 2. LOCALITY of T, U(1) chain of n squares, exact recursion in fractions, then tail
nf=6; K=8
def links(h): h=(0,)+h+(0,); return [h[i]-h[i+1] for i in range(nf+1)]+[h[i] for i in range(1,nf+1)]+[h[i] for i in range(1,nf+1)]  # verticals, tops, bottoms
def en(h): return sum(a*a for a in links(h))
G=np.array([links(tuple(int(i==j) for j in range(nf))) for i in range(nf)]); Q=(G@G.T).tolist()
dot=lambda h,g: sum(h[i]*Q[i][j]*g[j] for i in range(nf) if h[i] for j in range(max(0,i-1),min(nf,i+2)))
T=[None,{}]
for i in range(nf):
    for s in(1,-1): h=[0]*nf;h[i]=s;T[1][tuple(h)]=Fr(1,8)
for k in range(2,K+1):
    acc=defaultdict(Fr)
    for i in range(1,k):
        for h,a in T[i].items():
            for g,b in T[k-i].items():
                q=dot(h,g)
                if q: acc[tuple(x+y for x,y in zip(h,g))]-=q*a*b
    T.append({h:v/en(h) for h,v in acc.items() if any(h) and v})
print('T_k block counts',[len(t) for t in T[1:]],'time',round(time.time()-t0,1))
# link e = left end vertical (vertices (0,0),(0,1)); block touching vertex column j has reach j.
def reach(h): l=links(h); return max(max([i for i in range(nf+1) if l[i]],default=0),max([i for i in range(1,nf+1) if h[i-1]],default=0))
print('LOCALITY: tail(R) = sum_{X containing e, reach>=R} C_e|T_X| for e = end link; orders 1..8 plus the proved remainder; bound x^R/(4R(1-x))')
OUT['locality']=[]
for x in(.001,.1,.5,.8):
    l=x/2; tot=defaultdict(float)
    for k in range(1,K+1):
        for h,v in T[k].items(): tot[h]+=float(v)*l**k
    rem=x**(K+1)/(4*(K+1)*(1-x))
    for R in range(1,7):
        t=sum(h[0]**2*abs(v) for h,v in tot.items() if h[0] and reach(h)>=R); bd=x**R/(4*R*(1-x)); ctl=x**(2*R)/(8*R*(1-x))
        OUT['locality'].append(dict(x=x,R=R,tail=t,remainder=rem,bound=bd,control=ctl))
        print(f'x {x} R {R} tail {t:.3e} (+{rem:.1e}) bound {bd:.3e} holds {t+min(rem,bd-0 if 0 else rem)<=bd or t<=bd}  control "each face reaches 2" {ctl:.3e} {"FAILS" if t>ctl else "passes"}')
# ---------- 3+4. CLUSTERING and box limit, U(1) chain
def chain(n,l,q,k=1):
    sh=(q,)*n; m=(q-1)//2; h=np.arange(-m,m+1); idx=np.indices(sh)-m; E=np.zeros(sh); prev=0
    for i in range(n): E+=2.*idx[i]**2+(idx[i]-prev)**2; prev=idx[i]
    E+=prev**2
    def cosi(v,i):
        o=np.zeros_like(v); a=[slice(None)]*n;b=a[:];a[i]=slice(1,None);b[i]=slice(None,-1); o[tuple(a)]+=v[tuple(b)]/2;o[tuple(b)]+=v[tuple(a)]/2; return o
    def mv(v): v=v.reshape(sh); o=(E+l*n)*v; 
    def mv(v):
        v=v.reshape(sh); o=(E+l*n)*v
        for i in range(n): o=o-l*cosi(v,i)
        return o.ravel()
    if q**n<=2187:
        w,v=np.linalg.eigh(np.array([mv(z) for z in np.eye(q**n)])); return w[:k],[v[:,j].reshape(sh) for j in range(k)],cosi
    v0=np.zeros(q**n);v0[(q**n)//2]=1; v0+=1e-3*np.random.default_rng(0).random(q**n)
    w,v=sl.eigsh(sl.LinearOperator((q**n,)*2,matvec=mv,dtype=float),k=k,which='SA',tol=1e-13,ncv=max(30,4*k),v0=v0); o=np.argsort(w); return w[o],[v[:,j].reshape(sh) for j in o],cosi
def ev(p,cosi,i,j=None):
    a=cosi(p,i); return float((p*a).sum()) if j is None else float((a*cosi(p,j)).sum())
np.random.seed(0); n=7; q=5
print('CLUSTERING U(1) chain of 7 squares, A=cos(theta_1), B=cos(theta_{R+2}); |A|=1, nu(B)=1, b=1; bound = min over mu of e^{-mu R}/s_mu')
OUT['cluster']=[]
for x in(.003,.01,.1,.3,.6,.9,.98):
    w,vs,cosi=chain(n,x/2,q if x>.05 else 3,2)   # small x: 3 flux values, dense (levels nearly degenerate)
    for R in range(0,6):
        ys=np.linspace(x,1,4001)[:-1]; bd=float(np.min((x/ys)**R/np.sqrt(1-ys)))
        c=[abs(ev(p,cosi,0,R+1)-ev(p,cosi,0)*ev(p,cosi,R+1)) for p in vs]
        OUT['cluster'].append(dict(x=x,R=R,cov=c[0],bound=bd,excited=c[1])); print(f'x {x} R {R} |cov| vacuum {c[0]:.3e} bound {bd:.3e} ok {c[0]<=bd} | control: first excited state {c[1]:.3e} {"FAILS" if c[1]>bd else "passes"}')
print('BOX LIMIT: B=cos(theta_middle), n squares each side; |<B>_n - <B>_4| against 2-box bound min_mu (1-s_mu)/s_mu e^{-mu(n+1)}'); OUT['box']=[]
for x in(.3,.9):
    r=[]
    for n in range(0,5):
        w,vs,cosi=chain(2*n+1,x/2,5 if n<4 else 3); r.append(ev(vs[0],cosi,n))
    w,vs,cosi=chain(7,x/2,3); trunc=abs(ev(vs[0],cosi,3)-r[3])
    for n in range(0,4):
        ys=np.linspace(x,1,4001)[1:-1]; s=np.sqrt(1-ys); bd=float(np.min((1-s)/s*(x/ys)**(n+1)))
        OUT['box'].append(dict(x=x,n=n,diff=abs(r[n]-r[3]),bound=bd)); print(f'x {x} n {n} <B> {r[n]:.10f} diff to n=3 {abs(r[n]-r[3]):.2e} bound {bd:.3e}')
    print('   n=4 (3 flux values)',r[4],'effect of 3 against 5 values at n=3',trunc)
exec(open('cons_more.py').read())
json.dump(OUT,open('results.json','w'),indent=1); print('time',round(time.time()-t0,1))
