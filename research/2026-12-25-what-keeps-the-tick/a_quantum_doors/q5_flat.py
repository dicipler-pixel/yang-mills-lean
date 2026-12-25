# SCRIPT: q5_flat.py  tops that want to agree (E-, spin one-half), narrow side 2, short half z, long half x: count the levels that sit at the bottom
import numpy as np
from q1_ed import sheet,levels
for W,Ls in ((2,(4,5,6)),(3,(3,4))):
    for L in Ls:
        e=levels(*sheet(W,L,'z','x'),J=-1.,k=min(40,4*W*L));d=e-e[0]
        print('W',W,'L',L,'rooms',W*L,'levels under 0.05:',(d<.05).sum(),'under 0.2:',(d<.2).sum(),np.round(d[:4*W*L:max(1,W*L//3)],5),'wall cost',round(e[0]+.5*W*L,5),flush=True)
print('one flip rule 1-cos(pi/W): agree door short z only')
for W,L in ((2,6),(3,5),(4,4),(5,3),(6,3)): 
    if W*L<=18:
        e=levels(*sheet(W,L,'z','1'),J=-1.,k=6);print(W,L,np.round(e-e[0],5),1-np.cos(np.pi/W),flush=True)
