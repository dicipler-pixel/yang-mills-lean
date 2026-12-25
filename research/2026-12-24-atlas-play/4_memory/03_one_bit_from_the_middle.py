# SCRIPT: 03_ONE_BIT_FROM_THE_MIDDLE
# Fix the two ends (E sites each). Replace the middle by anything at all. What reaches the outside?
# WHY: unitarity gives 2 theta_T = theta_L + theta_R + pi (mod 2 pi). If the ends freeze theta_L, theta_R
# then theta_T can only take two values, half a turn apart. The run asks if that happens, and if the bit is fair.
import numpy as np
rng=np.random.default_rng(11)
def step(t,p): return np.array([[np.cosh(t/2)*np.exp(1j*p/2), np.sinh(t/2)*np.exp(-1j*p/2)],[np.sinh(t/2)*np.exp(1j*p/2), np.cosh(t/2)*np.exp(-1j*p/2)]])
def run(ts,ps):
    M=np.eye(2,dtype=complex); lg=0
    for t,p in zip(ts,ps):
        M=M@step(t,p); s=abs(M[1,1]); M=M/s; lg+=np.log(s)
    return M, lg
for E in (5,20,60):
  tL,pL,tR,pR=[rng.uniform(0.6,1.4,E),rng.uniform(0,2*np.pi,E),rng.uniform(0.6,1.4,E),rng.uniform(0,2*np.pi,E)]
  for m in (0,10,200):
    out=[]
    for k in range(400 if m else 1):
        M,lg=run(np.r_[tL,rng.uniform(0.6,1.4,m),tR],np.r_[pL,rng.uniform(0,2*np.pi,m),pR])
        front=np.angle(M[0,1]/M[1,1]); back=np.angle(-M[1,0]/M[1,1]); tt=-np.angle(M[1,1]); out.append((front,back,tt,-2*lg))
    o=np.array(out); u=lambda x: abs(np.exp(1j*x).mean())
    z=np.exp(2j*o[:,2]); ref=np.angle(z.mean())/2; bit=np.cos(o[:,2]-ref)>0
    print('E=%2d middle=%3d  log T mean %8.1f | spread(1-|mean|): front %.1e back %.1e transmitted %.3f doubled-transmitted %.1e | share of bit=1: %.3f'%(E,m,o[:,3].mean(),1-u(o[:,0]),1-u(o[:,1]),1-u(o[:,2]),1-u(2*o[:,2]),bit.mean()))
print('--- one hidden angle in the middle turned slowly once round (ends 30 each)')
E=30; ts=rng.uniform(0.6,1.4,2*E); ps=rng.uniform(0,2*np.pi,2*E); prev=None; tot=np.zeros(3); mn=0
for f in np.linspace(0,2*np.pi,200001):
    if prev is None: ML,l1=run(ts[:E],ps[:E]); MR,l2=run(ts[E:],ps[E:])
    M=ML@np.diag([np.exp(1j*f/2),np.exp(-1j*f/2)])@MR
    cur=np.array([M[0,1]/M[1,1],-M[1,0]/M[1,1],1/M[1,1]])
    if prev is not None: tot+=np.angle(cur/prev)
    prev=cur
print('turns made by front echo, back echo, transmitted wave:', tot/(2*np.pi))
