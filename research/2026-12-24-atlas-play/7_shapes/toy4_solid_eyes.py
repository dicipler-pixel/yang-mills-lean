# SCRIPT: toy4_solid_eyes
# Each solid as a set of directions; walk every face; add up price and phase.
import numpy as np, itertools
from scipy.spatial import ConvexHull
phi=(1+5**.5)/2
def bound(g,N): return N*np.log(np.cos((np.pi-g)/N)/np.cos(np.pi/N))
def cyc(p): return [p,(p[2],p[0],p[1]),(p[1],p[2],p[0])]
ico=[q for a,b in itertools.product([-1,1],repeat=2) for q in cyc((0,a,b*phi))]
cube=list(itertools.product([-1,1],repeat=3))
S={'tetra':[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],'cube':cube,
   'octa':[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],
   'dodeca':cube+[q for a,b in itertools.product([-1,1],repeat=2) for q in cyc((0,a/phi,b*phi))],'icosa':ico}
def ket(v):
    th=np.arccos(np.clip(v[2],-1,1));ph=np.arctan2(v[1],v[0]); return np.array([np.cos(th/2),np.sin(th/2)*np.exp(1j*ph)])
def loop(f):
    K=[ket(v) for v in f]; return np.prod([np.vdot(K[i],K[(i+1)%len(K)]) for i in range(len(K))])
for name,pts in S.items():
    V=np.array(pts,float);V/=np.linalg.norm(V,axis=1)[:,None];H=ConvexHull(V);gr={}
    for s,eq in zip(H.simplices,H.equations): gr.setdefault(tuple(np.round(eq,6)),set()).update(s)
    F=[]
    for eq,idx in gr.items():
        n=np.array(eq[:3]);idx=list(idx);c=V[idx].mean(0);e1=V[idx[0]]-c;e1/=np.linalg.norm(e1);e2=np.cross(n,e1)
        idx.sort(key=lambda i:np.arctan2((V[i]-c)@e2,(V[i]-c)@e1));F.append([V[i] for i in idx])
    z=[loop(f) for f in F];p=len(F[0]);price=-sum(np.log(abs(x)) for x in z)
    D=np.random.default_rng(0).normal(size=(50,3));D/=np.linalg.norm(D,axis=1)[:,None]
    first=next(m for m in range(1,13) if np.ptp(((D@V.T)**m).sum(1))>1e-8)
    print(name,'faces',len(F),'corners per face',p,'phase sum/2pi',sum(np.angle(x) for x in z)/(2*np.pi),'price/2pi',price/(2*np.pi),'formula',len(F)*bound(2*np.pi/len(F),p)/(2*np.pi),'first order that depends on direction',first)
# fine meshes
def refine(V,T):
    V=list(V);mid={};out=[]
    def m(i,j):
        k=(min(i,j),max(i,j))
        if k not in mid:
            v=V[i]+V[j];mid[k]=len(V);V.append(v/np.linalg.norm(v))
        return mid[k]
    for a,b,c in T:
        ab,bc,ca=m(a,b),m(b,c),m(c,a);out+=[(a,ab,ca),(b,bc,ab),(c,ca,bc),(ab,bc,ca)]
    return np.array(V),out
V=np.array(ico,float);V/=np.linalg.norm(V,axis=1)[:,None];H=ConvexHull(V);T=[]
for s,eq in zip(H.simplices,H.equations):
    a,b,c=s
    if np.dot(np.cross(V[b]-V[a],V[c]-V[a]),eq[:3])<0: b,c=c,b
    T.append((a,b,c))
d=lambda x,y:(x*y).sum(-1)
for lev in range(7):
    A=V[[t[0] for t in T]];B=V[[t[1] for t in T]];C=V[[t[2] for t in T]]
    tri=sum(-0.5*np.log((1+d(x,y))/2) for x,y in [(A,B),(B,C),(C,A)]).sum()
    cen=A+B+C;cen/=np.linalg.norm(cen,axis=1)[:,None];E={}
    for f,t in enumerate(T):
        for i in range(3): E.setdefault(tuple(sorted((t[i],t[(i+1)%3]))),[]).append(f)
    E=np.array(list(E.values()));hx=2*(-0.5*np.log((1+d(cen[E[:,0]],cen[E[:,1]]))/2)).sum()
    print('level',lev,'faces',len(T),'triangles price/2pi',tri/(2*np.pi),'hexagon dual price/2pi',hx/(2*np.pi))
    if lev<6: V,T=refine(V,T)
for n in [4,16,64,256]:
    u=np.tan(np.linspace(-np.pi/4,np.pi/4,n+1));X,Y=np.meshgrid(u,u,indexing='ij')
    P=np.stack([X,Y,np.ones_like(X)],-1);P/=np.linalg.norm(P,axis=-1,keepdims=True)
    l=lambda a,b:(-0.5*np.log((1+d(a,b))/2)).sum()
    one=l(P[:-1,:-1],P[1:,:-1])+l(P[:-1,1:],P[1:,1:])+l(P[:-1,:-1],P[:-1,1:])+l(P[1:,:-1],P[1:,1:])
    print('square mesh n',n,'price/2pi',6*one/(2*np.pi))
print('tan(pi/3)',3**.5,'tan(pi/4)',1,'tan(pi/6)',3**-.5)
