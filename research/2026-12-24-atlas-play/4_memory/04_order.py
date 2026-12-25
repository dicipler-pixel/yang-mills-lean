# SCRIPT: 04_ORDER_A_COUNT_FORGETS
# N equal steps +t or -t (one hidden bit each), a background angle k between neighbours.
# Count = number of pluses. Which orders give the same size |Gamma|? Known pair: a word and its reverse.
# WHY: distinct values of |M22| at a generic (t,k) count the classes the size can tell apart; compare with
# the number of words up to reversal. Any shortage is a size-twin that is not a mirror.
import numpy as np
from itertools import product
def classes(N,t,k,tol=1e-9,show=False):
    c,s=np.cosh(t/2),np.sinh(t/2); r=np.exp(1j*k/2)
    W=np.array(list(product([1,-1],repeat=N)),dtype=np.int8)
    a=np.full(len(W),1+0j); b=np.zeros(len(W),complex)
    for j in range(N):
        sg=W[:,j]*s
        a,b = a*c+b*sg, a*sg+b*c
        if j<N-1: a,b=a*r,b/r
    size=2*np.arcsinh(np.abs(b)); ph=np.angle(b/np.conj(a))
    o=np.argsort(size); ss=size[o]; g=np.r_[0,np.cumsum(np.diff(ss)>tol*max(1,ss.max()))]; lab=np.empty(len(W),int); lab[o]=g
    return W,size,ph,lab
def canon(w):
    w=tuple(int(x) for x in w); n=tuple(-x for x in w); return min(w,w[::-1],n,n[::-1])
for k in (0.0,np.pi/2,2*np.pi/3,1.0):
    print('background angle',round(k,4))
    for N in range(2,15):
        W,size,ph,lab=classes(N,0.7,k); nc=lab.max()+1; exp=len({canon(w) for w in W}) if N<=14 else None
        print('  N=%2d words=%6d sizes=%6d words up to reversal and flip=%6d  shortage=%d'%(N,len(W),nc,exp,exp-nc))
print('--- generic: look at the twins that are not mirrors, test them at other t,k')
for N in range(2,13):
    W,size,ph,lab=classes(N,0.7,1.0); d={}
    for w,l in zip(W,lab): d.setdefault(l,set()).add(canon(w))
    tw=[v for v in d.values() if len(v)>1]; keep=[]
    for v in tw:
        ok=True
        for (t2,k2) in ((1.3,0.37),(0.4,2.2)):
            W2,s2,_,_=classes(N,t2,k2); idx={tuple(int(x) for x in w):i for i,w in enumerate(W2)}
            vals=[s2[idx[c]] for c in v]; ok&=(max(vals)-min(vals)<1e-9)
        if ok: keep.append(v)
    if tw: print('N',N,'twins',len(tw),'twins that hold at every t,k tested',len(keep)); [print('   ',[''.join('+' if x>0 else '-' for x in c) for c in v]) for v in keep[:6]]
