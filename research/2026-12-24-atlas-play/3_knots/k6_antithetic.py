# SCRIPT: K6_ANTITHETIC
# K4 memory runs again, all H, each wobble f paired with -f (same law), many independent copies.
import re
src=open('k4_rough.py').read().split("n=1<<22")[0]
exec(src)
import sys
n=1<<19; e=1e-3
for H,e in ((.1,1e-2),(.25,1e-2),(.5,1e-2),(.6,1e-3),(.75,1e-3),(.9,1e-3),(.9,1e-4),(.97,1e-3)):
    G=[];W=[]
    for _ in range(96):
        f=fgn(H,n); a=ladder(f,e,nb=1); b=ladder(-f,e,nb=1); G.append((a[0]+b[0])/2);W.append((a[1]+b[1])/2)
    G=np.array(G);W=np.array(W); J=[np.degrees(np.arctan2(np.delete(W,i).mean(),np.delete(G,i).mean())) for i in range(96)]
    print('H=%.2f e=%g angle %.2f +- %.2f predicted %.2f'%(H,e,np.degrees(np.arctan2(W.mean(),G.mean())),np.std(J)*math.sqrt(95),90/(1+H)),flush=True)
# pairs (trefoil,fig8) tossed: generic start, T=1 and 3
s=rng.choice([-1.,1.],size=1<<23); p=np.empty(1<<24); p[::2]=s;p[1::2]=-s
for e in (.999,.9999): show('trefoil/fig8 tossed as pairs e=%g'%e,ladder(p,e),'90 (small e only)')
