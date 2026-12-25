# SCRIPT: K9_CLOSED_FORMS
# Integer-relation look for closed forms behind K8 (recognised, not proved)
exec(open('k8_peel_exact.py').read().split("for p in (")[0])
mp.dps=90
def quad(v):
    from mpmath import pslq
    for d in (2,3,4,6):
        r=pslq([v**i for i in range(d+1)],maxcoeff=10**7,maxsteps=100000)
        if r: return d,r
from mpmath import mpf
import mpmath
def fl(p):
    global flips
    return flips(p)
for a,b in ((1,2),(1,3),(2,3),(1,4),(3,4)):
    p=mpf(a)/b
    f,k,n=fl(p); print('p=%d/%d'%(a,b),'flips',mp.nstr(f,20),quad(f),' letters/step',mp.nstr(2*n,20),quad(2*n),flush=True)
print('(sqrt13-1)/4 =',mp.nstr((sqrt(13)-1)/4,20))
