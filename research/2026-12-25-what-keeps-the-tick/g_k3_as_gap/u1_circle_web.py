# SCRIPT: U1-CIRCLE-WEB
# Quantum circle turns on the complete web, k=4 and 5. H = (1/2) sum E_e^2 + (x/(k-2)) sum_triangles (1-cos). Whole-number flow E = sum of triangle numbers.
# Written before the run: x small: tick 3/2 (one triangle of flow). x large: tick sqrt(x k/(k-2)) (small-swing floor k, his star number, all swings equal).
import itertools, numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
def web(k):
    E=list(itertools.combinations(range(k),2)); T=list(itertools.combinations(range(k),3)); d=np.zeros((len(T),len(E)),int)
    for t,(a,b,c) in enumerate(T): d[t,E.index((a,b))]+=1; d[t,E.index((b,c))]+=1; d[t,E.index((a,c))]-=1
    return d
def H(k,x,cut):
    # states: closed flows, found by adding triangles from zero, energy sum E^2/2 <= cut
    d=web(k); st={tuple([0]*d.shape[1]):0}; fr=list(st); r=[];c=[]
    while fr:
        nx=[]
        for s in fr:
            for t in d:
                for g in(1,-1):
                    u=tuple(np.array(s)+g*t)
                    if u not in st and sum(z*z for z in u)/2<=cut: st[u]=len(st); nx.append(u)
        fr=nx
    S=np.array(list(st)); n=len(S); D=(S**2).sum(1)/2+x/(k-2)*len(d)
    for s,i in st.items():
        for t in d:
            u=tuple(np.array(s)+t); j=st.get(u)
            if j is not None: r+=[i,j]; c+=[j,i]
    return sp.csr_matrix((-x/(k-2)/2*np.ones(len(r)),(r,c)),shape=(n,n))+sp.diags(D),n
for k,cuts in((4,(30,45)),(5,(12,16))):
    for x in(0.01,1,2,4,8,16,32):
        o=[]
        for cut in cuts:
            h,n=H(k,x,cut) if x==0.01 else (None,None)
            if h is not None: base=globals().setdefault('B',{}); base[(k,cut)]=(h,n,x)
            h,n,x0=base[(k,cut)]; dg=h.diagonal(); off=h-sp.diags(dg); nt=len(web(k)); h2=off*(x/x0)+sp.diags(dg+(x-x0)/(k-2)*nt)
            e=np.sort(eigsh(h2,k=3,which='SA',return_eigenvectors=False,tol=1e-8)); o.append((e[1]-e[0],n))
        print('k=%d x=%-5s tick %.4f (cut lower) %.4f (cut higher, %d states)   small-swing %.4f'%(k,x,o[0][0],o[1][0],o[1][1],(x*k/(k-2))**.5),flush=True)
