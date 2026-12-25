# SCRIPT: s1_run
exec(open('s1_few_rooms.py').read())
def show(name,edges,pars,K,w,k):
    t=time.time(); o,d=levels(edges,pars,K,w,k); print(name,'odd rooms',[i for i,p in enumerate(pars) if p],'K',K,'dim',d,' '.join(f'{e:.5f}(L{l:g})' for e,l in o),f'{time.time()-t:.0f}s',flush=True); return o
r2=[(0,1)]
for K in (6,10,14):
    for p in ((0,0),(1,0),(1,1)): show('row2',r2,p,K,1.0,8 if p==(0,0) else 5)
r3=[(0,1),(1,2)]; tri=r3+[(0,2)]
for K in (4,6,8):
    for p in ((0,0,0),(1,0,0),(0,1,0)): show('row3',r3,p,K,1.1,7 if sum(p)==0 else 4)
for p in ((1,1,0),(1,0,1),(1,1,1)): show('row3',r3,p,6,1.1,4)
for K in (4,6,8):
    for p in ((0,0,0),(1,0,0)): show('allpairs3',tri,p,K,1.26,7 if sum(p)==0 else 4)
