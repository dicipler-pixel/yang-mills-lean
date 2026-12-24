# SCRIPT: cons_more.py -- run by cons_test.py: static pair bands, box limit of V, SU(2) three squares
def pair(gen,faces,start,x,Ecut,k):
    st=np.vstack([gen,-gen]).astype(int); z=start.astype(int); ix={tuple(z):0};B=[z];q=[z]
    while q:
        c=q.pop()
        for n in c+st:
            if n@n<=Ecut and tuple(n) not in ix: ix[tuple(n)]=len(B);B.append(n);q.append(n)
    B=np.array(B);n=len(B);A=np.zeros((n,n))
    for f in faces.astype(int):
        for i,v in enumerate(B+f):
            j=ix.get(tuple(v))
            if j is not None: A[i,j]+=1;A[j,i]+=1
    return np.linalg.eigvalsh(np.diag((B**2).sum(1)+x/2*len(faces))-x/4*A)[:k]      # d=2: lambda=x/2
print('STATIC PAIR U(1), 2x2 sheet: lowest band = one level per shortest path when x < (2D+1)/(D+1)^2'); OUT['pair']=[]
sq,_=lattice((2,2),False); L={}
lk=lambda l:L.setdefault(l,len(L)); nm=tuple
for x0 in itertools.product(*[range(b+1) for b in (2,2)]):      # same order as lattice()
    a=list(x0);a[0]+=1;b=list(x0);b[1]+=1
    if a[0]>2 or b[1]>2: continue
    for l in((nm(x0),0),(nm(a),1),(nm(b),0),(nm(x0),1)): lk(l)
for D,path,npath in((2,[((0,0),0),((1,0),1)],2),(4,[((0,0),0),((1,0),0),((2,0),1),((2,1),1)],6),(3,[((0,0),0),((1,0),0),((2,0),1)],3)):
    stt=np.zeros(sq.shape[1],int); stt[[L[p] for p in path]]=1; th=(2*D+1)/(D+1)**2
    for x in(.5*th,.999*th):
        e0=pair(sq,sq,np.zeros_like(stt),x,16,1)[0]; g=pair(sq,sq,stt,x,16+D,npath+2)-e0; s=S(x); mid=((2-s)*D+(D+2)*s)/2; cnt=int((g<mid).sum())
        OUT['pair'].append(dict(D=D,x=x,count=cnt,levels=g.tolist())); print(f'D {D} x {x:.3f} count {cnt} paths {npath} levels [{g[0]:.4f},{g[npath-1]:.4f}] in [{D*s:.3f},{D*(2-s):.3f}] next {g[npath]:.3f} >= {(D+2)*s:.3f}')
print('BOX LIMIT OF V: U(1) chain, unit charges at the two ends of the middle rung, n squares each side'); OUT['Vbox']=[]
def chainE(n2,l,q,ch):
    sh=(q,)*n2;m=(q-1)//2;idx=np.indices(sh)-m;E=np.zeros(sh);prev=0*idx[0]
    for i in range(n2): E+=2.*idx[i]**2+(idx[i]-prev+(ch and i==n2//2))**2;prev=idx[i]
    E+=prev**2
    def mv(v):
        v=v.reshape(sh);o=(E+l*n2)*v
        for i in range(n2):
            a=[slice(None)]*n2;b=a[:];a[i]=slice(1,None);b[i]=slice(None,-1);a=tuple(a);b=tuple(b);o[a]-=l/2*v[b];o[b]-=l/2*v[a]
        return o.ravel()
    v0=np.exp(-E.ravel()); return sl.eigsh(sl.LinearOperator((q**n2,)*2,matvec=mv,dtype=float),k=1,which='SA',tol=1e-13,ncv=30,v0=v0)[0][0]
for x in(.3,.9):
    V=[chainE(2*n,x/2,5,1)-chainE(2*n,x/2,5,0) for n in(1,2,3)]; OUT['Vbox'].append(dict(x=x,V=V)); print('x',x,'V for n=1,2,3',[f'{v:.10f}' for v in V],'window',round(S(x),4),1)
print('SU(2) THREE SQUARES IN A ROW, d=2: labels j1,r1,t,b,r2,j3 (doubled), faces 1 and 3 at distance R=1')
JJ=4; tr=lambda a,b,c:(a+b+c)%2==0 and abs(a-b)<=c<=a+b
B3=[z for z in itertools.product(range(JJ+1),repeat=6) if tr(z[0],z[1],z[2]) and tr(z[0],z[1],z[3]) and tr(z[2],z[4],z[5]) and tr(z[3],z[4],z[5])]; i3={z:i for i,z in enumerate(B3)}
from functools import lru_cache
sj=lru_cache(None)(sixj)
def faceop(loop,spec):   # loop: positions of the edges in cyclic order; spec[i]: label position at the vertex between loop[i], loop[i+1]
    R=[];C=[];V=[]
    for z in B3:
        for ds in itertools.product((1,-1),repeat=len(loop)):
            y=list(z)
            for p,dd in zip(loop,ds): y[p]+=dd
            y=tuple(y)
            if y not in i3: continue
            a=1.
            for i,p in enumerate(loop):
                o=loop[(i+1)%len(loop)]; l=z[spec[i]]; a*=np.sqrt((z[p]+1)*(y[p]+1))*(-1)**((l+z[p]+y[o]+1)//2)*sj(z[p],z[o],l,y[o],y[p],1)
            R.append(i3[y]);C.append(i3[z]);V.append(a)
    return sp.csr_matrix((V,(R,C)),(len(B3),)*2)
F1=faceop([0,1],[2,3]);F3=faceop([4,5],[2,3]);F2=faceop([2,4,3,1],[5,5,0,0])
low=np.array([i for i,z in enumerate(B3) if max(z)<=JJ-2])
print('dim',len(B3),'checks: symmetric',abs(F2-F2.T).max(),abs(F1-F1.T).max(),'commute',abs((F1@F2-F2@F1)[low][:,low]).max(),abs((F3@F2-F2@F3)[low][:,low]).max(),abs((F1@F3-F3@F1)).max(),'norm of tr2',sl.eigsh(F2,k=1)[0][0])
E3=np.array([3*cz(a)+cz(b)+cz(c)+cz(d)+cz(e)+3*cz(f) for a,b,c,d,e,f in B3]); OUT['SU2 three']=[]
for x in(.001,.01,.1,.35):
    lam=x*3/16; H=(sp.diags(E3+6*lam)-lam*(F1+F2+F3)).tocsc(); w,v=sl.eigsh(H,k=6,sigma=-1,tol=1e-13); o=np.argsort(w);w=w[o];s=S(x); cc=[]
    for p in(v[:,o[0]],v[:,o[1]]): cc.append(abs(p@(F1@(F3@p))-(p@(F1@p))*(p@(F3@p))))
    ys=np.linspace(x,1,4001)[:-1]; bd=8*float(np.min((x/ys)/np.sqrt(1-ys))); g=w-w[0]; mid=(3*(2-s)+4.5*s)/2
    OUT['SU2 three'].append(dict(x=x,cov=cc,bound=bd,levels=g.tolist())); print(f'x {x} levels {np.round(g[1:],4)} count {int((g[1:]<mid).sum())} (expected 3) |cov| vacuum {cc[0]:.2e} first excited {cc[1]:.2e} bound R=1 {bd:.3e}')
