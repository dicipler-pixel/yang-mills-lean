# SCRIPT: 09_ARE_NESTED_CLOCKS_THE_ONLY_TWINS
# Every +- word up to N = 18. Size as a polynomial in the step and the seam angle, read at random points modulo three primes
# (card B106 trick: one differing residue proves the sizes differ; equal residues only suggest they agree for every t and k).
# Compare with the classes made by: reverse the inner word of any factorisation u o v, flip every sign.
import numpy as np, random
random.seed(5); primes=[2147483629,2147483587,2147483579]
def sizes(N):
    W=((np.arange(2**N,dtype=np.int64)[:,None]>>np.arange(N-1,-1,-1))&1).astype(np.int8)*-2+1
    key=[]
    for p in primes:
        x=random.randrange(2,p); r=random.randrange(2,p); ri=pow(r,-1,p); vals=[]
        for (g,gi) in ((r,ri),(ri,r)):
            a=np.ones(2**N,dtype=np.uint64); b=np.zeros(2**N,dtype=np.uint64); P=np.uint64(p)
            for j in range(N):
                sg=np.where(W[:,j]>0,x,p-x).astype(np.uint64)
                a,b=(a+b*sg%P)%P,(a*sg%P+b)%P
                if j<N-1: a,b=a*np.uint64(g)%P,b*np.uint64(gi)%P
            vals.append(a)
        key.append(vals[0]*vals[1]%P)
    return W,np.stack(key,1)
def nested(W,N):
    n=len(W); pw=1<<np.arange(N-1,-1,-1); idx=lambda X:((X<0)@pw)
    par=np.arange(n)
    maps=[(np.arange(n),idx(-W))]
    for m in range(1,N+1):
        if N%m: continue
        L=N//m; X=W.reshape(n,m,L); u=X[:,:,:1]*X[:,:1,:1]; ok=np.all(X*u==X[:,:1,:],axis=(1,2)); i=np.where(ok)[0]
        maps.append((i,idx(X[i][:,:,::-1].reshape(len(i),N))))
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    r=np.concatenate([a for a,_ in maps]); c=np.concatenate([b for _,b in maps])
    return connected_components(coo_matrix((np.ones(len(r)),(r,c)),shape=(n,n)),directed=False)
for N in range(2,19):
    W,K=sizes(N); _,lab=np.unique(K,axis=0,return_inverse=True); lab=lab.ravel(); ns=lab.max()+1; nc,cl=nested(W,N)
    joint=len(np.unique(np.stack([lab,cl],1),axis=0)); rev=sum(1 for _ in [0]) 
    print('N=%2d words %6d  different sizes %6d  nested-clock classes %6d  %s'%(N,2**N,ns,nc,'same partition' if joint==ns==nc else 'EXTRA TWINS: %d'%(nc-ns)))
