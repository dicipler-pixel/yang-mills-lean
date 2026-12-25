# SCRIPT: K1_TWO_RULERS
# Integer ladders t(k+1)=T_k t(k)-t(k-1). Checks, exactly:
#  (A) closed real ladder: sum(T-2) = sum over unflipped edges E-/|dd'|  minus sum over flipped edges E+/|dd'|
#  (B) sum(T-3) = Psi(A) - 6*(flips per period), Psi from Dedekind sums (independent road)
#  (C) classes of a fixed trace split by hand Psi
#  (D) mirror ladder; (E) triangulated polygons
import random, math
from fractions import Fraction as F
from collections import Counter
random.seed(3)
def mul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def M(T): return (T,-1,1,0)
def prod(w):
    A=(1,0,0,1)
    for T in w: A=mul(M(T),A)
    return A
def ded(h,k):
    s=F(0)
    for i in range(1,k):
        s+=(F(i,k)-F(1,2))*(F(h*i%k,k)-F(1,2)) if h*i%k else 0
    return s
def dedf(h,k):   # reciprocity, fast
    h%=k
    if k==1 or h==0: return F(0)
    return F(-1,4)+(F(h,k)+F(k,h)+F(1,h*k))/12-dedf(k,h)
assert all(ded(h,k)==dedf(h,k) for k in range(2,40) for h in range(1,k) if math.gcd(h,k)==1)
def Psi(A):
    a,b,c,d=A
    if c==0: return F(b,d)
    s=1 if c>0 else -1
    sg=0 if a+d==0 else (1 if c*(a+d)>0 else -1)
    return F(a+d,c)-12*s*dedf(d,abs(c))-3*sg
def flips(w,per=3000):
    # flips of sign per period, long run, exact integers replaced by projective floats
    x,y=0.7312,0.4177; n=0
    for p in range(per):
        for T in w:
            x,y=T*x-y,x
            if (x<0)!=(y<0): n+=1
            m=max(abs(x),abs(y)); x/=m;y/=m
    return n/per
print('(B) random integer ladders, entries -1..6')
kinds=Counter();bad=0;worst=0
for _ in range(1500):
    w=[random.randint(-1,6) for _ in range(random.randint(1,9))]
    A=prod(w); t=abs(A[0]+A[3])
    kind='turn' if t<2 else 'merge' if t==2 else 'stretch'
    if kind=='merge': kinds['merge(skipped)']+=1; continue
    lhs=sum(w)-3*len(w); P=Psi(A) if kind=='stretch' else 0
    d=abs(lhs-(float(P)-6*flips(w,600))); worst=max(worst,d); kinds[kind]+=1
    if d>0.05: bad+=1
print(dict(kinds),'failures',bad,'worst gap (finite-run rounding)',round(worst,4))
print('(A) books ledger on closed hyperbolic ladders')
wmax=0
for _ in range(400):
    w=[random.uniform(-3,5) for _ in range(random.randint(2,9))]
    A=prod(w); t=A[0]+A[3]
    if abs(t)<=2.05: continue
    lam=(t+math.copysign(math.sqrt(t*t-4),t))/2
    v=(A[1],lam-A[0]) if abs(A[1])>1e-9 else (lam-A[3],A[2])
    x,y=v; L=0
    for T in w:
        z=T*x-y
        # edge between x and z
        em=(abs(z)-abs(x))**2/abs(x*z); ep=(abs(z)+abs(x))**2/abs(x*z)
        L+= em if x*z>0 else -ep
        x,y=z,x
    wmax=max(wmax,abs(L-sum(w)+2*len(w))/(1+abs(L)))
print('max relative gap',wmax)
print('(C) same trace, different hand')
def classes(t):
    out={}
    def rec(word,A):
        for c in range(1,t):
            B=mul(A,(1,c,0,1))
            if B[0]+B[3]>t: break
            for d in range(1,t):
                C=mul(B,(1,0,d,1))
                if C[0]+C[3]>t: break
                w=word+((c,d),)
                if C[0]+C[3]==t:
                    k=min(w[i:]+w[:i] for i in range(len(w)))
                    out[k]=(sum(a-b for a,b in w),Psi(C))
                else: rec(w,C)
    rec((),(1,0,0,1)); return out
for t in (3,4,5,6,7,18,34,47,123):
    cl=classes(t)
    assert all(h==P for h,P in cl.values()) , t
    print(t,'classes',len(cl),'hands',sorted(Counter(int(h) for h,_ in cl.values()).items()))
print('trace 34 classes',{k:int(v[0]) for k,v in classes(34).items()})
cat=(17,24,12,17)
print('Catalan upper block [[17,24],[12,17]] Psi =',Psi(cat),'; M(6)^2 Psi =',Psi(prod([6,6])),'; M(34) Psi=',Psi(prod([34])),'; cat map^5 Psi=',Psi(prod([3]*5)),' Q: M(123)',Psi(prod([123])))
print('(D) mirror ladder of constant T is (3,2^(T-3))')
for T in range(4,13):
    m=[3]+[2]*(T-3); A=prod([T]);B=prod(m)
    print(T,'steps',len(m),'trace',A[0]+A[3],B[0]+B[3],'Psi',Psi(A),Psi(B),'reverse Psi',Psi(prod(m[::-1])))
print('(E) triangulated polygons')
for n in (3,4,6,12,100,1000,5000):
    T=[1,1,1]
    while len(T)<n:
        i=random.randrange(len(T)); T[i]+=1; T[(i+1)%len(T)]+=1; T.insert(i+1,1)
    A=prod(T); x,y=1,0;big=0;fl=0
    for a in T:
        x,y=a*x-y,x; big=max(big,abs(x)); fl+= x*y<0
    print(n,'mean T',round(sum(T)/n,4),'sum(3-T)',3*n-sum(T),'M=',A,'largest rung ~10^%.1f'%(len(str(big))-1))
