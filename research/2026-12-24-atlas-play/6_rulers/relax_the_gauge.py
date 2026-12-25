# SCRIPT: relax_the_gauge
# Same F2 (+-1) connection on K_k; let the gauge take values on a sphere (phase) instead of +-1.
# D_phase = min over unit vectors v_i of sum_{i<j} |v_i - S_ij v_j|^2 / 4.  h_phase = min N / D_phase.
import itertools, numpy as np
def Dphase(S,dim,tries=6,it=600,seed=0):
    k=len(S); rng=np.random.default_rng(seed); best=1e9
    for t in range(tries):
        V=rng.normal(size=(k,dim)); V/=np.linalg.norm(V,axis=1)[:,None]
        for n in range(it):
            for i in range(k):
                g=S[i]@V; nn=np.linalg.norm(g)
                if nn>1e-12: V[i]=g/nn
        val=(k*(k-1)/2-0.5*np.sum(S*(V@V.T)))/2
        best=min(best,val)
    return best
def classes(k):
    mp=list(itertools.combinations(range(k),2)); free=[e for e in mp if e[0]>0]
    perms=list(itertools.permutations(range(k))); seen=set()
    for bits in range(2**len(free)):
        E={e:0 for e in mp}
        for i,e in enumerate(free): E[e]=(bits>>i)&1
        T=frozenset(t for t in itertools.combinations(range(k),3) if (E[t[0],t[1]]+E[t[0],t[2]]+E[t[1],t[2]])&1)
        if T in seen or not T: continue
        for p in perms: seen.add(frozenset(tuple(sorted(p[v] for v in t)) for t in T))
        S=np.zeros((k,k))
        for (a,b),v in E.items(): S[a,b]=S[b,a]=1-2*v
        yield S,len(T),E
def Dsign(S):
    k=len(S)
    M=max(np.array((1,)+x)@S@np.array((1,)+x) for x in itertools.product((1,-1),repeat=k-1))/2
    return (k*(k-1)/2-M)/2
for k in range(3,8):
    res=[]
    for S,N,E in classes(k):
        d1=Dsign(S); ds=[Dphase(S,dim,tries=4,it=200) for dim in (2,3,k)]
        res.append((N/d1,N/ds[0],N/ds[1],N/ds[2],N,d1,ds,[e for e in E if E[e]]))
    print('k=%d classes %d k/3=%.4f'%(k,len(res),k/3))
    for col,name in enumerate(['flip +-1','phase circle','sphere 3d','any dim']):
        r=min(res,key=lambda z:z[col])
        d=r[5] if col==0 else r[6][col-1]
        print('   %-13s h=%.5f  N=%d D=%.5f negative edges=%s'%(name,r[col],r[4],d,r[7]))
