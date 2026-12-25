# SCRIPT: STEP-SIGNS-03
# The slowest swing on a long row of unit stretches with a face at every joint. Only the SIGN of each face is changed.
# a_{n+1} = a_n q^{sigma_n}: all + is the tree going out. Both ends clamped. Vectorised zero counting (Sturm).
import numpy as np
def lowest(S,q,ends=(0,0)):
    # S: (samples, N) of sigma; returns lowest k with both ends clamped (0) or open (1) skipping the constant zero swing
    ns,N=S.shape; lo=np.full(ns,-80.0); hi=np.full(ns,np.log(np.pi)); F=q**(-S.astype(float))
    for _ in range(60):
        mid=(lo+hi)/2; k=np.exp(mid); c,s=np.cos(k),np.sin(k)
        u=np.zeros(ns) if ends[0]==0 else np.ones(ns); v=1-u; nz=np.zeros(ns)
        for e in range(N+1):
            ph=np.arctan2(v,u); eps=0 if (e or ends[0]) else 1e-12
            nz+=np.floor((k-ph-np.pi/2)/np.pi)-np.floor((eps-ph-np.pi/2)/np.pi)
            u,v=u*c+v*s,-u*s+v*c
            if e<N: v=v*F[:,e]
            m=np.hypot(u,v); u/=m; v/=m
        big=nz>=1; hi=np.where(big,mid,hi); lo=np.where(big,lo,mid)
    return np.exp(hi)
q=5.; G=(q-1)/(q+1); kw=np.arcsin(G); print('wall',kw)
for N in (10,40,160,640):
    up=np.ones((1,N)); alt=np.tile([1,-1],N//2)[None]; mid=up.copy(); mid[0,:N//2]=-1
    rows={'all up':up,'all down':-up,'alternate':alt,'down then up (valley)':mid,'up then down (hill)':-mid,'no faces':0*up}
    for l in (1,2,3,5):
        x=up.copy(); x[0,N//2:N//2+l]=0; rows['up, %d faces taken out in the middle'%l]=x
    for l in (1,2,3):
        x=up.copy(); x[0,N//2:N//2+l]=-1; rows['up, %d faces turned over in the middle'%l]=x
    print('N=%d'%N,{k:round(float(lowest(v,q)[0]),7) for k,v in rows.items()})
rng=np.random.default_rng(3)
print('random signs, share p up: median slowest swing over 60 rows; slope of ln k against ln N; expected -1/(2 mu), mu=ln(p/(1-p))/ln q')
for p in (1.0,.95,.9,.8,.65,.5):
    Ns=[50,100,200,400,800,1600]; med=[]
    for N in Ns: med.append(np.median(lowest(np.where(rng.random((60,N))<p,1,-1),q)))
    sl=np.polyfit(np.log(Ns[2:]),np.log(med[2:]),1)[0]; mu=np.log(p/(1-p))/np.log(q) if .5<p<1 else np.nan
    print('p=%.2f'%p,['%.3e'%m for m in med],'slope %.3f'%sl,'expected %.3f'%(-1/(2*mu)))
