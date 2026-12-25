# SCRIPT: check_witness_and_phase
# (1) plain-Python recheck of the K16 witness; (2) star-surplus identity; (3) conference two-graphs with phases; (4) is moving the cut enough?
import itertools, numpy as np
from fractions import Fraction
L=open('../6_rulers/f2_k16_witness.txt').read().split('negative edges:')[1].split()
neg={tuple(map(int,e.split('-'))) for e in L}
k=16; pairs=list(itertools.combinations(range(k),2))
a={p:int(p in neg) for p in pairs}
T=[t for t in itertools.combinations(range(k),3) if (a[t[0],t[1]]+a[t[0],t[2]]+a[t[1],t[2]])%2]
N=len(T)
best=min(sum(a[u,v]^((g>>u)&1)^((g>>v)&1) for u,v in pairs) for g in range(2**(k-1)))
stars=[sum(x in t for t in T) for x in range(k)]
codeg={p:sum(p[0] in t and p[1] in t for t in T) for p in pairs}
print('witness: N=%d D=%d N/D=%s excess over 16/3 = %s'%(N,best,Fraction(N,best),Fraction(N,best)-Fraction(16,3)))
print('star costs',stars,' sum(C-D)/(3D) =',Fraction(sum(s-best for s in stars),3*best))
from collections import Counter
print('codegree histogram',sorted(Counter(codeg.values()).items()))
# conference (Paley) two-graphs on p+1 points
for p in (5,13,17,29,37):
    sq={x*x%p for x in range(1,p)}; n=p+1
    S=np.ones((n,n)); np.fill_diagonal(S,0)
    for i in range(p):
        for j in range(p):
            if i!=j and (i-j)%p not in sq: S[i,j]=-1
    Nn=round((n*(n-1)*(n-2)/6-np.trace(S@S@S)/6)/2); lam=np.linalg.eigvalsh(S).max()
    Dv=n*(n-1-lam)/4
    print('conference k=%2d  N=%d  lambda_max=%.4f (sqrt(k-1)=%.4f)  D_phase=%.4f  N/D_phase=%.4f  k/3=%.4f  excess=%.4f'%(n,Nn,lam,np.sqrt(n-1),Dv,Nn/Dv,n/3,Nn/Dv-n/3))
# is rotating the cut as good as any re-signing, for marks on a circle?
rng=np.random.default_rng(3); worse=0; trials=4000
for t in range(trials):
    v=int(rng.integers(7,60))|1; m=int(rng.integers(3,min(12,v))); marks=sorted(rng.choice(v,m,replace=False).tolist())
    def longs(c):
        s=sorted((x-c)%v for x in marks); return sum(1 for x,y in itertools.combinations(s,2) if y-x>v/2)
    cut=min(longs(c) for c in range(v))
    eps=[int((y-x)>v/2) for x,y in itertools.combinations(marks,2)]; P_=list(itertools.combinations(range(m),2))
    D=min(sum(e^((g>>i)&1)^((g>>j)&1) for e,(i,j) in zip(eps,P_)) for g in range(2**(m-1)))
    worse+=cut>D
    if cut>D and worse==1: print('  first case where cutting is not enough: v=%d marks=%s cut=%d D=%d'%(v,marks,cut,D))
print('circle mark sets where the best cut beats no worse than D: %d of %d; strictly worse: %d'%(trials-worse,trials,worse))
