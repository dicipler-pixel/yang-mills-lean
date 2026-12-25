# SCRIPT: SIXTEEN_POINTS
# Checks SIXTEEN_POINTS.md from scratch. Needs numpy. About one to two minutes.
# Why each check proves its claim:
#  1. D is the smallest edge count over all 2^15 re-signings, N the odd triples.
#     So h(16) <= N/D for the graph below, with nothing assumed.
#  2. Every staircase graph on 16 points is listed. In order of N/edges, the first
#     one that is already cut-minimal is the best staircase. No sampling.
#  3. The heap family is run at 16, 24, ..., 72 and compared with the formula.
import itertools, numpy as np
from fractions import Fraction as F
E='1-2 1-4 1-6 1-10 1-11 2-6 2-7 2-12 2-13 2-15 3-6 3-7 3-10 3-11 3-12 3-13 3-15 4-5 4-7 4-13 4-15 5-6 5-10 5-11 5-12 5-15 6-8 6-9 7-9 7-10 7-11 8-10 8-11 8-15 9-13 9-15 10-13 11-13'
def adj(ed,n):
    A=np.zeros((n,n),int)
    for i,j in ed: A[i,j]=A[j,i]=1
    return A
def odd(A):
    T=np.array(list(itertools.combinations(range(len(A)),3)))
    return int(((A[T[:,0],T[:,1]]+A[T[:,1],T[:,2]]+A[T[:,0],T[:,2]])%2).sum())
def least(A):
    n=len(A); m=np.arange(2**(n-1)); x=[(m>>i)&1 for i in range(n-1)]+[0*m]; t=0*m
    for i,j in itertools.combinations(range(n),2): t=t+(A[i,j]^x[i]^x[j])
    return int(t.min())
A=adj([tuple(map(int,e.split('-'))) for e in E.split()],16)
N,D=odd(A),least(A); w=F(N,D)
print('1. graph on 16 points: N',N,'D',D,'ratio',w,float(w),' Kozlov 2017 bound',F(168,31),float(F(168,31)))
def parts(mx,r):
    if r==0: yield (); return
    for a in range(mx,0,-1):
        for q in parts(a,r-1): yield (a,)+q
def stair(l,n): return adj([(i,l[0]+j) for j in range(len(l)) for i in range(l[j])],n)
n=16; L=[]
for t in range(1,n):
    for a in range(t,n-t+1):              # rows <= columns: the transpose is the same graph
        for r in parts(a,t-1):
            l=(a,)+r
            if sum(l)<=n*n//4: L.append((F(odd(stair(l,n)),sum(l)),l))
L.sort()
best=next((r,l) for r,l in L if least(stair(l,n))==sum(l))
print('2. staircase graphs listed',len(L),' best cut-minimal one',best[0],float(best[0]),best[1],' graph above is lower:',w<best[0])
print('3. heap family')
for p in range(5,21,2):
    t=(p-1)//2; h=[4]*p; h[0]=2; h[t]=h[t+1]=3; k=sum(h)
    S=[[int(abs(i-j)>t) for j in range(p)] for i in range(p)]
    N=sum(h[a]*h[b]*h[c] for a,b,c in itertools.combinations(range(p),3) if (S[a][b]+S[b][c]+S[a][c])%2)
    m=np.arange(2**(p-1)); x=[(m>>i)&1 for i in range(p-1)]+[0*m]; T=0*m
    for i,j in itertools.combinations(range(p),2): T=T+h[i]*h[j]*(S[i][j]^x[i]^x[j])
    D=int(T.min()); e=F(N,D)-F(k,3)
    print('  ',k,N,D,'excess',e,'formula agrees',e==F(16,k*k-16) and D==k*k//8-2,' Kozlov excess',F(4*k,3*(k*k-8)))
