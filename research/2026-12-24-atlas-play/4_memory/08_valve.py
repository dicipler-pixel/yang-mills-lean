# SCRIPT: 08_VALVE
# Two equal walls (offset A each) and one hidden angle at the seam. A helper reads the angle to b bits and cancels it.
# (a) what goes through; (b) how late it is; (c) the same with a band of colours; (d) how a sharp swing keeps a whole turn.
# WHY (c): if the band covers a whole turn of the seam, every angle is visited whatever the helper did.
import numpy as np
from scipy.integrate import quad
A=8.0; TA=1/np.cosh(A/2)**2
T=lambda f: 1/(1+(np.sinh(A)*np.sin(f/2))**2); D=lambda f: np.cosh(A)*T(f)
print('A=8: no memory, average T =',quad(T,0,np.pi,points=[1e-3,1e-2,.1],limit=500)[0]/np.pi,' sech A =',1/np.cosh(A),' A/ln2 =',A/np.log(2))
for b in range(0,19,2):
    w=np.pi/2**b; pts=[x for x in (1e-5,1e-4,1e-3,1e-2,.1) if x<w]
    mT=quad(T,0,w,points=pts,limit=800)[0]/w; print('  bits %2d  average T %.6f  gain in current = lateness (same number by the law checked in script 02) %.1f  (2^b=%d)'%(b,mT,mT*np.cosh(A),2**b))
print('band of colours that sweeps the seam angle through width W, helper perfect at the centre:')
for W in (1e-4,1e-3,1e-2,.1,1,2*np.pi):
    pts=[x for x in (1e-5,1e-4,1e-3,1e-2,.1,1) if x<W/2]; mT=quad(T,0,W/2,points=pts,limit=800)[0]/(W/2); print('  W=%.4g  average T %.6f  gain %.2f'%(W,mT,mT*np.cosh(A)))
print('(d) echo at the back of [wall A1][angle f][wall A2]: total turns, and the share of angles where 90 percent of the turning happens')
for A1,A2 in ((3,2),(6,5),(12,11),(20,19),(11,12)):
    # front echo G = (g1 + g2 z)/(1 + g1 g2 z). swing = d arg G / d f, closed form
    om1,om2=2/(np.exp(A1)+1),2/(np.exp(A2)+1)
    def turns(oa,ob):
        # argument of (ga + gb z)/(1+ga gb z): sum of two Poisson pieces
        ga,gb=1-oa,1-ob
        x=np.r_[-np.logspace(np.log10(np.pi),-14,400000),np.logspace(-14,np.log10(np.pi),400000)]
        # near z=-1: ga+gb z = (ga-gb) + gb(1+z)... write z = -e^{ix}
        num=(ga-gb)-gb*(np.expm1(1j*x)); dma=(oa+ob-oa*ob)-ga*gb*np.expm1(1j*x)
        p=np.unwrap(np.angle(num)-0)-np.unwrap(np.angle(dma)); return x,p
    for nm,(oa,ob) in (('front',(om1,om2)),('back',(om2,om1))):
        x,p=turns(oa,ob); q=(p-p[0])/(p[-1]-p[0]) if abs(p[-1]-p[0])>1 else None
        wd=(x[np.argmin(abs(q-.95))]-x[np.argmin(abs(q-.05))])/(2*np.pi) if q is not None else float('nan')
        print('  walls %2d,%2d %-5s total turns %+.4f   share of the circle holding 90%% of it %.3e'%(A1,A2,nm,(p[-1]-p[0])/(2*np.pi),wd))
