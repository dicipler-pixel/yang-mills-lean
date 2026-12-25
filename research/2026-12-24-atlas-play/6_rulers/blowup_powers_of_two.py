# SCRIPT: blowup_powers_of_two
# Exact N and D for a blow-up of a small +-1 seed, any k. D uses cluster sums s_c in {-q_c, -q_c+2, ..., q_c}:
# max x^T S x / 2 = (sum_c s_c^2 - k)/2 + sum_{c<d} sig_cd s_c s_d   (intra-cluster entries are +1).
import itertools, numpy as np
from fractions import Fraction
def seed(m,neg):
    sig=np.ones((m,m),int)
    for a,b in neg: sig[a,b]=sig[b,a]=-1
    np.fill_diagonal(sig,1); return sig
C5=seed(5,[(1,2),(1,4),(2,3)])
def ND(sig,q,window=None):
    m=len(q); k=sum(q)
    N=sum(q[a]*q[b]*q[c] for a,b,c in itertools.combinations(range(m),3) if sig[a,b]*sig[b,c]*sig[a,c]<0)
    # extreme values suffice for all but one coordinate (convex in each s_c): s_c = +-q_c
    best=None
    for x in itertools.product((1,-1),repeat=m-1):
        s=np.array((1,)+x)*np.array(q)
        v=(int((s*sig*s[:,None].T if False else np.outer(s,s)*sig).sum())-k)//2
        best=v if best is None else max(best,v)
    D=(k*(k-1)//2-best)//2
    return N,D
