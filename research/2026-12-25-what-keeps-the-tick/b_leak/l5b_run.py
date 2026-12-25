# SCRIPT: l5b_run.py  longer rows
import time
from l5_row_of_swings import *
t=time.time(); print('N, d, D, lowest per room, tick a middle, tick a end, tick b')
for N,d,D,s in ((4,9,7,4),(8,9,7,4),(16,9,7,3),(32,9,7,3)):
    e0,M=dmrg(N,(),d,1.6,D,s); e2=dmrg(N,(0,),d,1.6,D,s)[0]; e1=dmrg(N,(N//2,),d,1.6,D,s)[0]
    b=dmrg(N,(),d,1.6,D,6,[M],1)[0] if N<=16 else float('nan'); print(N,d,D,round(e0/N,5),round(e1-e0,5),round(e2-e0,5),round(b-e0,5),round(time.time()-t),flush=True)
