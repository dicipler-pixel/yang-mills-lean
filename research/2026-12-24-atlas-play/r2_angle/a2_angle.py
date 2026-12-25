# SCRIPT: a2_angle
# Toys 1 and 2 rebuilt. Kick laws, off-axis wobble (complex e), size constants, a chance-free row.
import numpy as np, ctypes, subprocess, math, os
os.makedirs('/tmp/r2a',exist_ok=True)
open('/tmp/r2a/k.c','w').write(r'''
#include <math.h>
#include <complex.h>
void real_(const double*f,long n,long b,double e,double*r0,double*o){double r=*r0;double s=0;long c=0;
 for(long k=0;k<n;k++){r=2+e*f[k]-1/r;if(k>=b){s+=log(fabs(r));c+=r<0;}}*r0=r;o[0]=s/(n-b);o[1]=M_PI*c/(n-b);}
void cplx_(const double*f,long n,long b,double er,double ei,double*o){double complex r=1+1e-3*(er>0?1:1),e=er+I*ei;double s=0,a=0;
 for(long k=0;k<n;k++){r=2+e*f[k]-1/r;if(k>=b){s+=log(cabs(r));double t=carg(r*cexp(-I*(carg(e)-M_PI/2)))+(carg(e)-M_PI/2);a+=t;}}o[0]=s/(n-b);o[1]=a/(n-b);}
''')
subprocess.check_call(['gcc','-O3','-march=native','-shared','-fPIC','-o','/tmp/r2a/k.so','/tmp/r2a/k.c','-lm'])
L=ctypes.CDLL('/tmp/r2a/k.so'); P=ctypes.POINTER(ctypes.c_double)
def real(f,e,b=0,r=1.3):
    f=np.ascontiguousarray(f,float);o=np.zeros(2);r0=ctypes.c_double(r)
    L.real_(f.ctypes.data_as(P),ctypes.c_long(len(f)),ctypes.c_long(b),ctypes.c_double(e),ctypes.byref(r0),o.ctypes.data_as(P));return o
def cx(f,e,b=0):
    f=np.ascontiguousarray(f,float);o=np.zeros(2);L.cplx_(f.ctypes.data_as(P),ctypes.c_long(len(f)),ctypes.c_long(b),ctypes.c_double(e.real),ctypes.c_double(e.imag),o.ctypes.data_as(P));return o
def stable(rng,a,b,n):
    V=rng.uniform(-np.pi/2,np.pi/2,n);W=rng.exponential(size=n)
    if a==1: return np.tan(V)
    t=b*np.tan(np.pi*a/2);B=np.arctan(t)/a;S=(1+t*t)**(1/(2*a))
    return S*np.sin(a*(V+B))/np.cos(V)**(1/a)*(np.cos(V-a*(V+B))/W)**((1-a)/a)
if __name__=='__main__':
    rng=np.random.default_rng(7); G=math.gamma
    print('A. angle and size from the exact solution, free of any fitted number')
    for a,b,e in [(2,0,1e-3),(1.5,0,1e-3),(1.5,1,1e-3),(1.5,-1,1e-3),(1.2,.6,1e-4),(1,0,1e-3),(.75,0,1e-3),(.75,-.4,1e-4),(.5,0,1e-4),(.5,-1,1e-4)]:
        o=np.array([real(stable(rng,a,b,2_000_000),e,20000) for _ in range(24)]); m=o.mean(0)
        t=b*math.tan(math.pi*a/2) if a!=1 else 0; nu=1/(1+a)
        size=nu**(2*nu)*G(1-nu)/G(1+nu)*(e**a*math.sqrt(1+t*t))**nu; ang=(90*a-math.degrees(math.atan(t)))*nu
        A=np.degrees(np.arctan2(o[:,1],o[:,0]))
        print('index %.2f hand %+.1f e %.0e  angle %.3f +- %.3f exact %.3f | size %.6f +- %.6f exact %.6f'%(a,b,e,math.degrees(math.atan2(m[1],m[0])),A.std()/24**.5,ang,math.hypot(*m),np.hypot(o[:,0],o[:,1]).std()/24**.5,size))
    print('B. turn e off the real line: phase of the rate must be (90-phi)/(1+H), no flip anywhere')
    for name,mk,H in [('gauss',lambda:rng.standard_normal(2_000_000),.5),('coin',lambda:rng.choice([-1.,1.],2_000_000),.5),('cauchy',lambda:stable(rng,1,0,2_000_000),1.)]:
        for ph in (90,60,30,10):
            e=(1e-3)*np.exp(1j*np.radians(ph)); o=np.mean([[*cx(f,e,20000)] for f in (mk() for _ in range(6))],0); 
            print('  %-6s e angle %2d: rate phase %.3f predicted %.3f size %.6f'%(name,ph,math.degrees(math.atan2(o[1],o[0])),-(90-ph)/(1+H),math.hypot(*o)))
    print('C. chance-free row: Rudin-Shapiro signs, ledger ~ sqrt(n), exactly self-similar only under x4')
    n=1<<24; k=np.arange(n,dtype=np.int64); x=k&(k>>1); 
    for s in (32,16,8,4,2,1): x=x^(x>>s)
    f=1.-2.*(x&1); tot=[]
    M=24
    for j in range(M):
        e=2e-4*2**(3*j/M)   # one full period: length x4 is e x 4^(3/2)=8
        o=real(f,e,2000); tot.append((e,o[0],o[1]))
    tot=np.array(tot); ang=np.degrees(np.arctan2(tot[:,2],tot[:,1]))
    print('  angle over one period of e: min %.2f max %.2f mean %.3f  (mean predicted 60)'%(ang.min(),ang.max(),ang.mean())); print('  ',np.round(ang,2))
    ls=np.log(np.hypot(tot[:,1],tot[:,2])); print('  size climbs over the period by exponent %.4f'%((ls[-1]-ls[0])/(np.log(tot[-1,0]/tot[0,0]))))
