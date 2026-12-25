# SCRIPT: R2C_G1_EXIT_IS_A_TRIANGLE  level phases as marks on a circle: exit of the disk against the first odd triangle
from w_lib import *
import itertools as I
mp.dps=45; v,w=mpf('.5'),mpf(1)
def stats(ph):
    k=len(ph); p=sorted(float(x)%(2*float(pi)) for x in ph); P=float(pi)
    neg=[[1 if abs(a-b)>P else 0 for b in p] for a in p]
    N=sum(neg[a][b]^neg[b][c]^neg[a][c] for a,b,c in I.combinations(range(k),3))
    c=sum(neg[i][j] for i in range(k) for j in range(i)); D=c;f=[0]*k
    for i in range(k):
        c+=sum(1-2*(neg[i][j]^f[j]) for j in range(k) if j!=i); f[i]=1; D=min(D,c)
    return N,D
print('raw levels of a 14-cell block, filter 1e-9')
for m,gs in (('.4',['.1','.1690','.1693','.2','.25','.2715','.2718','.35','.45']),('0',['.4','.474','.4745','.49'])):
    for g in gs:
        ev=[e for e in levels(block(v,w,mpc(mpf(m),mpf(g)),14)) if abs(e.real)<9*log(10)]
        ph=[e.imag for e in ev]; out=sum(cos(x)<0 for x in ph); N,D=stats(ph)
        print(' m=%s gamma=%s levels %d  past the rim %d  odd triangles N=%d  best cut D=%d  max|phase|/pi=%s'%(m,g,len(ph),out,N,D,nstr(max(map(abs,ph))/pi,6)),flush=True)
