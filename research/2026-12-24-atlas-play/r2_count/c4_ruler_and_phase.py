# SCRIPT: R2C_04_RULER_AND_PHASE  own check of toy 1 (S3, k=4) and toy 4 (phase gauge)
import itertools as I, numpy as np, math
from fractions import Fraction as F
G=list(I.permutations(range(3))); mul=lambda a,b: tuple(a[b[i]] for i in range(3)); inv=lambda a: tuple(sorted(range(3),key=lambda i:a[i]))
ix={g:i for i,g in enumerate(G)}; M=[[ix[mul(a,b)] for b in G] for a in G]; V=[ix[inv(a)] for a in G]
kind=[{3:0,1:1,0:2}[sum(g[i]==i for i in range(3))] for g in G]; e=ix[(0,1,2)]
E=list(I.combinations(range(4),2)); T=list(I.combinations(range(4),3))
seen=set()
for x in I.product(range(6),repeat=3):           # star gauge at 0: edges 01,02,03 trivial
    a=dict(zip(E,(e,e,e)+x)); f=lambda i,j: a[(i,j)] if i<j else V[a[(j,i)]]
    N=[0,0,0]
    for i,j,k in T: N[kind[M[M[f(i,j)][f(j,k)]][f(k,i)]]]+=1
    Ds=set()
    for g in I.product(range(6),repeat=3):
        g=(e,)+g; c=[0,0,0]
        for i,j in E: c[kind[M[M[V[g[i]]][a[(i,j)]]][g[j]]]]+=1
        Ds.add((c[1],c[2]))
    seen.add((N[1],N[2],frozenset(Ds)))
for t in [F(1,4),F(1,2),F(3,4),F(8,9),F(1),F(3,2),F(2),F(5)]:
    h=min((n1+t*n2)/min(p+t*q for p,q in D) for n1,n2,D in seen if n1+n2); print('S3 k=4 three-cycle cost',t,' h =',h,float(h))
def Dph(S,starts=60,seed=0):
    k=len(S); rng=np.random.default_rng(seed); best=-1
    for _ in range(starts):
        v=rng.normal(size=(k,k)); v/=np.linalg.norm(v,axis=1)[:,None]
        for it in range(3000):
            old=v.copy()
            for i in range(k):
                g=S[i]@v; n=np.linalg.norm(g); v[i]=g/n if n>1e-14 else v[i]
            if abs(v-old).max()<1e-13: break
        best=max(best,np.sum(S*(v@v.T))/2)
    return (k*(k-1)/2-best)/2
for k in range(3,7):
    pr=list(I.combinations(range(1,k),2)); best=(9,)
    classes=set()
    for m in range(2**len(pr)):
        if m==0: continue
        S=np.ones((k,k))-np.eye(k)
        for b,(i,j) in enumerate(pr):
            if m>>b&1: S[i,j]=S[j,i]=-1
        N=sum(S[i,j]*S[j,l]*S[i,l]<0 for i,j,l in I.combinations(range(k),3))
        key=(N,tuple(np.round(np.linalg.eigvalsh(S),6)))   # cospectral classes merged only as a speed-up, k<=6
        if key in classes: continue
        classes.add(key); r=N/Dph(S,20); best=min(best,(r,N))
    print('phase gauge k=%d h=%.8f N=%d'%(k,*best))
print('conference k=6',20/(3*(5-math.sqrt(5))), (5+math.sqrt(5))/3)
