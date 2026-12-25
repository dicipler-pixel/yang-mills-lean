# SCRIPT: t3_table.py
# Fibre C^r, doors clock and shift^d, rank k: is the floor 4 pi dist(k d / r, integers)?
import sys; sys.path.insert(0,'../8_flow')
from doors import *
jobs=[(2,1,1),(3,1,1),(3,1,2),(4,1,1),(4,1,2),(4,2,1),(4,2,2),(5,1,1),(5,1,2),(5,2,1),(5,2,2),(5,2,3),(6,2,1),(6,2,2),(6,3,1),(6,3,3),(8,3,1),(8,3,2),(8,3,3),(8,3,4)]
print('r d k | target 4pi||kd/r|| | E at L=5, 8 | extrapolated in 1/L^2 | flux/2pi at 8 | kd/r')
for r,d,k in jobs:
    D=clock_shift(r,d); v=[]
    for L in (5,8):
        o=min((solve((L,L),r,k,D,seed=s,maxiter=2500,gtol=1e-7) for s in range(5)),key=lambda t:t[0]); v.append(o[0])
    q=face_flux(o[1],D).sum()/(2*np.pi); x=k*d/r; t=4*np.pi*abs(x-round(x))
    print(r,d,k,'| %.5f | %.5f %.5f | %.5f | %.5f | %.4f'%(t,*v,(64*v[1]-25*v[0])/39,q,x),flush=True)
