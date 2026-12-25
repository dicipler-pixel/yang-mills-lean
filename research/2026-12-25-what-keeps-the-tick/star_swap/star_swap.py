# SCRIPT: STAR_SWAP

import numpy as np, itertools, math, random
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
rng=np.random.default_rng(1)
print("== B. grids with wrap: lowest level of the swapping half")
def grid(L,d,signf):
    idx=np.arange(L**d).reshape((L,)*d); R=[];C=[];V=[]
    co=np.indices((L,)*d)
    for a in range(d):
        nb=np.roll(idx,-1,axis=a); s=signf(a,co,L)*np.ones(idx.shape)
        R+=[idx.ravel(),nb.ravel()];C+=[nb.ravel(),idx.ravel()];V+=[-s.ravel(),-s.ravel()]
    A=coo_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),shape=(L**d,)*2).tocsr()
    A.setdiag(2*d); return A
def low(A):
    if A.shape[0]<=1500: return np.linalg.eigvalsh(A.toarray())[0]
    return eigsh(A,k=1,sigma=-0.05,return_eigenvectors=False)[0]
none=lambda a,c,L:1
seam=lambda a,c,L: np.where(c[a]==L-1,-1,1) if a==0 else 1
every=lambda a,c,L: (-1.0)**(sum(c[:a]) if a>0 else 0*c[0])
def rnd(p): return lambda a,c,L: np.where(rng.random(c[0].shape)<p,-1,1)
for d,Ls in ((1,(8,16,32,64,128)),(2,(8,16,32,64)),(3,(4,8,12,16))):
    for nm,f in (("no star",none),("one seam",seam),("star every square",every),("random half of links",rnd(.5)),("random 10% of links",rnd(.1))):
        if d==1 and nm=="star every square": continue
        rep=5 if "random" in nm else 1
        print(d,nm,[round(float(np.mean([low(grid(L,d,f)) for _ in range(rep)])),4) for L in Ls])
print("closed form 4-2sqrt2",4-2*2**.5,"6-2sqrt3",6-2*3**.5)

print("== C. does the swings' own rest energy choose the star? sum of sqrt(level)/2 per room")
for d,L in ((2,24),(3,10)):
    e=[np.sqrt(np.clip(np.linalg.eigvalsh(grid(L,d,f).toarray()),0,None)).mean()/2 for f in (none,every)]
    print(d,"no star",round(e[0],5),"star every square",round(e[1],5),"star costs",round(e[1]-e[0],5))

print("== D. can an SU(2) door carry the star to a swing?")
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1]).astype(complex)
S=[sx,sy,sz]
ad=lambda U:np.array([[.5*np.trace(a@U@b@U.conj().T).real for b in S] for a in S])
U,V=1j*sx,1j*sz
W=U@V@U.conj().T@V.conj().T
print("around the square, half-spin sees",np.round(W,3).tolist(),"swing sees",np.round(ad(W),3).tolist())

print("== E. doubling tower, 6 neighbours each, start 6+6; floor 6-2sqrt5 =",6-2*5**.5)
def biadj_top(M):
    if M.shape[0]<=800: return np.linalg.norm(M,2)
    from scipy.sparse.linalg import svds
    return svds(coo_matrix(M).tocsr().astype(float),k=1,return_singular_vectors=False)[0]
B=np.ones((6,6)); second=0.
for step in range(8):
    n=len(B); best=(9,None); tries=400 if n<100 else 60 if n<400 else 15
    for _ in range(tries):
        s=np.where(rng.random(B.shape)<.5,-1,1)*B; t=biadj_top(s)
        if t<best[0]: best=(t,s)
    # downhill flips
    t,s=best; fl=600 if n<100 else 150 if n<400 else 0
    ij=np.argwhere(B)
    for _ in range(fl):
        a,b=ij[rng.integers(len(ij))]; s[a,b]*=-1; u=biadj_top(s)
        if u<=t:t=u
        else:s[a,b]*=-1
    second=max(second,t); P=(s>0)*1.;N=(s<0)*1.
    # control: one star only
    c=B.copy();i=ij[0];c[i[0],i[1]]*=-1
    B=np.block([[P,N],[N,P]]); 
    print("rooms",2*len(B),"new-half tick",round(6-t,4),"whole tick so far",round(6-second,4),"| one star only",round(6-biadj_top(c),4),"nbrs",set(B.sum(0)))

