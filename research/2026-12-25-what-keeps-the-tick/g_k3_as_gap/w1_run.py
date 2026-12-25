# SCRIPT: W1-RUN
# Tight webs. Output kept in w1_run2.out. Rows with q=2 or 3 have free flat directions; the one-vector solver cannot be trusted there (see w1_dense_check).
import sys,time; sys.path.insert(0,'.'); from w1_tight_webs import *
for q,cs in ((5,(2,3)),(7,(2,))):
    for c in cs:
        d0,d1=web(q,c); r=tick2(d0,d1); print('tight q=%d c=%d points %d doors %d triangles %d | per door %.2f zero %d floor %.8f forced %.8f'%(q,c,d0.shape[1],d0.shape[0],d1.shape[0],*r[:3],q-2*q**.5),flush=True)
