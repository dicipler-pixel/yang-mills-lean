# SCRIPT: K4_ROUGH
# Wobbles with memory. Prediction before the run: angle = 90/(1+H), H = roughness of the running ledger sum(f).
import numpy as np, subprocess, os, ctypes, math
src='''
#include <math.h>
void run(const double*f,long n,double e,double mu,double*out,int nb){double r=1;long B=n/nb;for(int j=0;j<nb;j++){double g=0;long w=0;for(long i=j*B;i<(j+1)*B;i++){r=2+mu+e*f[i]-1/r;g+=log(fabs(r));w+=r<0;}out[2*j]=g/B;out[2*j+1]=(double)w/B;}}
'''
open('/tmp/k4.c','w').write(src); subprocess.run('gcc -O3 -shared -fPIC -o /tmp/k4.so /tmp/k4.c -lm',shell=True,check=True)
lib=ctypes.CDLL('/tmp/k4.so')
def ladder(f,e,mu=0,nb=16):
    f=np.ascontiguousarray(f,float); o=np.zeros(2*nb)
    lib.run(f.ctypes.data_as(ctypes.c_void_p),ctypes.c_long(len(f)),ctypes.c_double(e),ctypes.c_double(mu),o.ctypes.data_as(ctypes.c_void_p),nb)
    o=o.reshape(-1,2); g,w=o[:,0],o[:,1]*np.pi; m=np.degrees(np.arctan2(w.mean(),g.mean()))
    # jackknife
    J=[np.degrees(np.arctan2(np.delete(w,i).mean(),np.delete(g,i).mean())) for i in range(nb)]
    return g.mean(),w.mean(),m,np.std(J)*math.sqrt(nb-1)
rng=np.random.default_rng(11)
def fgn(H,n):
    k=np.arange(n+1,dtype=float); g=.5*(np.abs(k+1)**(2*H)-2*k**(2*H)+np.abs(k-1)**(2*H))
    lam=np.fft.rfft(np.concatenate([g,g[-2:0:-1]])).real; lam[lam<0]=0
    z=(rng.normal(size=n+1)+1j*rng.normal(size=n+1))
    return np.fft.irfft(z*np.sqrt(lam*n),2*n)[:n]
def show(name,r,p): print('%-46s stretch %.4e turn %.4e angle %.2f +- %.2f  predicted %s'%(name,*r,p),flush=True)
n=1<<22
for H in (.1,.25,.5,.75,.9):
    f=np.concatenate([fgn(H,n) for _ in range(6)])
    for e in ((1e-1,1e-2,1e-3) if H<=.5 else (1e-3,1e-4)):
        show('Gaussian memory H=%.2f e=%g'%(H,e),ladder(f,e,nb=24),'%.2f'%(90/(1+H)))
g=rng.normal(size=1<<24); 
for e in (.3,.1,.03): show('differences g(k)-g(k-1), H=0, e=%g'%e,ladder(np.diff(g),e),'90')
s=rng.choice([-1.,1.],size=1<<24)
for e in (1,.5,.1,.01): show('coin toss of 2-e,2+e: e=%g'%e,ladder(s,e),'60')
p=np.empty(1<<24); h=s[:1<<23]; p[::2]=h; p[1::2]=-h
for e in (1,.5,.1): show('same parts, tossed as pairs: e=%g'%e,ladder(p,e),'90')
show('coin toss e=.01 run backwards',ladder(s[::-1],.01),'60')
show('coin toss e=.01 at the other edge T=-2 (mirror T->-T)',ladder(s,.01,-4),'180-60=120')
print('off the merge: white wobble, lift mu; Airy road versus run')
from scipy.special import airy
e=.01; S=(e*e/2)**(1/3); f=np.concatenate([g,rng.normal(size=1<<24)])
for x in (-4,-2,-1,-.5,0,.5,1,2,3):
    a,ap,b,bp=airy(x); O=S*(ap+1j*bp)/(a+1j*b)
    r=ladder(f,e,x*S*S); print('x=%5.1f'%x,'run angle %.2f +- %.2f'%r[2:],' Airy %.2f'%abs(np.degrees(np.angle(O))),' stretch %.4e / %.4e'%(r[0],O.real))
