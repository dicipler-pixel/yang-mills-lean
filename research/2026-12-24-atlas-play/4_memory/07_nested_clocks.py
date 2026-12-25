# SCRIPT: 07_NESTED_CLOCKS
# A word inside a word: outer order u, inner order v; the step list is u o v = (u1 v, u2 v, ...).
# Reverse the inner order at one level and leave the others alone.
# WHY the sizes must agree: an inner block is [[al, be],[be*, al*]] with be = |be| e^{i chi}. Sign flips send be -> -be,
# reversal sends chi -> -chi. diag(e^{i chi/2}, e^{-i chi/2}) commutes with every seam and every flip, so chi leaves the
# block and comes out as one overall turn of the total echo. Size never sees it; the echo phase carries all of it.
import numpy as np
from itertools import product
t,k=0.7,1.0
def comp(u,v): return [a*b for a in u for b in v]
def run(w,t=t,k=k,tail=None):
    c,s=np.cosh(t/2),np.sinh(t/2); r=np.exp(1j*k/2); a,b=1+0j,0j; lg=0.0
    for j,x in enumerate(w):
        sg=x*s
        if j: a,b=a*r,b/r
        a,b=a*c+b*sg,a*sg+b*c
        q=abs(a); a/=q; b/=q; lg+=np.log(q)
    return 2*(lg+np.log1p(abs(b))), np.angle(b/np.conj(a)), (a,b,lg)
v=[-1,-1,1]
for depth in (2,3,4,5):
    rows=[]
    for bits in product((0,1),repeat=depth):
        w=[1]
        for x in bits: w=comp(v[::-1] if x else v, w)
        off,ph,_=run(w); off2,_,_=run(w+[1]); offm,_,_=run(w+[-1]); rows.append((off,ph,off2,bits))
    o=np.array([r[0] for r in rows]); p=np.array([r[1] for r in rows]); n=np.array([r[2] for r in rows])
    sig=np.array([[1-2*x for x in r[3]] for r in rows])
    # fit phase = c0 + sum sign*chi on the circle: read chi_l from single flips against the all-zero word
    print('steps %4d  hidden bits %d  words %3d  offset %.10f  spread of offsets %.1e'%(3**depth,depth,len(rows),o[0],np.ptp(o)))
    print('     different echo phases:',len(np.unique(np.round(p,9))),' offsets after one more equal step: min %.4f max %.4f, different values %d'%(n.min(),n.max(),len(np.unique(np.round(n,9)))))
    chi=[]
    for l in range(depth):
        b=[0]*depth; b[l]=1; i=[r[3] for r in rows].index(tuple(b)); chi.append(np.angle(np.exp(1j*(p[0]-p[i])))/2)
    pred=p[0]-2*np.array([[x for x in r[3]] for r in rows])@np.array(chi)
    print('     turn carried by each level (inner first):',np.round(chi,5),' worst miss of the signed sum: %.1e'%np.abs(np.angle(np.exp(1j*(p-pred)))).max())
print('--- does it survive a change of step, of angle, of inner word? spread of offsets over all reversals')
rng=np.random.default_rng(0)
for trial in range(5):
    tt,kk=rng.uniform(.2,2),rng.uniform(0,6.28); u=list(rng.normal(size=5)); vv=list(rng.normal(size=4))
    # unequal steps: block entries scale, outer signs only
    su=[1 if x>0 else -1 for x in u]; us=su if su!=su[::-1] else [1,1,-1,1,-1]
    def runstep(w):
        r=np.exp(1j*kk/2); a,b=1+0j,0j
        for j,x in enumerate(w):
            c,s=np.cosh(tt*x/2),np.sinh(tt*x/2)
            if j: a,b=a*r,b/r
            a,b=a*c+b*s,a*s+b*c
        return 2*np.arcsinh(abs(b))
    A,Bb,C=runstep(comp(us,vv)),runstep(comp(us,vv[::-1])),runstep(comp([1,2,-1,1,.5],vv)); D=runstep(comp([1,2,-1,1,.5],vv[::-1]))
    print('  t=%.3f k=%.3f outer signs, any inner steps: %.10f %.10f | outer NOT signs (control, should differ): %.6f %.6f'%(tt,kk,A,Bb,C,D))
