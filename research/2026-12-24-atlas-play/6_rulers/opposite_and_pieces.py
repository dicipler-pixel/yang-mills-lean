# SCRIPT: opposite_and_pieces
# The K16 witness: its opposite (all signs flipped) and every restriction to fewer points.
import itertools, numpy as np
from fractions import Fraction
L=open('../6_rulers/f2_k16_witness.txt').read().split('negative edges:')[1].split()
neg={tuple(map(int,e.split('-'))) for e in L}
def ND(pts,flip=0):
    k=len(pts); P=list(itertools.combinations(range(k),2))
    a=np.array([(int((pts[i],pts[j]) in neg))^flip for i,j in P])
    g=np.arange(2**(k-1))<<1
    cost=sum((a[t]^((g>>i)&1)^((g>>j)&1)) for t,(i,j) in enumerate(P))
    N=sum((a[P.index((x,y))]+a[P.index((x,z))]+a[P.index((y,z))])%2 for x,y,z in itertools.combinations(range(k),3))
    return int(N),int(cost.min()),int(cost.max())
N,D,Dmax=ND(list(range(16))); Nb,Db,_=ND(list(range(16)),1)
print('witness N=%d D=%d Dmax=%d | opposite N=%d D=%d ratio=%s | N+Nbar=%d=C(16,3), Dmax+Dbar=%d=C(16,2)'%(N,D,Dmax,Nb,Db,Fraction(Nb,Db),N+Nb,Dmax+Db))
for drop in (1,2,3,4):
    best=None
    for rem in itertools.combinations(range(16),drop):
        pts=[x for x in range(16) if x not in rem]; n,d,_=ND(pts); r=Fraction(n,d)
        if best is None or r<best[0]: best=(r,n,d)
    k=16-drop; print('restrict to %d points: best %d/%d, excess over k/3 = %s'%(k,best[1],best[2],best[0]-Fraction(k,3)))
print('two copies of the witness (k=32): ratio %s excess %s'%(2*Fraction(204,38),2*Fraction(204,38)-Fraction(32,3)))
