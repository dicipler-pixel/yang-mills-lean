# SCRIPT: R2C_07_WEIGHTED  circle theorem with real weights on the marks: cut against every re-signing
import numpy as np
r=np.random.default_rng(1); bad=0
for T in range(1500):
    k=int(r.integers(3,12)); p=np.sort(r.random(k)); w=r.exponential(size=k)**2
    A=np.where(abs(p[:,None]-p[None])>.5,-1.,1.)*np.outer(w,w); np.fill_diagonal(A,0)
    g=1-2.*((np.arange(2**(k-1))[:,None]>>np.arange(k))&1); q=((g@A)*g).sum(1).max()
    c=max((lambda t:t@A@t)(np.where(np.arange(k)<j,-1.,1.)) for j in range(k)); bad+=c<q-1e-9*abs(q)-1e-9
print('1500 weighted patterns, cut beaten:',bad)
