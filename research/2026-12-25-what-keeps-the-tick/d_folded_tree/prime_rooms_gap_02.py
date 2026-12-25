# SCRIPT: PRIME_ROOMS_GAP_02
# Slowest tick (spectral gap = degree - second eigenvalue) of graphs with a FIXED number of doors a room,
# as the number of rooms grows. Rooms are built by number trees.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys
def isprime(p): return p>1 and all(p%d for d in range(2,int(p**.5)+1))
def top2(rows, cols, n, deg):
    A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(n,n))
    A = (A + A.T)/2.0 + deg*sp.identity(n)   # shift so the bottom end cannot compete
    v = sla.eigsh(A, k=2, which='LA', return_eigenvectors=False, tol=1e-10, ncv=40, maxiter=200000)
    v = np.sort(v)[::-1]-deg
    return deg - v[1]
def selberg(p):
    n=p+1; X=np.arange(n)
    plus=np.where(X<p,(X+1)%p,p); minus=np.where(X<p,(X-1)%p,p)
    inv=np.array([p if v==0 else (-pow(v,p-2,p))%p for v in range(p)]+[0])
    return top2(np.concatenate([X,X,X]), np.concatenate([plus,minus,inv]), n, 3)
def affine2(p):
    x=np.arange(p); h=pow(2,p-2,p)
    return top2(np.concatenate([x]*4), np.concatenate([(x+1)%p,(x-1)%p,(2*x)%p,(h*x)%p]), p, 4)
def lps(p, q=5):
    # Lubotzky-Phillips-Sarnak: quaternions of norm q, a odd >0, b,c,d even; acting on PSL(2,p) or PGL(2,p)
    i = next(t for t in range(p) if (t*t+1)%p==0)
    gens=[]
    r=int(q**.5)+1
    for a in range(1,r+1,2):
        for b in range(-2*(r//2),r+1,2):
            for c in range(-2*(r//2),r+1,2):
                for d in range(-2*(r//2),r+1,2):
                    if a*a+b*b+c*c+d*d==q: gens.append(np.array([[a+b*i, c+d*i],[-c+d*i, a-b*i]])%p)
    # enumerate group generated, matrices up to scalar: normalise
    def norm(M):
        M=M%p
        # scale so first nonzero entry is 1
        f = M[0,0] if M[0,0]%p else M[0,1]
        fi=pow(int(f),p-2,p)
        return tuple(((M*fi)%p).flatten())
    start=norm(np.eye(2,dtype=np.int64))
    idx={start:0}; order=[start]; edges_r=[]; edges_c=[]
    k=0
    while k<len(order):
        M=np.array(order[k],dtype=np.int64).reshape(2,2)
        for g in gens:
            N=norm(M@g)
            if N not in idx: idx[N]=len(order); order.append(N)
            edges_r.append(k); edges_c.append(idx[N])
        k+=1
    n=len(order); deg=len(gens)
    g=top2(np.array(edges_r),np.array(edges_c),n,deg)
    # bipartite case: second-from-top still ok; report also Ramanujan ratio
    return n, deg, g
which=sys.argv[1] if len(sys.argv)>1 else ""
if which=='sel':
    for p in [101,211,401,809,1601,3203,6421,12809,25601,51203,102407]:
        while not isprime(p): p+=1
        print('selberg', p, round(selberg(p),6), flush=True)
if which=='aff':
    for p in [101,401,1601,6421,25601,102407]:
        while not isprime(p): p+=1
        print('affine2x', p, round(affine2(p),6), flush=True)
if which=='lps':
    for p in [13,17,29,37,41,53,61]:
        n,deg,g=lps(p)
        print('LPS q=5', p, 'rooms',n,'doors',deg,'gap',round(g,6),'Ramanujan floor',round(deg-2*5**.5,6), flush=True)
