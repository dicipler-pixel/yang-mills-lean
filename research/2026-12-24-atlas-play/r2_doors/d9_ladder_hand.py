# SCRIPT: d9_ladder_hand.py
# Doors clock, shift^d on C^r. Signed phase of rank k: phi_k = kd/r minus nearest whole (saw value).
# Ladder of 3_knots: rung(j+1)=T_j rung(j)-rung(j-1), r/d=[T1,...,Tn]. Claims: (1) rung ranks carry the falling phases r_j/r;
# (2) 12 * sum_k saw(k/r) saw(kd/r) - (d+d')/r = sum(T-3), the hand.
from fractions import Fraction as F
from math import gcd
def saw(x): x=x-(x.numerator//x.denominator); return F(0) if x==0 else x-F(1,2)
n=b1=b2=b3=0;zero=[]
for r in range(2,90):
    for d in range(1,r):
        if gcd(r,d)>1: continue
        a,b=r,d;T=[];k0,k1=0,1;ok=True
        while b:
            ok&=(k1*d-b)%r==0
            t=-(-a//b);T.append(t);a,b=b,t*b-a;k0,k1=k1,t*k1-k0
        ok&= k1==r
        s=sum(saw(F(k,r))*saw(F(k*d,r)) for k in range(1,r));di=pow(d,-1,r) if r>1 else 0
        n+=1;b1+=not ok;b2+= 12*s-F(d+di,r)!=sum(t-3 for t in T)
        same=sorted(min(k*d%r,-k*d%r) for k in range(1,r))
        if s==0: zero.append((r,d)); b3+=(d*d+1)%r!=0
print('door pairs',n,'rung law misses',b1,'hand law misses',b2);print('weighted phase zero at',zero[:12],'all with d*d = -1 mod r:',b3==0)
for r,d in((3,1),(5,2),(8,3),(8,5)): print((r,d),'floors/4pi by rank',[str(min(F(k*d%r,r),1-F(k*d%r,r))) for k in range(1,r)],'12s',12*sum(saw(F(k,r))*saw(F(k*d,r)) for k in range(1,r)))
