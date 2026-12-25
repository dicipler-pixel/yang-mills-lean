# SCRIPT: q1_ed.py
# Exact levels of spin one-half rooms on a W x L sheet. Doors are half turns (sign triples).
# book=-1: neighbours want to agree through the door (E-, ferro). book=+1: want to be opposite (E+, antiferro).
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, ctypes, sys, time
from scipy.sparse.linalg import LinearOperator, eigsh
D0='../a_quantum_doors/'
import subprocess; subprocess.run(['gcc','-O3','-march=native','-fopenmp','-shared','-fPIC','-o','/tmp/spin_mv.so',D0+'spin_mv.c'],check=True)
lib=ctypes.CDLL('/tmp/spin_mv.so')
P=lambda t:np.ctypeslib.ndpointer(t,flags='C')
lib.mv.argtypes=[ctypes.c_int,ctypes.c_int,P(np.int32),P(np.int32)]+[P(np.float64)]*5
T={'1':(1,1,1),'z':(-1,-1,1),'x':(1,-1,-1),'y':(-1,1,-1)}
def sheet(W,L,sd,ld,openlong=False):
    B=[]
    f=lambda i,j:j*W+i
    for j in range(L):
        for i in range(W):
            if W>1:
                r=T[sd] if i==W-1 else T['1']; B.append((f(i,j),f((i+1)%W,j),r))
            if j<L-1: B.append((f(i,j),f(i,j+1),T['1']))
            elif not openlong: B.append((f(i,j),f(i,0),T[ld]))
    return W*L,B
def tube(L,a,b,ld):   # column = 2x2 torus with short doors a and b; long door ld
    B=[];f=lambda x,y,j:4*j+2*x+y
    for j in range(L):
        for x in range(2):
            for y in range(2):
                B.append((f(x,y,j),f((x+1)%2,y,j),T[a] if x==1 else T['1']))
                B.append((f(x,y,j),f(x,(y+1)%2,j),T[b] if y==1 else T['1']))
                if L>1: B.append((f(x,y,j),f(x,y,(j+1)%L),T[ld] if j==L-1 else T['1']))
    return 4*L,B
def levels(N,B,J=1.,k=6,ks=None,seed=0):
    I=np.array([b[0] for b in B],np.int32);Jj=np.array([b[1] for b in B],np.int32)
    a=np.array([b[2] for b in B],float)*J; a=[np.ascontiguousarray(a[:,m]) for m in range(3)]
    if ks is not None: a=[c*ks for c in a]
    n=1<<N
    def mv(v):
        w=np.empty(n);lib.mv(N,len(B),I,Jj,*a,np.ascontiguousarray(v,dtype=np.float64).ravel(),w);return w
    if n<=1024:
        M=np.array([mv(e) for e in np.eye(n)]);return np.linalg.eigvalsh(M)[:k]
    e=eigsh(LinearOperator((n,n),matvec=mv,dtype=float),k=k,which='SA',ncv=max(3*k,24),tol=1e-8,v0=np.random.default_rng(seed).normal(size=n),return_eigenvectors=False)
    return np.sort(e)
if __name__=='__main__':
    # check: Heisenberg ring of 4, plain, antiferro: levels -2,-1,-1,-1
    print('check ring 4',np.round(levels(*sheet(1,4,'1','1'),k=5),6))
    t0=time.time()
    for book,nm in ((1,'E+ (opposite, antiferro)'),(-1,'E- (agree, ferro)')):
        print('==',nm,' levels above lowest')
        for W in (1,2,3,4):
            for sd,ld in (('1','1'),('1','z'),('z','1'),('z','z'),('z','x')):
                if W==1 and sd!='1': continue
                for L in {1:(4,8,12,16),2:(4,6,8),3:(4,6),4:(3,4)}[W]:
                    e=levels(*sheet(W,L,sd,ld),J=book,k=6)
                    print('W%d short %s long %s L%2d E0/N %.5f'%(W,sd,ld,L,e[0]/(W*L)),np.round(e[1:]-e[0],5),flush=True)
        print('time',time.time()-t0)
