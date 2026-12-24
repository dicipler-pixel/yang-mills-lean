# SCRIPT: STRONGER-FLOOR-01
# Solves (sigma-y)(1-kappa y)=x(1-s)/2 for the smaller root and compares with the old floor.
# Kill lines: residual > 1e-12, or new floor below the old one.
from math import sqrt,floor
def run(N,lam,d=3):
    CF=(N*N-1)/(2*N); x=lam*2*(d-1)*N*(N+2)/(N*N-1); s=sqrt(1-x); c=4*CF
    k=.75 if N==4 else 2/3; e=-lam/2 if N==3 else 0; sg=s+x/2+e/c
    y=(1+k*sg-sqrt((1-k*sg)**2+2*k*x*(1-s)))/(2*k)
    assert abs((sg-y)*(1-k*y)-x*(1-s)/2)<1e-12
    new=c*max(s,min(y,s/k)); assert new>=c*s-1e-12
    return floor(1000*c*s)/1000,floor(1000*new)/1000
for N,L in ((2,(.01,.03,.05,.07,.09)),(3,(.01,.05,.08,.1,.13))):
    for l in L: print(N,l,*run(N,l))
