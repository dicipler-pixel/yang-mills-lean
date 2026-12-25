# SCRIPT: SECOND-GOOD-TURN-09
# The angle sweep of TURNS-IN-A-BALL-04 showed a second good turn near 143 degrees. Look at the exact cousins of the norm-5 turn.
import numpy as np
src=open('../5_balls/turns_in_a_ball_04.py').read().split("B=2*np.sqrt(5)")[0]; exec(src)
B=2*np.sqrt(5); js=np.arange(1,91)/2; eps=1e-9
for nm,c in (('arccos(-3/5), quaternion 1+2u, norm 5',-3/5),('arccos(3/5), 2+u, norm 5',3/5),('arccos(-4/5), 1+3u, norm 10',-4/5),('arccos(4/5), 3+u, norm 10',4/5),('143.6 deg, no small quaternion',np.cos(np.radians(143.6))),('arccos(-5/13), 2+3u, norm 13',-5/13),('arccos(-15/17), 1+4u, norm 17',-15/17)):
    v=np.array([np.abs(np.linalg.eigvalsh(A(j,np.arccos(c)))).max() for j in js]); I=(js%1==0)
    print('%-42s %8.4f deg | whole j: worst %.5f at %s | half j: worst %.5f at %s | above 2sqrt5=%.5f: %d of 90'%(nm,np.degrees(np.arccos(c)),v[I].max(),js[I][v[I].argmax()],v[~I].max(),js[~I][v[~I].argmax()],B,(v>B+eps).sum()))
