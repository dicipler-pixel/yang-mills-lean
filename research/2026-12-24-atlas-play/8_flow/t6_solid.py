# SCRIPT: t6_solid.py
# Three turning doors on a solid: bound 2 pi sqrt3 per layer. Lattice correction constant. The modulus of the square sheet.
import sys; sys.path.insert(0,'../8_flow')
from doors import *
from t2_exact import field,nvec,modulus
C,S=clock_shift(2); Y=1j*S@C
for L in (4,5,6,8):
    v=sorted(solve((L,L,L),2,1,(C,S,Y),seed=s,maxiter=4000,gtol=1e-7)[0]/L for s in range(6)); print('solid',L,np.round(v,5),'target 2pi sqrt3 = %.5f'%(2*np.pi*3**.5),'L^2(target-E/L) %.3f'%(L*L*(2*np.pi*3**.5-v[0])),flush=True)
m=modulus(1,1); print('square sheet m = k^2 = %.15f'%m,' (sqrt2-1)^4 = %.15f'%((2**.5-1)**4),' m+1/m = %.10f'%(m+1/m))
for a,b in ((2,1),(1,2),(1,3),(3,1)): m=modulus(a,b); print('cell %dx%d'%(a,b),'m=%.12e'%m,'m+1/m=%.8f'%(m+1/m),'k+1/k=%.8f'%(m**.5+m**-.5))
for N in (128,256):
    n=nvec(field(N,N)[0]); c=0
    f=np.concatenate([n,n*np.array([-1,-1,1])],0); f=np.concatenate([f,f*np.array([1,-1,-1])],1)
    for ax in (0,1): c+=np.sum((np.roll(f,-1,ax)-2*f+np.roll(f,1,ax))**2)*N**2/4
    print('predicted L^2(2pi-E) = (1/24) int |d^2 n|^2 = %.4f'%(c/24))
