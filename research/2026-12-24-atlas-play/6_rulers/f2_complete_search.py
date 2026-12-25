# SCRIPT: f2_complete_search
# F2 coboundary constant search on K_k: two-graphs. N = odd triples, D = min edges in the switching class.
import itertools, numpy as np, time
def setup(k):
    pairs=list(itertools.combinations(range(k),2))
    X=((np.arange(2**(k-1))[:,None]>>np.arange(k-1))&1)
    x=np.concatenate([np.ones((2**(k-1),1)),1-2*X],axis=1).astype(np.float32)
    P=np.stack([x[:,i]*x[:,j] for i,j in pairs],axis=1)
    return pairs,P
def ND(s,k,pairs,P):
    S=np.zeros((k,k),np.float32)
    for (i,j),v in zip(pairs,s): S[i,j]=S[j,i]=v
    tr=np.einsum('ij,jk,ki->',S,S,S)
    N=round((k*(k-1)*(k-2)/6-tr/6)/2)
    D=round((len(pairs)-float((P@s).max()))/2)
    return N,D
