# SCRIPT: RUNG-PLUS-ONE-YM-01
# One SU(2) square: H = 4C + lam*(2 - tr U), C = j(j+1). K = tr U on the vacuum.
# Why it decides: S_k is summed level by level; rung +1 is computed separately from the vacuum alone.
# Kill lines: relative mismatch > 1e-9; any ratio below the true gap; the wrong-weight control must miss.
import numpy as np
M=80; n=np.arange(1,M+1); Cj=(n**2-1)/4.
X=np.zeros((M,M)); i=np.arange(M-1); X[i,i+1]=X[i+1,i]=1.
t=(np.arange(4000)+.5)*np.pi/4000; S=np.sqrt(2/np.pi)*np.sin(np.outer(n,t))
print('lam gap S1/S0 S0/S-1 S1(levels) S1(vacuum) control')
for lam in (0.05,0.5,2,10,50):
    E,V=np.linalg.eigh(np.diag(4*Cj)+lam*(2*np.eye(M)-X))
    g=(E-E[0])[1:]; w=(V.T@X@V[:,0])[1:]**2
    Sk={p:(w*g**p).sum() for p in (-1,0,1)}
    rho=(V[:,0]@S)**2*np.pi/4000
    vac=(rho*4*np.sin(t)**2).sum(); ctl=(rho*4*np.sin(t)).sum()
    assert abs(vac/Sk[1]-1)<1e-9 and abs(ctl/Sk[1]-1)>1e-2
    assert Sk[1]/Sk[0]>=g[0]-1e-9 and Sk[0]/Sk[-1]>=g[0]-1e-9 and Sk[0]**2<=Sk[-1]*Sk[1]*(1+1e-12)
    print(lam,'%.5f %.5f %.5f %.8f %.8f %.2e'%(g[0],Sk[1]/Sk[0],Sk[0]/Sk[-1],Sk[1],vac,abs(ctl/Sk[1]-1)))
x=np.linspace(0,1,1001); s=np.sqrt(1-x); phi=np.arcsin(np.sqrt(x))
print('quarter turn identity error',np.abs((1-s)/(1+s)-np.tan(phi/2)**2).max())
