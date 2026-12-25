# SCRIPT: 06_OPPOSITES
# (a) swap the boost for a turn (SU(1,1) -> SU(2)); (b) the ordered chain with angle k: inside, on, and past the band edge.
# WHY: same steps, only the sign of the trace form changes (card B199), so any change in the memory law is due to that sign.
import numpy as np
rng=np.random.default_rng(1)
def Bh(t): return np.array([[np.cosh(t/2),np.sinh(t/2)],[np.sinh(t/2),np.cosh(t/2)]],complex)
def Bc(t): return np.array([[np.cos(t/2),np.sin(t/2)],[-np.sin(t/2),np.cos(t/2)]],complex)
def R(p): return np.diag([np.exp(1j*p/2),np.exp(-1j*p/2)])
Z=np.exp(2j*np.pi*(np.arange(200000)+.5)/200000)
print('(a) turn instead of boost: random chain, 1/|M22|^2 and mean log stretch of the circle against log 1/|M22|^2, and max(|c|,|d|) rule')
for N in (1,4,16,64):
    M=np.eye(2,dtype=complex)
    for j in range(N): M=M@Bc(rng.uniform(0,2))@R(rng.uniform(0,6.28))
    c,d=M[1]; ml=-2*np.log(abs(c*Z+d)).mean()
    print('  N=%2d |c|=%.3f |d|=%.3f <log stretch>=%.5f  -2log|d|=%.5f  -2log max=%.5f'%(N,abs(c),abs(d),ml,-2*np.log(abs(d)),-2*np.log(max(abs(c),abs(d)))))
print('(b) ordered chain, t=1; band edge at cos(k/2) cosh(t/2) = 1')
t=1.; ke=2*np.arccos(1/np.cosh(t/2))
for name,k in (('inside band',2*ke),('just inside',1.001*ke),('edge',ke),('just past',0.999*ke),('gap',0.5*ke),('k=0',0.)):
    print('  %-12s'%name,end='')
    for N in (1,10,100,1000,3000):
        S=Bh(t)@R(k); M=np.eye(2,dtype=complex); lg=0
        for j in range(N): M=M@S; q=np.abs(M[1,1]); M/=q; lg+=np.log(q)
        lT=-2*lg; print(' N=%d logT=%.4f (N^2 T=%.4g)'%(N,lT,N*N*np.exp(lT)),end='')
    print()
print('  edge prediction: 1/T = 1 + N^2 sinh^2(t/2):  N^2 T ->',1/np.sinh(.5)**2)
