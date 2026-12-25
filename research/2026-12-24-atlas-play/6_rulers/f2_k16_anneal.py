# SCRIPT: f2_k16_anneal
exec(open('../6_rulers/f2_complete_search.py').read())
import numpy as np,time,sys
k=16; pairs,P=setup(k)
ip=np.array(pairs); free=np.where(ip[:,0]>0)[0]; nf=len(free)
def NDb(Sb):
    D=np.rint((120-(P@Sb.T).max(axis=0))/2)
    A=np.zeros((len(Sb),16,16),np.float32); A[:,ip[:,0],ip[:,1]]=Sb; A[:,ip[:,1],ip[:,0]]=Sb
    N=np.rint((560-((A@A)*A).sum(axis=(1,2))/6)/2)
    return N,D
rng=np.random.default_rng(1); best=(99,0,0,None); t0=time.time(); it=0; restarts=0
while time.time()-t0<BUDGET:
    restarts+=1
    S=np.ones(120,np.float32); r=rng.integers(3)
    if r==1 and best[3] is not None:
        S=best[3].copy(); S[rng.choice(free,8,replace=False)]*=-1
    else:
        S[free[rng.random(nf)<rng.uniform(.2,.5)]]=-1
    tabu={}; last=0; mine=99
    for step in range(400):
        flips=[[e] for e in free]+[list(rng.choice(free,2,replace=False)) for _ in range(23)]
        Sb=np.repeat(S[None],len(flips),0)
        for i,fl in enumerate(flips): Sb[i,fl]*=-1
        N,D=NDb(Sb); rr=np.where(D>0,N/np.maximum(D,1),99)+rng.random(len(N))*1e-3
        for i,fl in enumerate(flips):
            if any(tabu.get(int(e),-1)>step for e in fl) and rr[i]>=best[0]-2e-3: rr[i]=1e9
        a=int(np.argmin(rr)); S=Sb[a].copy(); it+=1
        for e in flips[a]: tabu[int(e)]=step+int(rng.integers(6,18))
        val=float(N[a]/D[a])
        if val<mine-1e-9: mine=val; last=step
        if val<best[0]-1e-9:
            best=(val,int(N[a]),int(D[a]),S.copy()); print('t=%.0f new best %d/%d=%.5f excess %.5f'%(time.time()-t0,best[1],best[2],val,val-16/3),flush=True)
        if step-last>60: break
print('restarts',restarts,'steps',it)
np.save('../6_rulers/f2_k16_best.npy',best[3])
