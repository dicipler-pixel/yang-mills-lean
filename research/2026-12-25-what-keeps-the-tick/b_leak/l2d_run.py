# SCRIPT: l2d_run.py  the rest of the kicked row runs
import time
from l2c_echo import *
t=time.time(); p=np.pi/4
print('no tilt (solvable) r 3..6',[tk(.7,.9,0.,r,0.) for r in range(3,7)],flush=True)
print('leak g by hand, r=3,4,5,6 at k=0'); 
for g in (0,.001,.01,.03,.1,.3): print(g,[tk(.7,.9,.8,r,0.,g) for r in (3,4,5,6)],flush=True)
print('gentler kicks s*(.7,.9,.8): widths 4..7, k=0 | k=pi/4')
for s in (.7,.5,.3): print(s,[tk(.7*s,.9*s,.8*s,r,0.) for r in (4,5,6)],[tk(.7*s,.9*s,.8*s,r,p) for r in (4,5,6)],round(time.time()-t),flush=True)
print('special point J=hx=pi/4, hz .5: r 3..6, k=0,pi/2,pi',[[tk(p,p,.5,r,k) for r in (3,4,5,6)] for k in (0,2*p,4*p)],round(time.time()-t),flush=True)
print('r=8 k=0',tk(.7,.9,.8,8,0.),round(time.time()-t),flush=True)
