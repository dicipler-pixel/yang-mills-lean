# SCRIPT: s8_running
# 3 space directions: tick of the constant swing = 1.8990 g^(2/3)/L (from all-pairs-3 levels, L=0), 1/g^2 = (11/(12 pi^2)) ln(1/(Lam L)) (one-loop, KNOWN). A length Lam enters only through the running.
import numpy as np
b=11/(12*np.pi**2)
print('Lam L, g2, tick/Lam running, tick/Lam with g2 frozen at LamL=1e-4, tick x L')
g0=1/(b*np.log(1e4))
for u in (1e-4,1e-3,1e-2,.05,.1,.2,.4,.6,.7,.8): 
    g2=1/(b*np.log(1/u)); print(u,round(g2,2),f'{1.899*g2**(1/3)/u:.4g} {1.899*g0**(1/3)/u:.4g} {1.899*g2**(1/3):.3f}')
