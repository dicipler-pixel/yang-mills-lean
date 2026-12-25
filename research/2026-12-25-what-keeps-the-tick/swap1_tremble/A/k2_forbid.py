# SCRIPT: k2_forbid. as s5_doors, crossing between resting places forbidden (mode 1: slice mean loop > 0; mode 2: every loop > 0)
# full quantum sheet of SU(2) doors, coupling held fixed, sheet side L grows. flux = states odd under a centre flip round the sheet; even = all others
import numpy as np, ctypes, sys, time
from scipy.linalg import eigh
C=ctypes.CDLL('./ym3c.so'); D=ctypes.POINTER(ctypes.c_double)
C.run.argtypes=[ctypes.c_int]*2+[ctypes.c_double]+[ctypes.c_int]*6+[ctypes.c_double,D,D]
def go(L,T,b,nb,per,seed=1,NS=3,step=3):
    t0=time.time(); NE=3*NS; o=np.zeros((nb,2,T,NE,NE)); v=np.zeros((nb,NE)); C.run(L,T,b,300,nb,per,seed,NS,step,0.3,o.ctypes.data_as(D),v.ctypes.data_as(D)); o/=per; v/=per
    def ana(ix):
        F=o[ix,0].mean(0)[:,:NS,:NS]; E=o[ix,1].mean(0)-np.outer(v[ix].mean(0),v[ix].mean(0)); r=[]
        for M,t1,n in ((F,1,1),(E,1,2)):
            M=(M+M.transpose(0,2,1))/2; s=1/np.sqrt(np.diag(M[0])); M=M*s[None,:,None]*s[None,None,:]
            w,V=np.linalg.eigh(M[0]); k=w>1e-3*w[-1]; B=V[:,k]/np.sqrt(w[k]); m=[B.T@M[t]@B for t in range(T//2+1)]
            l,X=np.linalg.eigh(m[t1]); X=X[:,::-1]
            for j in range(n):
                c=[X[:,j]@m[t]@X[:,j] for t in range(T//2+1)]
                for t in (1,2,3,4,5,6,7): r.append(np.arccosh(max(1,(c[t-1]+c[t+1])/(2*c[t]))) if c[t]>0 else np.nan)
        return np.array(r)
    f=ana(np.arange(nb)); J=np.array([ana(np.delete(np.arange(nb),i)) for i in range(nb)]); e=np.sqrt((nb-1)*J.var(0)); g2=4/b
    print(f'b={b} L={L} T={T} x=g2L={g2*L:.3f}  {time.time()-t0:.0f}s; tick/g2 at t=1..7')
    for n,i in (('flux',0),('even 1',7),('even 2',14)): print('  ',n,' '.join(f'{f[i+k]/g2:.3f}({e[i+k]/g2:.3f})' for k in range(7)),flush=True)
if __name__=='__main__':
    CON=int(sys.argv.pop(1)); C.setcon(CON); C.rej.restype=ctypes.c_double; print('MODE',CON); b=float(sys.argv[1])
    for a in sys.argv[2:]:
        L,T,per=map(int,a.split(',')); go(L,T,b,20,per); print('   refused share so far %.3f'%C.rej())
