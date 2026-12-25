# SCRIPT: K2_WOBBLE
# Periodic wobble about mean T: predicted c^2 = mean(T)-2-Var(F), F = running ledger of (T-mean)
import numpy as np, math
def exact(T):
    A=np.eye(2)
    for a in T: A=np.array([[a,-1],[1,0]])@A
    t=np.trace(A)/2; n=len(T)
    c=np.arccosh(complex(t)); return c/n
def F(T):
    f=T-T.mean(); return np.cumsum(f)
print('alternation 1,3:',exact(np.array([1.,3.])),'= i*pi/6 per step',math.pi/6)
rng=np.random.default_rng(1)
print('name  n  e   exact rate per step   predicted sqrt(mean-2-Var)')
for name,f in [('alt',[1,-1]),('1,1,-1,-1',[1,1,-1,-1]),('spike',[7]+[-1]*7),('spike reversed sign',[-7]+[1]*7),('random12',rng.normal(size=12))]:
    f=np.array(f,float); f-=f.mean()
    for e in (.1,.01,.001):
        T=2+e*f; v=F(T).var()
        print(name,len(f),e,np.round(abs(exact(T).imag),8),np.round(math.sqrt(v),8),'real part',round(abs(exact(T).real),10))
print('moved wall: smallest constant lift mu that stops the turning, vs Var')
for N in (2,4,8,16,32,64):
    e=.02/N; f=np.cos(2*np.pi*(np.arange(N)+.5)/N)
    if N==2: f=np.array([1.,-1.])
    lo,hi=0,1.
    for _ in range(60):
        m=(lo+hi)/2
        if abs(exact(2+m+e*f).imag)>1e-9: lo=m
        else: hi=m
    print(N,'wall at 2 +',hi,' Var',F(e*f).var(),'ratio',hi/F(e*f).var())
