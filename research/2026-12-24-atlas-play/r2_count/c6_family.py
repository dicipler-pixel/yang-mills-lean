# SCRIPT: R2C_06_FAMILY  the family heaps (2, 4.., 3, 3, 4..) on the (2t+1)-gon, k=8t : D=k^2/8-2, 3N-kD=6
import sympy as sp
x=sp.symbols('x'); c=lambda a:a*(a-1)/2
S=(x/2-2)*(c(x-2)+c(x-1)+c(x)+c(x+1))+3*c(x-1)+3*c(x)+c(x+1)+c(x-2)
N=2*x*(2*x-1)*(2*x-2)/6-S; D=x*x/2-2
print('x=k/2; 3N-kD =',sp.simplify(3*N-2*x*D),'; excess N/D-k/3 =',sp.factor(sp.simplify(N/D-2*x/3)))
import itertools
def direct(t):
    n=2*t+1; h=[4]*n; h[0]=2; h[t]=h[t+1]=3; lab=[i for i in range(n) for _ in range(h[i])]; k=len(lab)
    neg=[[1 if abs(a-b)>t else 0 for b in lab] for a in lab]
    N=sum(neg[i][j]^neg[j][l]^neg[i][l] for i,j,l in itertools.combinations(range(k),3))
    cost=sum(neg[i][j] for i in range(k) for j in range(i)); D=cost; f=[0]*k
    for i in range(k):
        cost+=sum(1-2*(neg[i][j]^f[j]) for j in range(k) if j!=i); f[i]=1; D=min(D,cost)
    # independent check of D at k=16 over all gauges
    if k==16:
        P=[(i,j) for i in range(k) for j in range(i) if neg[i][j]]
        rows=[sum(neg[i][j]<<j for j in range(k)) for i in range(k)]
        E=min(sum(bin((rows[i]^(((1<<k)-1) if g>>i&1 else 0)^g)&((1<<i)-1)).count('1') for i in range(k)) for g in range(1<<15))
        print('  k=16 all 32768 gauges: D =',E)
    return k,N,D,3*N-k*D
for t in (1,2,3,4,8): print(direct(t))
