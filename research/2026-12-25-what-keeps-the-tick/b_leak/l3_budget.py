# SCRIPT: l3_budget.py
# One fixed budget shared by all swings. mu is whatever makes the shares add to one. mu is never put in.
# still sheet:  (1/V) sum_k T/(lam_k+mu) = 1     moving row: (1/V) sum_k g/(2 sqrt(lam_k+mu)) = 1
import numpy as np
from scipy.optimize import brentq
def lam(d,L):
    k=2-2*np.cos(2*np.pi*np.arange(L)/L); s=k
    for _ in range(d-1): s=np.add.outer(s,k).ravel()
    return s
def mu(l,T,q):
    f=(lambda m:np.mean(T/(l+np.exp(m)))-1) if not q else (lambda m:np.mean(T/(2*np.sqrt(l+np.exp(m))))-1)
    return np.exp(brentq(f,-60,8))
for q,name in ((0,'still, tick=sqrt(mu)'),(1,'moving, tick=sqrt(mu)')):
    for d,Ls,Ts in ((1,(16,64,256,4096),(.5,1,2)),(2,(16,64,256,1024,2048),(1.2,1.8,3)),(3,(8,16,32,64,128),(3,3.9,5))):
        for T in Ts: 
            r=[np.sqrt(mu(lam(d,L),T*(1 if not q else 1),q)) for L in Ls]
            print(name,'dim',d,'T or g',T,'L',Ls,'tick',np.array2string(np.array(r),precision=6),' tick*L',np.round(np.array(r)*np.array(Ls),3)[-2:])
