# SCRIPT: R2C_W1_LADDER  raw 50-digit levels against the leaning ladder
from w_lib import *
import random, time
mp.dps=50
random.seed(11)
def nearest(e,cands):
    best=(1e9,None)
    for lab,c in cands:
        d=(e-c); d=mpc(d.real, (d.imag+pi)%(2*pi)-pi); best=min(best,(abs(d),lab),key=lambda t:t[0])
    return best
tot=0;worst=0
for t in range(12):
    while 1:
        v=mpf(random.uniform(.1,.75)); w=mpf(1); M=mpc(random.uniform(-.7,.7),random.uniform(0,.45))
        a=(v*v+w*w+M*M)/(v*w); r=(-a+sqrt(a*a-4))/2; r=min(abs(r),1/abs(r))
        if r<0.62 and abs(M.real)>.05: break
    D,om,E0,Ep=formula(v,w,M); L=18
    ev=levels(block(v,w,M,L,odd=True))
    c=[(('w',j),j*D+om) for j in range(-6,7)]+[(('v',j),(j+.5)*D-om) for j in range(-6,7)]
    use=[e for e in ev if abs(e.real)<18]; res=[nearest(e,c) for e in use]
    worst=max([worst]+[x[0] for x in res]); tot+=len(res)
    print('v=%s M=%s Delta=%s levels=%d miss=%s labels %s'%(nstr(v,4),nstr(M,4),nstr(D,6),len(res),nstr(max(x[0] for x in res),3),[x[1] for x in res][:5]),flush=True)
print('levels',tot,'worst',nstr(worst,4))
