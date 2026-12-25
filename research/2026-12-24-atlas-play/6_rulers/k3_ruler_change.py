# SCRIPT: k3_ruler_change
# Coboundary constant of K_k for a finite group, with any conjugation-invariant cost f.
# N_f = sum over triangles f(holonomy); D_f = min over gauges of sum over edges f(gauged edge).
# Gauge-fixes the star at vertex 0 to the identity (every class then appears).
import itertools, numpy as np
def group(gens_elems):
    E=list(gens_elems); idx={g:i for i,g in enumerate(E)}; n=len(E)
    mul=np.array([[idx[tuple(a[b[x]] for x in range(len(a)))] for b in E] for a in E])
    inv=np.array([idx[tuple(np.argsort(a))] for a in E])
    moved=np.array([sum(a[i]!=i for i in range(len(a))) for a in E])
    return E,mul,inv,moved,idx
def run(E,mul,inv,f,k):
    n=len(E); e=idx0=E.index(tuple(range(len(E[0]))))
    edges=[(u,v) for u in range(k) for v in range(u+1,k)]
    free=[ed for ed in edges if ed[0]!=0]
    m=len(free); A=np.array(list(itertools.product(range(n),repeat=m)),dtype=np.int16)
    col={ed:A[:,i] for i,ed in enumerate(free)}
    for v in range(1,k): col[(0,v)]=np.full(len(A),e,dtype=np.int16)
    N=sum(f[mul[mul[col[(u,v)],col[(v,w)]],inv[col[(u,w)]]]] for u,v,w in itertools.combinations(range(k),3))
    Dm=None
    for b in itertools.product(range(n),repeat=k-1):
        g=(e,)+b   # one constant right factor fixed
        c=sum(f[mul[mul[inv[g[u]],col[(u,v)]],g[v]]] for u,v in edges)
        Dm=c if Dm is None else np.minimum(Dm,c)
    return N,Dm,A,free
