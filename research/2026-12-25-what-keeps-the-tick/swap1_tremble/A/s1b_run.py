# SCRIPT: s1b_run
exec(open('s1_run.py').read().split('r2=[(0,1)]')[0])
r3=[(0,1),(1,2)]; tri=r3+[(0,2)]; r4=r3+[(2,3)]
for p in ((1,1,0),(1,0,1),(1,1,1)): show('row3',r3,p,4,1.1,3)
for K in (4,6):
    for p in ((0,0,0),(1,0,0)): show('allpairs3',tri,p,K,1.26,9 if sum(p)==0 else 3)
show('allpairs3',tri,(0,0,0),8,1.26,5)
for p in ((0,0,0,0),(1,0,0,0),(0,1,0,0),(1,0,0,1),(1,1,0,0),(1,1,1,1)): show('row4',r4,p,4,1.1,4)
