# SCRIPT: a6_glue_back
# Backwards marriage: the ledger wobble put into the layer thickness of a like-faced stack standing at its wall sin(phi)=g.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, math, ctypes, subprocess
from a3_glass import glass,fgn
open('/tmp/r2a/h.c','w').write(r'''
#include <math.h>
void th(const double*f,long n,long b,double p0,double e,double tau,double*o){double y=0.3,s=0,z=exp(-tau);long c=0;
 for(long k=0;k<n;k++){double p=p0+e*f[k],C=cos(p),S=sin(p),d=C-y*S;y=(y*C+S)/d*z;if(k>=b){s+=log(fabs(d))+tau/2;c+=d<0;}}
 o[0]=s/(n-b);o[1]=M_PI*c/(n-b);}''')
subprocess.check_call(['gcc','-O3','-march=native','-shared','-fPIC','-o','/tmp/r2a/h.so','/tmp/r2a/h.c','-lm'])
L=ctypes.CDLL('/tmp/r2a/h.so');P=ctypes.POINTER(ctypes.c_double)
def th(f,p0,e,tau,b=5000):
    f=np.ascontiguousarray(f,float);o=np.zeros(2);L.th(f.ctypes.data_as(P),ctypes.c_long(len(f)),ctypes.c_long(b),ctypes.c_double(p0),ctypes.c_double(e),ctypes.c_double(tau),o.ctypes.data_as(P));return o
rng=np.random.default_rng(21)
def boot(R,fn):
    R=np.array(R);i=rng.integers(0,len(R),(300,len(R)));return fn(R.mean(0)),np.std([fn(m) for m in R[i].mean(1)])
deg=lambda m:math.degrees(math.atan2(m[1],m[0]))
print('E. like faces, colour on the wall sin(phi)=g, thickness jitter e')
for g in (.5,2**-.5):
    for name,mk,need in [('independent',lambda:rng.standard_normal(1<<20),60),('memory H=.75',lambda:fgn(rng,.75,1<<20),90/1.75),('memory H=.25',lambda:fgn(rng,.25,1<<20),72),('pairs (+,-)',lambda:(lambda x:np.stack([x,-x],1).ravel())(rng.choice([-1.,1.],1<<19)),90)]:
        for e in (1e-2,1e-4):
            R=[]
            for _ in range(24):
                f=mk();R.append(th(f,math.asin(g),e,2*math.atanh(g))/2+th(-f,math.asin(g),e,2*math.atanh(g))/2)
            a,s=boot(R,deg);print('  g=%.3f %-13s e=%.0e angle %.2f +- %.2f need %.2f'%(g,name,e,a,s,need))
print('F. steps with memory: angle x ln(1/phi) growth, slope of cot(angle)')
for H in (.3,.5,.7):
    X=(8,24);R=[[],[]]
    for _ in range(48):
        f=fgn(rng,H,1<<20)
        for j,lp in enumerate(X):R[j].append((glass(f,math.exp(-lp))+glass(-f,math.exp(-lp)))/2)
    c=[boot(r,lambda m:m[0]/m[1]) for r in R];print('  H=%.1f slope %.4f +- %.4f need %.4f'%(H,(c[1][0]-c[0][0])/16,math.hypot(c[0][1],c[1][1])/16,2/math.pi*H/(1-H)))
print('G. biased row q=5: turns thin out by p/(1-p) when the colour drops by sqrt 5, any p')
for p,phi in ((.65,1e-3),(.8,.05),(.9,.12)):
    R=[]
    for _ in range(24):
        s=np.where(rng.random(6_000_000)<p,1.,-1.)*math.log(5);R.append([glass(s,phi)[1],glass(s,phi/5**.5)[1],glass(s,phi/5)[1]])
    a,s=boot(R,lambda m:m[0]/m[1]);b,t=boot(R,lambda m:m[1]/m[2]);print('  p=%.2f ratios %.3f +- %.3f, %.3f +- %.3f need %.3f'%(p,a,s,b,t,p/(1-p)))
