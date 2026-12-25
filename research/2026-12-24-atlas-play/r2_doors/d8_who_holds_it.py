# SCRIPT: d8_who_holds_it.py
# 7_shapes puts the corners over a sphere by hand. Let the corners go: does the kept price stay without doors?
exec(open('../r2_doors/d0_engine.py').read())
f=(1+5**.5)/2
def ico(lev):
    V=np.array([[0,s,t*f] for s in(1,-1) for t in(1,-1)]);V=np.concatenate([V,V[:,[1,2,0]],V[:,[2,0,1]]]);V/=np.linalg.norm(V[0])
    T=np.array([(a,b,c) for a in range(12) for b in range(a+1,12) for c in range(b+1,12) if min(V[a]@V[b],V[b]@V[c],V[a]@V[c])>.4])
    for _ in range(lev):
        E=np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1);u,inv=np.unique(E,axis=0,return_inverse=True);inv=inv.ravel()
        m=V[u].sum(1);m/=np.linalg.norm(m,axis=1)[:,None];n0=len(V);V=np.concatenate([V,m]);k=len(T);a,b,c=inv[:k]+n0,inv[k:2*k]+n0,inv[2*k:]+n0
        T=np.concatenate([np.stack(q,1) for q in((T[:,0],a,c),(T[:,1],b,a),(T[:,2],c,b),(a,b,c))])
    E=np.unique(np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1),axis=0);return V,E
rng=np.random.default_rng(0)
for lev in(1,2,3):
    V,E=ico(lev);g=(len(V),E[:,0],E[:,1],np.tile(I3,(len(E),1,1)))
    E0=.5*V.ravel()@(K_of(g)@V.ravel());h=np.sort(np.linalg.eigvalsh(hessian(g,V).toarray()))[:7]
    n=V+1e-3*rng.normal(size=V.shape);e,v,_=relax(g,n)
    print('corners',len(V),'placed by hand E/(4 pi sqrt3) %.5f'%(E0/4/np.pi/3**.5),'let go: E %.3e'%e,'softest squared ticks',np.round(h,5),flush=True)
