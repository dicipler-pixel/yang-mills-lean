# SCRIPT: C1-CONE
# One count, two ends. Floor h >= points / M, where M = most times one face is used when every point in turn spreads its own fan.
# Complete web: M/points = 3/k. Open flat box, n points a side, n even: M/points = n/2, any dimension >= 2.
# Check 1: count M by hand on boxes. Check 2: signs, exact h of small open sheets by trying every pattern.
import itertools, numpy as np
def M(n,dim):
    from collections import Counter
    C=Counter(); rng=range(n)
    for x in itertools.product(rng,repeat=dim):
        for a in range(dim):
            for u in itertools.product(rng,repeat=dim):
                if u[a]==n-1: continue
                # fan path from x: move coordinate 0 first, then 1, ... door u -> u+e_a.  left over = strips in planes (a,b), b>a
                for b in range(a+1,dim):
                    lo,hi=sorted((x[b],u[b]))
                    for t in range(lo,hi):
                        # coords <b have reached u, coords >b still at x
                        p=list(u[:b])+[t]+list(x[b+1:]); C[(a,b,tuple(p))]+=1
    return max(C.values())/n**dim
for n,d in ((2,2),(3,2),(4,2),(6,2),(8,2),(2,3),(3,3),(4,3),(2,4),(3,4)): print('box n=%d dim=%d  M/points=%.4f  n/2=%.4f (odd: (n^2-1)/2n=%.4f)'%(n,d,M(n,d),n/2,(n*n-1)/2/n))
def h2(n):
    # signs on an open sheet: D = least total distance joining odd faces to each other or to the rim (dual shortest routes); by BFS over all patterns
    m=(n-1)**2; ed=[]
    f=lambda i,j:1<<(i*(n-1)+j) if 0<=i<n-1 and 0<=j<n-1 else 0
    for i in range(n-1):
        for j in range(n): ed.append(f(i,j-1)|f(i,j))
    for i in range(n):
        for j in range(n-1): ed.append(f(i-1,j)|f(i,j))
    D=np.full(1<<m,-1,np.int32); D[0]=0; fr=np.array([0]); d=0
    while len(fr):
        d+=1; nx=np.unique(np.concatenate([fr^e for e in ed])); nx=nx[D[nx]<0]; D[nx]=d; fr=nx
    N=np.array([bin(x).count('1') for x in range(1<<m)]); r=N[1:]/D[1:]; i=int(np.argmin(r)); return r[i],N[i+1],D[i+1]
for n in (2,3,4,5): print('open sheet %d x %d points: h = %.5f (N=%d, D=%d)   2/n = %.5f  2n/(n^2-1) = %.5f'%((n,n)+h2(n)+(2/n,2*n/(n*n-1))))
