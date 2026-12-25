# SCRIPT: R2C_W2_EXIT  the open massive exit v=.5 w=1 m=.4: formula exits, raw 60-digit exits, and the no-filter limit
from w_lib import *
mp.dps=30
v,w,m=mpf(1)/2,mpf(1),mpf(2)/5
def gap(g,d,ret=False):
    D,om,_,_=formula(v,w,mpc(m,g)); T=log((1-d)/d); out=[]
    for j in range(-400,401):
        for lab,e in((('w',j),j*D+om),(('w2',j),-(j*D+om)*0+j*D+om)):
            if abs(e.real)<=T+mpf(10)**-20: out.append((abs(e.imag),lab))
    x=max(out,key=lambda t:t[0]); return x if ret else x[0]-pi/2
def exit_(d):
    # exact: level j crosses where |Im|=pi/2; the first gamma where some kept level crosses
    best=None
    def e(j,g): D,om,_,_=formula(v,w,mpc(m,g)); return j*D+om
    T=log((1-d)/d); J=int(T/8.2)+3
    for j in range(-J,J+1):
        f=lambda g:abs(e(j,g).imag)-pi/2
        lo,hi=mpf(0),mpf('0.47')
        if f(hi)<0: continue
        for _ in range(60):
            q=(lo+hi)/2
            if f(q)<0: lo=q
            else: hi=q
        if abs(e(j,hi).real)<=T and (best is None or hi<best[0]): best=(hi,j)
    return best
for p in (6,8,9,10,12,14,20,40): b=exit_(mpf(10)**-p); print('filter 1e-%d formula exit %s level j=%s'%(p,nstr(b[0],9),b[1]),flush=True)
# closed form of the no-filter constant: gamma*L -> (pi/2) Delta0/|dDelta/dm|
D0=formula(v,w,m)[0]; h=mpf(10)**-8; dD=(formula(v,w,m+h)[0]-formula(v,w,m-h)[0])/(2*h)
print('closed constant (pi/2) Delta/|dDelta/dm| =',nstr((pi/2)*D0/abs(dD),10))
for p in (40,80,160,320,640,1280): b=exit_(mpf(10)**-p); print(' depth 1e-%d: gamma*ln(1/delta)= %s'%(p,nstr(b[0]*p*log(10),8)),flush=True)
# raw: whole-cell block, 60 digits, look at levels just below and above each predicted exit
mp.dps=60
def rawmax(g,p,L=16):
    ev=levels(block(v,w,mpc(m,g),L)); T=p*log(10); return max(abs(e.imag) for e in ev if abs(e.real)<T)
for p in (6,9,12,16):
    lo,hi=(exit_(mpf(10)**-p)[0]-mpf('2e-5'),exit_(mpf(10)**-p)[0]+mpf('2e-5'))
    a,b=rawmax(lo,p)-pi/2,rawmax(hi,p)-pi/2
    print('raw filter 1e-%d: sign change %s ; secant exit %s'%(p,a<0<b,nstr(lo+(hi-lo)*(-a)/(b-a),9)),flush=True)
