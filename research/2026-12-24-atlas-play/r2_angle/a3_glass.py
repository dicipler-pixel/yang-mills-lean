# SCRIPT: a3_glass
# Glue: the angle at the merge read on the random stack of glass faces (1_light toy 2) and on the biased row (5_balls toy 3).
import numpy as np, ctypes, subprocess, math, os
os.makedirs('/tmp/r2a',exist_ok=True)
open('/tmp/r2a/g.c','w').write(r'''
#include <math.h>
void glass(const double*t,long n,long b,double phi,double*o){double y=0.3,c=cos(phi),si=sin(phi),s=0,st=0;long f=0;
 for(long k=0;k<n;k++){double d=c-y*si;y=(y*c+si)/d;y*=exp(-t[k]);if(k>=b){s+=log(fabs(d));st+=t[k]/2;f+=d<0;}}
 o[0]=(s+st)/(n-b);o[1]=M_PI*f/(n-b);}
''')
subprocess.check_call(['gcc','-O3','-march=native','-shared','-fPIC','-o','/tmp/r2a/g.so','/tmp/r2a/g.c','-lm'])
L=ctypes.CDLL('/tmp/r2a/g.so');P=ctypes.POINTER(ctypes.c_double)
def glass(t,phi,b=20000):
    t=np.ascontiguousarray(t,float);o=np.zeros(2);L.glass(t.ctypes.data_as(P),ctypes.c_long(len(t)),ctypes.c_long(b),ctypes.c_double(phi),o.ctypes.data_as(P));return o
def fgn(rng,H,n):
    k=np.arange(n+1.);g=.5*((k+1)**(2*H)-2*k**(2*H)+abs(k-1)**(2*H));c=np.concatenate([g,g[-2:0:-1]])
    lam=np.fft.rfft(c).real.clip(0);w=np.fft.rfft(rng.standard_normal(2*n));return np.fft.irfft(w*np.sqrt(lam),2*n)[:n]
if __name__=='__main__':
    rng=np.random.default_rng(11)
    tau=2*math.atanh(.5)
    print('A. ledger, random signs g=1/2: colour mean of stretch x2 (needs 0.287682)')
    t=tau*rng.choice([-1.,1.],1_000_000); ph=(np.arange(48)+.5)/48*np.pi
    print('  %.5f'%(2*np.mean([glass(t,p)[0] for p in ph])),' turn mean/pi',np.round(np.mean([glass(t,p)[1] for p in ph])/np.pi,4))
    print('B. fair signs: angle x ln(1/phi) and slope of cot(angle) against ln(1/phi), needs 2/pi=0.6366')
    X=[];Y=[]
    for lp in (10,20,40,80,160):
        o=np.mean([glass(tau*rng.choice([-1.,1.],4_000_000),math.exp(-lp)) for _ in range(8)],0);a=math.atan2(o[1],o[0]);X.append(lp);Y.append(1/math.tan(a))
        print('  ln(1/phi)=%d angle %.3f  angle*ln %.2f'%(lp,math.degrees(a),math.degrees(a)*lp))
    print('  slopes',np.round(np.diff(Y)/np.diff(X),4))
    print('C. steps with memory (Gaussian, ledger roughness H): slope of cot(angle), needs (2/pi) H/(1-H)')
    for H in (.3,.5,.7):
        X=[];Y=[]
        for lp in (15,30,60,120):
            o=0
            for _ in range(12):
                f=fgn(rng,H,1<<20); o=o+glass(1.0*f,math.exp(-lp))+glass(-1.0*f,math.exp(-lp))
            a=math.atan2(o[1],o[0]);X.append(lp);Y.append(1/math.tan(a))
        print('  H=%.1f'%H,'angles',np.round(np.degrees(np.arctan(1/np.array(Y))),3),'slopes',np.round(np.diff(Y)/np.diff(X),4),'need %.4f'%(2/np.pi*H/(1-H)))
    print('D. biased row, step q=5 with chance p up: theta=ln(p/(1-p))/ln q. angle of what the colour adds = 180 theta')
    q=5.;lz=math.log(q)
    for th in (.2,1/3,.5,.7):
        p=q**th/(1+q**th); As=[];Ts=[];phs=[]
        M=8; base={.2:1e-6,1/3:1e-5,.5:1e-3,.7:3e-3}[th]; g0=(2*p-1)*lz/2
        zz=[]
        for j in range(M):
            phi=base*q**(-j/(2*M)*1.0)  # one period: phi^2 -> phi^2/q
            d=np.zeros(2)
            for _ in range(12):
                s=np.where(rng.random(6_000_000)<p,lz,-lz); o=glass(s,phi); d+=np.array([o[0]-s[20000:].mean()/2,o[1]])
            d/=12; zz.append(d/phi**(2*th))
        zz=np.array(zz); m=zz.mean(0)
        print('  theta %.3f p %.4f resting stretch %.4f; angle over one period %s ; mean angle %.2f need %.1f'%(th,p,g0,np.round(np.degrees(np.arctan2(zz[:,1],zz[:,0])),1),math.degrees(math.atan2(m[1],m[0])),180*th))
