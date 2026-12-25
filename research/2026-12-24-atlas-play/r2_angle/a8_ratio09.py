# SCRIPT: a8_ratio09
# Follow-up to a6 part G: p=.9 at deeper colours (ratio of turns must be 9).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, math
from a3_glass import glass
rng=np.random.default_rng(99)
R=[]
for _ in range(40):
    s=np.where(rng.random(6_000_000)<.9,1.,-1.)*math.log(5); R.append([glass(s,.12/5**(j/2))[1] for j in range(1,5)])
R=np.array(R); i=rng.integers(0,len(R),(400,len(R)))
for j in range(3): print('phi %.4f ratio %.3f +- %.3f need 9'%(.12/5**((j+1)/2),R[:,j].mean()/R[:,j+1].mean(),np.std(R[i,j].mean(1)/R[i,j+1].mean(1))))
