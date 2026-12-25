# SCRIPT: f2_blowup_k16
# Blow up a small two-graph into clusters of unequal size summing to k, then compute exact N and D.
exec(open('../6_rulers/f2_complete_search.py').read())
import numpy as np, itertools, time
k=16; pairs,P=setup(k); ip=np.array(pairs)
def evalS(Sb):
    D=np.rint((120-(P@Sb.T).max(axis=0))/2)
    A=np.zeros((len(Sb),16,16),np.float32); A[:,ip[:,0],ip[:,1]]=Sb; A[:,ip[:,1],ip[:,0]]=Sb
    return np.rint((560-((A@A)*A).sum(axis=(1,2))/6)/2), D
t0=time.time(); best=(99,)
for m in (3,4,5,6,7):
    mp=list(itertools.combinations(range(m),2))
    # two-graph iso classes on m points, by their odd-triple sets
    reps={}
    perms=list(itertools.permutations(range(m)))
    seen=set()
    free=[(a,b) for a,b in mp if a>0]
    for bits in range(2**len(free)):
        E={e:0 for e in mp}
        for i,e in enumerate(free): E[e]=(bits>>i)&1
        T=frozenset(t for t in itertools.combinations(range(m),3) if (E[t[0],t[1]]+E[t[0],t[2]]+E[t[1],t[2]])&1)
        if T in seen or not T: continue
        for p in perms: seen.add(frozenset(tuple(sorted(p[v] for v in t)) for t in T))
        reps[bits]=E
    comps=[c for c in itertools.combinations(range(1,k),m-1)]
    sizes=[tuple(b-a for a,b in zip((0,)+c,c+(k,))) for c in comps]
    cache=set()
    batch=[]; meta=[]
    def flush():
        global best
        if not batch: return
        N,D=evalS(np.array(batch,np.float32)); r=np.where(D>0,N/np.maximum(D,1),99); a=int(np.argmin(r))
        if r[a]<best[0]-1e-9:
            best=(float(r[a]),int(N[a]),int(D[a]),meta[a]); print('new best %d/%d=%.5f m=%d sizes=%s seed_edges=%s'%(best[1],best[2],best[0],meta[a][0],meta[a][1],meta[a][2]),flush=True)
        batch.clear(); meta.clear()
    for bits,E in reps.items():
        if time.time()-t0>85: break
        for sz in sizes:
            cl=sum([[i]*s for i,s in enumerate(sz)],[])
            S=[1 if cl[a]==cl[b] or not E[tuple(sorted((cl[a],cl[b])))] else -1 for a,b in pairs]
            key=bytes(np.array(S,np.int8))
            if key in cache: continue
            cache.add(key); batch.append(S); meta.append((m,sz,[e for e in E if E[e]]))
            if len(batch)==256: flush()
        flush()
    print('m=',m,'classes',len(reps),'done at %.0fs best %.5f'%(time.time()-t0,best[0]),flush=True)
