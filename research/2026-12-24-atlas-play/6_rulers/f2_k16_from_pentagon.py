# SCRIPT: f2_k16_from_pentagon
# Plateau walk near the pentagon blow-up and fresh starts from blow-ups; objective = surplus of star gauges, 3N-16D.
exec(open('../6_rulers/f2_complete_search.py').read())
import numpy as np,time,itertools
k=16; pairs,P=setup(k); ip=np.array(pairs); free=np.where(ip[:,0]>0)[0]
def NDb(Sb):
    D=np.rint((120-(P@Sb.T).max(axis=0))/2)
    A=np.zeros((len(Sb),16,16),np.float32); A[:,ip[:,0],ip[:,1]]=Sb; A[:,ip[:,1],ip[:,0]]=Sb
    return np.rint((560-((A@A)*A).sum(axis=(1,2))/6)/2), D
E={(1,2),(1,4),(2,3)}
def blow(sz):
    cl=sum([[i]*s for i,s in enumerate(sz)],[])
    S=np.array([-1 if tuple(sorted((cl[a],cl[b]))) in E else 1 for a,b in pairs],np.float32)
    x=np.array([S[pairs.index((0,v))] if v else 1 for v in range(16)],np.float32)
    return S*x[ip[:,0]]*x[ip[:,1]]
rng=np.random.default_rng(7); best=(27/5,162,30); t0=time.time(); it=0; hit=[]; seen=set()
starts=[(2,3,3,4,4),(3,3,3,3,4),(2,3,4,3,4),(1,3,3,4,5),(3,3,4,3,3)]
while time.time()-t0<BUDGET:
    S=blow(starts[rng.integers(len(starts))])
    S[rng.choice(free,int(rng.integers(1,9)),replace=False)]*=-1
    tabu={}
    for step in range(150):
        flips=[[e] for e in free]+[list(rng.choice(free,2,replace=False)) for _ in range(151)]
        Sb=np.repeat(S[None],len(flips),0)
        for i,fl in enumerate(flips): Sb[i,fl]*=-1
        N,D=NDb(Sb); obj=np.where(D>=24,(3*N-16*D)/(3*np.maximum(D,1)),99)+rng.random(len(N))*2e-3
        for i,fl in enumerate(flips):
            if any(tabu.get(int(e),-1)>step for e in fl) and N[i]/max(D[i],1)>=best[0]-1e-9: obj[i]=1e9
        a=int(np.argmin(obj)); S=Sb[a].copy(); it+=1
        for e in flips[a]: tabu[int(e)]=step+int(rng.integers(8,22))
        v=float(N[a]/D[a])
        if v<best[0]-1e-9:
            best=(v,int(N[a]),int(D[a])); print('NEW best',best,flush=True); np.save('../6_rulers/f2_k16_best.npy',S)
        if abs(v-27/5)<1e-9: seen.add((int(N[a]),int(D[a])))
print('steps',it,'best',best,'(N,D) pairs reaching 27/5:',seen)
