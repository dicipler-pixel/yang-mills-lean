# SCRIPT: MERSENNE_AND_MAGNET_03
# (a) affine doubling rooms (x->x+-1, 2x, x/2 on Z/p): does the slowest tick care about the order of 2 mod p?
# (b) quantum check: spin-1/2 Heisenberg ferromagnet on a graph; its gap above the ground multiplet should equal the
#     graph Laplacian gap (Caputo-Liggett-Richthammer 2010). Checked by exact diagonalisation on small graphs.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, itertools
from prime_rooms_gap_02 import affine2, isprime
def ordmod(a,p):
    k,x=1,a%p
    while x!=1: x=x*a%p; k+=1
    return k
print('(a) p, ord_p(2), affine gap')
for p in [8191, 8179, 8209, 131071, 131059, 131101]:
    print(p, ordmod(2,p), round(affine2(p),6), flush=True)
def lap_gap(edges,n):
    L=np.zeros((n,n))
    for a,b in edges: L[a,a]+=1;L[b,b]+=1;L[a,b]-=1;L[b,a]-=1
    return np.sort(np.linalg.eigvalsh(L))[1]
def heis_gap(edges,n):
    # H = sum_edges (1 - P_swap)/... use H = sum (1/4 - S_a.S_b) ; swap P = 1/2 + 2 S.S so 1/4 - S.S = (1-P)/2
    # use H = sum (1 - P_ab): its gap equals the Laplacian gap of the graph with unit weights (interchange process)
    N=2**n; rows=[];cols=[];vals=[]
    for s in range(N):
        diag=0.0
        for a,b in edges:
            ba=(s>>a)&1; bb=(s>>b)&1
            if ba==bb: continue
            diag+=1.0
            t=s^(1<<a)^(1<<b)
            rows.append(s);cols.append(t);vals.append(-1.0)
        rows.append(s);cols.append(s);vals.append(diag)
    H=sp.csr_matrix((vals,(rows,cols)),shape=(N,N))
    ev=np.sort(sla.eigsh(H,k=n+8,which='SA',return_eigenvectors=False))
    nz=ev[ev>1e-8]
    return nz[0]
pet=[(i,(i+1)%5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]+[(i,5+i) for i in range(5)]
rng=np.random.default_rng(1)
def rand_cubic(n):
    while True:
        st=list(np.repeat(np.arange(n),3)); rng.shuffle(st)
        e=[(st[2*k],st[2*k+1]) for k in range(len(st)//2)]
        if all(a!=b for a,b in e) and len(set(tuple(sorted(x)) for x in e))==len(e): return e
ring=[(i,(i+1)%12) for i in range(12)]
print('(b) graph, Laplacian gap, quantum ferromagnet gap')
for name,e,n in [('Petersen',pet,10),('ring12',ring,12),('random cubic 12',rand_cubic(12),12),('random cubic 14',rand_cubic(14),14)]:
    print(name, round(lap_gap(e,n),8), round(heis_gap(e,n),8), flush=True)
