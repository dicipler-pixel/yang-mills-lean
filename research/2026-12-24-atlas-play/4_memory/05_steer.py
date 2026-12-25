# SCRIPT: 05_MEMORY_HOLDS_THE_DOOR
# Same chain, step offset a, hidden angle at each seam uniform. A helper reads each hidden angle to b bits
# and turns the seam. Three helpers: none; plan only (aims for there-and-back, never looks where it is);
# record keeper (keeps one complex number Gamma, aims every step home).
# WHY: at large offset the change per step is log(|1 - s e^{ie}|^2/(1-s^2)), e = reading error, s = tanh(a/2).
# Its mean sign decides drift out or home. b=1 mean = -(4/pi) Ti2(s) - log(1-s^2) (Ti2 = sum of odd s^k (-1)^../k^2).
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
rng=np.random.default_rng(3)
def drift(a,b):
    # written so nothing is lost when s is within rounding of 1: 1 - s = 2/(e^a + 1)
    om=2/(np.exp(a)+1); s=1-om; w=np.pi/2**b
    lc=2*(a/2+np.log1p(np.exp(-a))-np.log(2))
    f=lambda u: (np.log(om*om+4*s*np.sin(w*np.exp(-u)/2)**2)+lc)*np.exp(-u)   # e = w exp(-u)
    return quad(f,0,60,points=[1,3,6,10],limit=600)[0]
def Ti2(s): return sum((-1)**j*s**(2*j+1)/(2*j+1)**2 for j in range(20000))
print('check of the closed form at b=1, a=2:',drift(2,1),-(4/np.pi)*Ti2(np.tanh(1))-np.log(1-np.tanh(1)**2),' b=0:',drift(2,0),2*np.log(np.cosh(1)))
th=[brentq(lambda a: drift(a,b),0.05,14) for b in range(1,8)]
print('largest step offset a* that b bits can hold:',np.round(th,5)); print('growth per extra bit:',np.round(np.diff(th),5),' 2 ln 2 =',2*np.log(2))
def sim(a,b,N,mode,K=4000):
    # distance d and direction; hyperbolic law of cosines cosh d' = cosh d cosh a - sinh d sinh a cos(angle to home)
    d=np.zeros(K); out={}
    head=None
    if mode=='plan':
        g=np.zeros(K,complex); logT=np.zeros(K); s,c=np.sinh(a/2),np.cosh(a/2); al=np.ones(K,complex); be=np.zeros(K,complex); lg=np.zeros(K)
        for n in range(1,N+1):
            al,be=al*c+be*s,al*s+be*c; e=np.pi+rng.uniform(-1,1,K)*np.pi/2**b; al,be=al*np.exp(1j*e/2),be*np.exp(-1j*e/2)
            q=np.abs(al); al/=q; be/=q; lg+=np.log(q)
            if n in (10,100,1000,N): out[n]=2*(lg+np.log(1+np.abs(be)))
        return out
    for n in range(1,N+1):
        e=rng.uniform(-1,1,K)*np.pi/2**b
        big=d>30
        x=np.where(big,0,np.cosh(np.minimum(d,30))*np.cosh(a)-np.sinh(np.minimum(d,30))*np.sinh(a)*np.cos(e))
        d=np.where(big,d+np.log(np.cosh(a)-np.sinh(a)*np.cos(e)),np.arccosh(np.maximum(x,1)))
        if n in (10,100,1000,N): out[n]=d.copy()
    return out
for a in (1.0,2.0,3.0):
    print('step offset a =',a)
    for b,mode in ((0,'none'),(1,'plan'),(3,'plan'),(6,'plan'),(1,'keep'),(2,'keep'),(3,'keep'),(6,'keep')):
        o=sim(a,b,4000,'plan' if mode=='plan' else 'keep')
        print('  bits=%d %-5s drift at the rim %7.3f'%(b,mode,drift(a,b) if mode!='plan' else np.nan),' '.join('N=%d: mean offset %.2f, mean T %.4f;'%(n,v.mean(),(1/np.cosh(np.minimum(v,700)/2)**2).mean()) for n,v in o.items()))
