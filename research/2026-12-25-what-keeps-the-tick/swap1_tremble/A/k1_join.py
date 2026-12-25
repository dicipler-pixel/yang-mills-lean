# SCRIPT: k1_join
# lean = common one-direction swing of all rooms (L=1,k=0); turn = L=2,k=0. S0 = V<X^2>/... at equal time: grows with V if rooms lean together
import numpy as np, ctypes, sys, time
C=ctypes.CDLL('./k1_join.so'); D=ctypes.POINTER(ctypes.c_double); I=ctypes.POINTER(ctypes.c_int)
C.run.argtypes=[ctypes.c_int]*2+[I]*3+[ctypes.c_int]+[ctypes.c_double]*3+[ctypes.c_int]*4+[D,D]
def nb(L,d):
    V=L**d; r=[]
    for i in range(V):
        x=[(i//L**a)%L for a in range(d)]; r.append([i+(((x[a]+s)%L)-x[a])*L**a for a in range(d) for s in (1,-1)])
    return r
def model(kind,L,d):
    n=nb(L,d); V=L**d; pad=lambda r:(r+[-1]*6)[:6]; tr=[[-1]*6 for _ in range(V)]
    if kind=='rooms': X=[pad(r) for r in n]; J=X; Vm=V
    if kind=='blocks': X=[pad([i+V]) for i in range(V)]+[pad([i]) for i in range(V)]; J=[pad(r) for r in n]+[pad([q+V for q in r]) for r in n]; tr=tr+tr; Vm=V
    if kind=='triple':
        X=[pad(r) for r in n]; J=X; Vm=V; tr=[[] for _ in range(V)]
        for i in range(V):
            a=n[i][0]; b=n[i][2] if d>1 else n[a][0]
            tr[i]=[a,b]+tr[i]; tr[a]+= [b,i]; tr[b]+=[i,a]
        assert all(len(t)==6 for t in tr)
    return Vm,[np.array(q,dtype=np.int32) for q in (X,J,tr)]
def go(kind,L,d,c,t3,nt,e,per,ts,st,nb_=16,th=1500,seed=1):
    t0=time.time(); Vm,A=model(kind,L,d); V=len(A[0]); o=np.zeros((nb_,3,nt)); s=np.zeros((nb_,2))
    C.run(V,Vm,*[a.ctypes.data_as(I) for a in A],nt,e,c,t3,th,nb_,per,seed,o.ctypes.data_as(D),s.ctypes.data_as(D))
    def ana(ix):
        m=o[ix].mean(0); r=s[ix,0].mean(); f=lambda q,t: np.arccosh(max(1,(q[t-st]+q[t+st])/(2*q[t])))/(e*st)
        return np.array([f(m[0],t) for t in ts]+[f(m[1],t) for t in ts]+[m[0][0]/r,m[1][0]/r**2,r])
    f=ana(np.arange(nb_)); J=np.array([ana(np.delete(np.arange(nb_),i)) for i in range(nb_)]); er=np.sqrt((nb_-1)*J.var(0)); k=len(ts)
    q=lambda a,b:' '.join(f'{f[i]:.3f}({er[i]:.3f})' for i in range(a,b))
    print(f'{kind} L={L} d={d} c={c} t3={t3} step{e}: lean {q(0,k)} | turn {q(k,2*k)} | S0lean,S0turn,size {q(2*k,2*k+3)}  {time.time()-t0:.0f}s',flush=True)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='check':
        go('blocks',1,1,0,0,64,.05,40000,(8,12),4); go('triple',8,1,0,0,80,.05,3000,(8,12),4)
    if m=='triple':
        for t in (1.,2.):
            for L in (6,12,24): go('triple',L,1,0,t,80,.05,24000//L,(8,12,16),4)
            for L in (4,8,12): go('triple',L,2,0,t,64,.05,24000//L**2,(6,10,14),4)
    if m=='blocks':
        for c in (.3,1.,4.):
            for L in (3,6,12): go('blocks',L,2,c,0,96,.04,14000//L**2,(8,16,24),8)
    if m=='rooms':
        for c in (.3,1.,4.):
            for L in (3,6,12): go('rooms',L,2,c,0,96,.04,14000//L**2,(8,16,24),8)
