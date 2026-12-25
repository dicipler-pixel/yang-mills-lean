# SCRIPT: a4_memory09
# Toy 1, strong memory: does the 0.45 degree miss at H=0.9 survive other lengths, and what is the exponent where no flip happens?
import numpy as np, math
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a2_angle import real,cx
from a3_glass import fgn
rng=np.random.default_rng(5)
for H in (.9,.97,.1):
    need=90/(1+H)
    for e in (1e-2,1e-4):
        for lg,c in ((15,512),(18,64),(21,8)):
            R=[]
            for _ in range(c):
                f=fgn(rng,H,1<<lg); R.append((real(f,e,3000)+real(-f,e,3000))/2)
            R=np.array(R);m=R.mean(0);a=math.degrees(math.atan2(m[1],m[0]))
            idx=rng.integers(0,c,(400,c));bm=R[idx].mean(1);sd=np.degrees(np.arctan2(bm[:,1],bm[:,0])).std()
            print('H=%.2f e=%.0e length 2^%d x %d pairs: angle %.3f +- %.3f need %.3f'%(H,e,lg,c,a,sd,need),flush=True)
    s=[]
    for e in (1e-2,1e-3,1e-4): s.append(np.mean([cx(fgn(rng,H,1<<18),1j*e,3000)[0] for _ in range(16)]))
    print('   imaginary e: exponents',np.round(-np.diff(np.log(s))/math.log(10),4),'need %.4f'%(1/(1+H)),flush=True)
