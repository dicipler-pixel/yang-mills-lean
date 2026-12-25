# SCRIPT: q2_tube.py
# Two SHORT loops. Column = 2 x 2 rooms closed by doors a and b; columns stacked L long, ends open.
# plain (1,1); one door (z,1); agreeing (z,z); disagreeing (z,x). Matrix product code, spin one-half rooms.
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,time,numpy as np
from q1_ed import tube,levels
from dmrg import lev
book=float(sys.argv[1])
def opentube(L,a,b):
    N,B=tube(L,a,b,'1');return N,[q for q in B if not (L>2 and abs(q[0]//4-q[1]//4)>1)]
for a,b in (('1','1'),('z','1'),('z','z'),('z','x')):
    for L in (1,2,3,4,6,8):
        t=time.time();N,B=opentube(L,a,b)
        if L==2:B=B[:]  # two columns: doubled bond in the periodic builder, keep one copy
        if L==2:
            seen=set();C=[]
            for q in B:
                k=(min(q[:2]),max(q[:2]))
                if k[0]//4!=k[1]//4:
                    if k in seen: continue
                    seen.add(k)
                C.append(q)
            B=C
        if N<=12:e=levels(N,B,J=book,k=6);tr=0
        else:e,tr=lev(N,B,J=book,k=4,chi=70,sweeps=7)
        print('book %+d doors %s,%s L%d E0/N %.5f'%(book,a,b,L,e[0]/N),np.round(e[1:]-e[0],5),'trunc %.0e  %.0fs'%(tr,time.time()-t),flush=True)
