# SCRIPT: s3_rows
# closed rings, then open rows (odd = END room odd), then the control where size is held stiff by hand (can order)
exec(open('s2_sheet2.py').read()); import sys
if sys.argv[1]=='rows':
    for n,per in ((4,8000),(8,5000),(16,2500),(32,1200),(64,600)): report('ring',n,1,100,.05,nb=20,per=per,th=1500,ts=(10,14,18))
    L.setopen(1)
    for n,per in ((4,8000),(8,5000),(16,2500),(32,1200)): report('open row',n,1,120,.05,nb=20,per=per,th=1500,ts=(14,20,26),s=6)
    report('open sheet, corner odd',8,8,100,.05,nb=20,per=500,th=1500,ts=(10,14,18))
else:
    for l,per in ((3,3000),(4,2000),(6,1000),(8,600)): report('CONTROL stiff size R2=3',l,l,100,.02,h=3.,R2=3.,nb=16,per=per,th=3000,ts=(8,16,24),s=8)
