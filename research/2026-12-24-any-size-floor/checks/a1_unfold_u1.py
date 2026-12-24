# SCRIPT: a1_unfold_u1.py
# U(1) tree terms, exact fractions. theta_k(e) two ways: directly at a fixed link, and by translation classes.
import itertools, sys
from fractions import Fraction as F
from collections import defaultdict
def run(d,L,kmax):   # L=None: Z^d ; L=side of torus
    w=(lambda x:tuple(c%L for c in x)) if L else tuple
    def sh(x,i,s=1): y=list(x); y[i]+=s; return w(y)
    def face(x,i,j):  # links (site,dir) with signs
        return ((( x,i),1),((sh(x,i),j),1),((sh(x,j),i),-1),((x,j),-1))
    def leaf(f):
        X=frozenset(face(*f)); return {X:F(1,8),frozenset((l,-n) for l,n in X):F(1,8)}
    def prod(A,B):
        out=defaultdict(F)
        for X,a in A.items():
            dx=dict(X)
            for Y,b in B.items():
                s=sum(n*dx.get(l,0) for l,n in Y)
                if s:
                    z=dict(dx)
                    for l,n in Y: z[l]=z.get(l,0)+n
                    out[frozenset((l,n) for l,n in z.items() if n)]-=s*a*b
        return {Z:c/sum(n*n for l,n in Z) for Z,c in out.items() if Z and c}
    def faces_at(link):
        x,i=link; r=set()
        for j in range(d):
            if j!=i:
                a,b=sorted((i,j)); r.add((x,a,b)); r.add((sh(x,j,-1),a,b))
        return r
    lf=lambda s:{l for f in s for l,_ in face(*f)}
    def nbr(s): return {f for l in lf(s) for f in faces_at(l)}
    memo={}
    def G(t):   # t = face or (t1,t2)
        if len(t)==3: return leaf(t)
        if t not in memo: memo[t]=prod(G(t[0]),G(t[1]))
        return memo[t]
    def grow(seed,k): # all k-face connected collections (as sets of possible faces) reachable from seed
        S={frozenset(seed)}; 
        for _ in range(k-1): S={s|{f} for s in S for f in nbr(s)}|S
        return S
    def trees(k,seqs):
        def sh_(seq):
            if len(seq)==1: yield seq[0]; return
            for m in range(1,len(seq)):
                for a in sh_(seq[:m]):
                    for b in sh_(seq[m:]): yield (a,b)
        for q in seqs: yield from sh_(q)
    def seqs(starts,k):  # ordered k-tuples of faces, connected, containing a start face
        T=set()
        for s in starts:
            for c in grow([s],k):
                for q in itertools.product(sorted(c),repeat=k):
                    if s in q: T.add(q)
        return T
    o=tuple([0]*d); res=[]
    for k in range(1,kmax+1):
        per=[]
        for i in range(d if k<3 else 1):
            e=(o,i); tot=F(0)
            for t in trees(k,seqs(faces_at(e),k)):
                for X,a in G(t).items(): tot+=dict(X).get(e,0)**2*abs(a)
            per.append(tot)
        cls=F(0)   # class representatives: first leaf based at the origin
        for t in trees(k,[q for q in seqs([(o,i,j) for i in range(d) for j in range(i+1,d)],k) if q[0][0]==o]):
            for X,a in G(t).items(): cls+=sum(n*n for l,n in X)*abs(a)
        cat=[1,1,2,5][k-1]; th1=F(2*(d-1),4)
        res.append((k,[str(p) for p in per],str(cls/d),str(cat*th1**k))); assert all(p==cls/d for p in per) and cls/d<=cat*th1**k
    print('d',d,'side',L,res,flush=True)
run(2,None,3); run(2,4,3); run(3,None,2); run(3,4,2); run(3,None,3)
