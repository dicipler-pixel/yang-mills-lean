# SCRIPT: R2C_W5_WALL_RAW  raw levels beside the wall, v=.5 w=1 gamma=.8, block size changed
from w_lib import *
mp.dps=40
for m,L in (('.2',10),('.2',20),('.1',20)):
    M=mpc(mpf(m),mpf('.8')); D,om,_,_=formula(mpf('.5'),mpf(1),M)
    ev=[e for e in levels(block(mpf('.5'),mpf(1),M,L)) if abs(e.real)<16]
    miss=0
    for e in ev: miss=max(miss,min(abs(mpc((s*e-j*D-om).real,((s*e-j*D-om).imag+pi)%(2*pi)-pi)) for s in(1,-1) for j in range(-9,10)))
    print('m=%s cells %d levels in window %d worst miss %s | 2pi/Delta %s Re omega/Delta %s'%(m,L,len(ev),nstr(miss,3),nstr(2*pi/D,7),nstr((om/D).real,6)),flush=True)
