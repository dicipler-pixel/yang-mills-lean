
# SCRIPT: CEILING_ANY_DIMENSION   (depends only on N and x = lambda/lambda_c)
# KILL: value at x->0 must tend to 4C_F; value must never fall below 4C_F.
import numpy as np
xg,wg=np.polynomial.legendre.leggauss(100); X=np.pi/4*(xg+1); W=wg*np.pi/4
def R2(t):
    e=W*np.cos(X)**2*np.exp(-4*t*X); V=4*(e@np.sin(X)**2)/e.sum(); return 1/V-.25
up=lambda v:np.ceil(v*1e3)/1e3
for N in(2,3,4,5,8):
    CF=(N*N-1)/(2*N); kap=np.sqrt(2)*N/(N*N-1) if N<4 else 2/N; th1=N*(N*N-1)/(4*(N+2)); g={2:1.,3:np.sqrt(1.033)}.get(N,np.sqrt(N/2))
    out=[]
    for x in(1e-6,.1,.25,.36,.5,.75,.9,1.):
        t=x*g/(2*(N+2))+kap*th1*(2*(1-np.sqrt(1-x))-x)
        c=4*(R2(t) if N==2 else (t+np.sqrt(CF+t*t))**2); assert c>=4*CF-1e-9; out.append(float(up(c)))
    print(N,'4C_F=%.4f'%(4*CF),out,'t at x=1: %.4f'%t)
print('R2(0)',R2(0.),' slope R2 at 0 over 4:',4*(R2(1e-5)-R2(0))/1e-5)
