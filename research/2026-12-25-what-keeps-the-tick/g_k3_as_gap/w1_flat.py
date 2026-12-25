# SCRIPT: W1-FLAT
import sys; sys.path.insert(0,'.'); from w1_tight_webs import *
for dim,Ls in ((2,(6,12,24,40)),(3,(4,6,8,10))):
    for L in Ls:
        d0,d1=flat(L,dim); r=tick2(d0,d1,m=14); print('flat dim %d L=%d doors %d triangles %d | per door %.2f zero %d floor %.5f per tri %.5f  L^2*floor %.3f'%(dim,L,d0.shape[0],d1.shape[0],*r[:3],r[2]/r[0],r[2]*L*L),flush=True)
