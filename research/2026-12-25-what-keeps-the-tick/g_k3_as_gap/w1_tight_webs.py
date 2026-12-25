# SCRIPT: W1-TIGHT-WEBS
# Webs with a fixed number q of triangles at every door. Points, doors, triangles = cosets in the group made by 1+a*e_i*s
# (3 kinds of generator), cut off at degree c. Elements: sum_d D_d s^d, D_d in F_q^3, s = cyclic shift.
# WHY THE TEST MEANS SOMETHING: if every small neighbourhood has second reading mu, then (triangle misfit)^2 >= q(1-2mu) |A|^2
# for every A at right angles to the gauge directions. Here mu = 1/sqrt q, so for q=5 a floor is forced at EVERY size. q=2,3: no promise.
# Flat meshes: mu = 1/2 exactly, so the promise is exactly zero.
import numpy as np, scipy.sparse as sp, time, itertools
from scipy.sparse.linalg import eigsh
def group(q,c):
    I=np.zeros((1,3*(c+1)),int); I[0,:3]=1
    def rmul(E,i,a): # E*(1+a e_i s): degree d entry row r contributes to degree d+1 row r if r+d = i
        F=E.copy()
        for d in range(c):
            r=(i-d)%3; F[:,3*(d+1)+r]=(F[:,3*(d+1)+r]+a*E[:,3*d+r])%q
        return F
    pw=q**np.arange(3*c)[::-1].astype(object) if q**(3*c)>2**62 else np.array([q**t for t in range(3*c)],dtype=np.int64)
    key=lambda E:E[:,3:]@pw
    seen=key(I); els=I; fr=I
    while len(fr):
        new=np.concatenate([rmul(fr,i,1) for i in range(3)]); kk=key(new); u,ix=np.unique(kk,return_index=True); m=~np.isin(u,seen); fr=new[ix[m]]; els=np.concatenate([els,fr]); seen=np.concatenate([seen,u[m]])
    o=np.argsort(seen); seen=seen[o]; els=els[o]; n=len(els)
    R=[np.searchsorted(seen,key(rmul(els,i,1))) for i in range(3)]
    return n,R
def web(q,c):
    n,R=group(q,c)
    from scipy.sparse.csgraph import connected_components as cc
    co=lambda gens:cc(sp.csr_matrix((np.ones(n*len(gens)),(np.tile(np.arange(n),len(gens)),np.concatenate([R[g] for g in gens]))),shape=(n,n)),directed=False)
    V=[co([(i+1)%3,(i+2)%3]) for i in range(3)]  # point of type i: forget i
    E=[co([i]) for i in range(3)]               # door of type i joins point types i+1,i+2
    nv=[v[0] for v in V]; ne=[e[0] for e in E]; ov=np.cumsum([0]+nv); oe=np.cumsum([0]+ne)
    # triangle orientation 0->1->2->0 ; door i oriented i+1 -> i+2
    d1=sp.csr_matrix((np.ones(3*n),(np.tile(np.arange(n),3),np.concatenate([oe[i]+E[i][1] for i in range(3)]))),shape=(n,oe[3]))
    r=[];cl=[];s=[]
    for i in range(3):
        f=np.unique(E[i][1],return_index=True)[1]
        for t,sg in(((i+1)%3,-1),((i+2)%3,1)): r.append(oe[i]+np.arange(ne[i])); cl.append(ov[t]+V[t][1][f]); s.append(sg*np.ones(ne[i]))
    d0=sp.csr_matrix((np.concatenate(s),(np.concatenate(r),np.concatenate(cl))),shape=(oe[3],ov[3]))
    return d0,d1
def flat(L,dim):
    # shortest vectors of the triangular lattice / fcc / D4, periodic box
    import collections
    if dim==2: B=[(1,0),(0,1),(1,-1)]; vec=B+[tuple(-x for x in b) for b in B]
    else:
        # A3 (fcc) in a basis: roots of A3
        p=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(0,1,1),(1,1,1)]; vec=p+[tuple(-x for x in b) for b in p]
    vs=set(vec); D=len(vec[0]); pts=list(itertools.product(range(L),repeat=D)); ix={p:i for i,p in enumerate(pts)}
    ed={}; r=[];c=[];s=[]
    pos=[v for v in vec if v>tuple([0]*D)]
    add=lambda p,v:tuple((a+b)%L for a,b in zip(p,v))
    for p in pts:
        for v in pos: ed[(ix[p],v)]=len(ed)
    for (a,v),e in ed.items(): r+=[e,e]; c+=[a,ix[add(pts[a],v)]]; s+=[-1,1]
    d0=sp.csr_matrix((s,(r,c)),shape=(len(ed),len(pts)),dtype=float)
    r=[];c=[];s=[];n=0
    for p in pts:
        for v in pos:
            for w in pos:
                x=tuple(a+b for a,b in zip(v,w))
                if v<w and x in vs or False:
                    pass
        for v in pos:
            for w in pos:
                x=tuple(a+b for a,b in zip(v,w))
                if x in vs: # p -> p+v -> p+x -> p   (both orders appear as v,w and w,v: two triangles)
                    r+=[n]*3; c+=[ed[(ix[p],v)],ed[(ix[add(p,v)],w)],ed[(ix[p],x)]]; s+=[1,1,-1]; n+=1
    return d0,sp.csr_matrix((s,(r,c)),shape=(n,len(ed)),dtype=float)
def tick2(d0,d1,m=6):
    q=d1.shape[0]*3/d1.shape[1]; assert abs(d1@d0).max()<1e-9
    U=(d1.T@d1).tocsr(); Dn=(d0@d0.T).tocsr(); c=1.0; H=U+c*Dn
    if H.shape[0]<1500: w,v=np.linalg.eigh(H.toarray()); 
    else: w,v=eigsh(H,k=m,which='SA',ncv=60,tol=1e-6)
    o=np.argsort(w); w=w[o]; v=v[:,o]
    up=np.array([np.linalg.norm(d1@v[:,i])**2 for i in range(min(len(w),400))]); dn=np.array([np.linalg.norm(d0.T@v[:,i])**2 for i in range(len(up))])
    zero=int((w<1e-7).sum()); cu=[u for u,x in zip(up,w) if u>1e-7 and u>0.5*x]
    return q,zero,(min(cu) if cu else float('nan')),w[:4]
