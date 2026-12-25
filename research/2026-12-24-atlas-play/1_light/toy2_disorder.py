# SCRIPT: TOY2-DISORDER
import sys; sys.path.insert(0,'../1_light')
import numpy as np
from stack_core import run,grid
rng=np.random.default_rng(3); g=.5; ph=grid(60001)
N=300
pats={'all alike':np.full(N,g),'alternating (real glass/air stack)':g*(-1.)**np.arange(N),'random signs':g*rng.choice([-1,1],N),
 'half + then half - (glued to its mirror)':np.r_[np.full(N//2,g),np.full(N//2,-g)],'two same halves':np.full(N,g),
 'random sizes, same mean ledger':None}
x=rng.uniform(.05,.95,N); 
from scipy.optimize import brentq
s=brentq(lambda s:-np.log(1-np.tanh(s*np.arctanh(x))**2).mean()+np.log(1-g*g),.01,5); pats['random sizes, same mean ledger']=np.tanh(s*np.arctanh(x))*rng.choice([-1,1],N)
print('exact ledger per face',-np.log(1-g*g))
for k,v in pats.items():
    L,r=run(v,ph); D=L/N
    Lb,rb=run(v[::-1],ph)
    print('%-42s ledger/face %.6f | mean T %.5f | share of colours with decay<0.01: %.3f | min,max decay %.4f %.4f | back vs forth |dL| %.1e, |dr| max %.3f'%(k,D.mean(),np.exp(-L).mean(),(D<.01).mean(),D.min(),D.max(),abs(L-Lb).max(),abs(r-rb).max()))
print('mean T of random signs as N grows, 200 draws (colour average)')
for N in (10,30,100,300):
    t=[];led=[]
    for j in range(100):
        L,r=run(g*rng.choice([-1,1],N),grid(4001)); t.append(np.exp(-L).mean()); led.append(L.mean()/N)
    print(N,'mean T %.5f  ordered floor 1-g=%.3f  T*N %.3f  ledger %.5f +- %.1e (grid resolves poorly when large)'%(np.mean(t),1-g,np.mean(t)*N,np.mean(led),np.std(led)))
print('out and back: N faces +g then N faces -g, one layer phase between; the live resonance at phi=0')
for n in (2,4,6,8,10):
    gs=[g]*n+[-g]*n
    lo,hi=0,.6
    from scipy.optimize import brentq
    w=brentq(lambda p:run(gs,np.array([p]))[0][0]-np.log(2),0,.05+.5/2**n*0+.0+ (0.2 if n<4 else 0),xtol=1e-18)
    print(n,'T(0)=%.12f'%np.exp(-run(gs,np.array([0.]))[0][0]),'half width',w,' width*z^n =',w*3.**n, ' same-sign twin T(0)=%.2e'%np.exp(-run([g]*(2*n),np.array([0.]))[0][0]))
print('absorption: two limits. eps = loss per layer; colour-average absorbed = 1-T-|r|^2')
for eps in (1e-1,1e-2,1e-3,1e-4):
  for N in (10,100,1000,10000):
    if N*eps>30 and N>1000 and eps>1e-2: continue
    L,r=run([g]*N,grid(4001),eps); A=1-np.exp(-L)-abs(r)**2; print('eps %.0e N %5d absorbed %.5f returned %.5f passed %.5f'%(eps,N,A.mean(),(abs(r)**2).mean(),np.exp(-L).mean()))
