# SCRIPT: C2-BOX-TICK
# Same open box, squares instead of lengths: slowest smooth swing (squared) of a circle on every door, against the length floor 2/n.
import numpy as np
for n in (4,8,16,32,64):
    lam=8*np.sin(np.pi/2/n)**2  # n-1 faces a side, rim held: lowest of the face operator
    print(n,'2/n=%.4f  slowest tick=%.4f  tick*n=%.4f (pi*sqrt2=%.4f)'%(2/n,lam**.5,lam**.5*n,np.pi*2**.5))
