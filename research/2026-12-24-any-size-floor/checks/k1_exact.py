# SCRIPT: k1_exact -- exact fractions for every constant of parts B and C; own code, nothing imported from the builder
import itertools, math, json, os
from fractions import Fraction as Q
import numpy as np
from collections import defaultdict
C=lambda r:Q(r[0]**2+r[1]**2+r[0]*r[1],3)+r[0]+r[1]
dim=lambda r:(r[0]+1)*(r[1]+1)*(r[0]+r[1]+2)//2
bar=lambda r:(r[1],r[0])
f,fb,one=(1,0),(0,1),(0,0)
# ---- tensor products from weights (Racah-Speiser), all labels
from functools import lru_cache
@lru_cache(None)
def weights(r):
    p,q=r;o=defaultdict(int)          # Gelfand-Tsetlin patterns, top row (p+q,q,0)
    for a in range(q,p+q+1):
        for b_ in range(0,q+1):
            for c in range(b_,a+1):
                w=(c,a+b_-c,p+2*q-a-b_);o[(w[0]-w[1],w[1]-w[2])]+=1
    return dict(o)
def tens(r,s):
    o=defaultdict(int)
    for w,m in weights(r).items():
        a,b_=s[0]+w[0]+1,s[1]+w[1]+1;sg=1
        while a<=0 or b_<=0:
            if a==0 or b_==0 or a+b_==0: sg=0;break
            if a<0: a,b_=-a,a+b_
            else: a,b_=a+b_,-b_
            sg=-sg
        if sg: o[(a-1,b_-1)]+=sg*m
    o={z:m for z,m in o.items() if m};assert sum(m*dim(z) for z,m in o.items())==dim(r)*dim(s) and min(o.values())>0;return o
def q1(r,s): return sum(m*Q(dim(z),dim(r)*dim(s))*abs(C(r)+C(s)-C(z))/2 for z,m in tens(r,s).items())
qb=lambda r,s:(q1(r,s)+q1(r,bar(s)))/2
b=Q(5,24)
assert qb(f,f)==Q(10,27)
# ---- c* for all labels
cs=lambda s:Q(3,4)*qb(f,s)
worst=max((Q(C(s),1)/24/cs(s)**2,s) for s in((p,q) for p in range(26) for q in range(26)) if s!=one)
print('c*: largest (C(s)/24)/c*(s)^2 over p,q<=25 (must be <=1):',float(worst[0]),worst[1])
assert worst[0]<=1
P=25;assert P*P-23*P-50>=0      # tail P=p+1>=Q=q+1, P>=25: P^2+PQ+7Q^2-24P-12Q-45>=0
br=0
for s in ((1,0),(1,1),(2,0),(2,1),(3,0),(2,2)):
    m=max((qb(r,s)/C(r),r) for r in((p,q) for p in range(7) for q in range(7)) if r!=one);assert m[0]==cs(s);br+=1
print('c*(3),c*(8),c*(6) =',cs(f),cs((1,1)),cs((2,0)),'; brute maximum agrees for',br,'labels')
# ---- geometry on Z^3, by enumeration
def links(F):
    x,i,j=F;a=list(x);a[i]+=1;c=list(x);c[j]+=1;return frozenset({(x,i),(tuple(a),j),(tuple(c),i),(x,j)})
faces=[(x,i,j) for x in itertools.product(range(-2,3),repeat=3) for i,j in((0,1),(0,2),(1,2))]
L={F:links(F) for F in faces};e0=((0,0,0),0);f0=((0,0,0),0,1)
on=[F for F in faces if e0 in L[F]];nb=[F for F in faces if F!=f0 and L[F]&L[f0]]
geo=dict(faces_per_link=len(on),neighbours=len(nb),shared=sorted({len(L[F]&L[f0]) for F in nb}),fans_per_link=math.comb(len(on),3))
# third faces against an ordered pair (f0,g): number of (h, outer link) with h not f0,g ; and with h=g or f0 ; and shared link
cnt=defaultdict(int)
for g in nb:
    sh=L[f0]&L[g]
    for h in faces:
        for l in L[h]&(L[f0]|L[g]):
            cnt[('own' if h in(f0,g) else 'third','shared' if l in sh else 'outer')]+=1
print('geometry',geo,dict(cnt))
assert geo==dict(faces_per_link=4,neighbours=12,shared=[1],fans_per_link=4)
assert cnt[('third','outer')]==12*18 and cnt[('own','outer')]==12*6 and cnt[('third','shared')]==12*2 and cnt[('own','shared')]==12*2
# ---- second order. pairs and same face
T2=[]
for s in(f,fb):
    for z,m in tens(f,s).items():
        D=abs(C(f)+C(s)-C(z))/2
        T2.append(('adj',12,2*Q(81,4)*Q(dim(z),9)*D,[f]*6+([z] if z!=one else [])))
        if z!=one: T2.append(('same',1,2*Q(1,4)*4*D*dim(z)**2,[z]*4))
th2=E2=Q(0);n=defaultdict(Q);NN={}
for k,c,s,l in T2:
    X=sum(map(C,l));th2+=c*s;NN[k,l[-1] if len(l)!=6 else one]=s/X
    E2+=c*s/X*sum(map(cs,l))
    for r in l: n[min(r,bar(r))]+=c*s/X
print('theta2',th2,'E2',E2,'label weights per link',{str(k):str(v) for k,v in n.items()})
assert th2==Q(1252,3) and E2==Q(91247,1122)
S4b=E2*th2;S4=sum(n[r]*n[s]*qb(r,s) for r in n for s in n)
print('S4 builder',S4b,float(S4b),' S4 with exact qbar',S4,float(S4))
assert sum(C(r)*v for r,v in n.items())==th2
# ---- S3 of part B
p2=lambda s,drop:sum(Q(dim(z),3*dim(s))**2*abs(C(e)+C(s)-C(z))/2 for e in(f,fb) for z in tens(e,s) if not(drop and z==one))/2
S3B=Q(0);parts=defaultdict(Q)
for k,c,s,l in T2:
    N=c*s/sum(map(C,l))
    if k=='adj':
        parts['third outer']+=2*9*N*18*qb(f,f)
        parts['fan']+=2*9*N*2*(qb(f,l[6]) if len(l)>6 else 0)
        parts['pair']+=2*9*N*2*((qb(f,l[6]) if len(l)>6 else 0)+3*p2(f,False))
    else:
        parts['pair']+=2*9*N*4*3*qb(f,l[0]);parts['fff']+=2*9*N*4*p2(l[0],True)
S3B=sum(parts.values());print('S3 B',S3B,float(S3B),{k:float(v) for k,v in parts.items()})
assert S3B==Q(27304316,3927)
# ---- third order, exact. slots with reps +1=3,-1=3bar ; Delta_ij=-t_i.t_j as rational 27x27
idx=list(itertools.product(range(3),repeat=3))
def Del(i,j,ei,ej):
    M=np.full((27,27),Q(0),object);k=3-i-j
    for a,u in enumerate(idx):
        for c,v in enumerate(idx):
            if u[k]!=v[k]: continue
            x=Q(0)
            if u[i]==v[i] and u[j]==v[j]: x+=Q(ei*ej,6)
            if ei*ej==1 and u[i]==v[j] and u[j]==v[i]: x-=Q(1,2)
            if ei*ej==-1 and u[i]==u[j] and v[i]==v[j]: x+=Q(1,2)
            M[a,c]=x
    return M
I=np.full((27,27),Q(0),object)
for a in range(27): I[a,a]=Q(1)
rep=lambda e:f if e==1 else fb
def proj(Cas,labs):       # spectral projectors of a Casimir matrix, conjugate-degenerate labels cannot meet here (triality)
    vals={z:C(z) for z in labs};assert len(set(vals.values()))==len(vals)
    o={}
    for z in vals:
        M=I
        for y in vals:
            if y!=z: M=M.dot(Cas-I*vals[y])/(vals[z]-vals[y])
        o[z]=M
    assert (sum(o.values())==I).all();return o
tr=lambda M:sum(M[a,a] for a in range(27));tr2=lambda A,B:(A*B.T).sum()
fan=[];fanlo=0;pairc=defaultdict(Q);fffc=defaultdict(Q)
for e in itertools.product((1,-1),repeat=3):
    D={(i,j):Del(i,j,e[i],e[j]) for i,j in((0,1),(0,2),(1,2))};d=lambda i,j:D[min(i,j),max(i,j)]
    tot=I*4-2*(D[0,1]+D[0,2]+D[1,2])
    zs=set()
    for y in tens(rep(e[0]),rep(e[1])): zs|=set(tens(y,rep(e[2])))
    PZ=proj(tot,zs)
    PP={(i,j):proj(I*Q(8,3)-2*D[i,j],list(tens(rep(e[i]),rep(e[j])))) for i,j in D}
    val=lambda y:(Q(8,3)-C(y))/2
    for (i,j) in D: assert (sum(val(y)*M for y,M in PP[i,j].items())==D[i,j]).all()
    # fan: three faces on one link
    O=0
    for i,j,k in((0,1,2),(0,2,1),(1,2,0)):
        Y=sum(4*val(y)/(8+C(y))*M for y,M in PP[i,j].items());O=O+(d(i,k)+d(j,k)).dot(Y)
    assert (O==O.T).all()
    O2=O.dot(O)
    for z,M in PZ.items():
        m=tr(M)/dim(z);t1=tr2(O,M)/dim(z);t2=tr2(O2,M)/dim(z);assert m in(1,2)
        det=(t1*t1-t2)/2 if m==2 else Q(0)
        if m==1: assert t2==t1*t1
        sq=t2+2*abs(det);w=Q(729,8*27)*dim(z)
        fan.append((e,z,int(m),w,sq,t1,det))
    # f,f,f : 4 links everywhere, class functions
    Y=sum(val(y)/C(y)*M for y,M in PP[0,1].items() if y!=one)
    O=2*4*(d(0,2)+d(1,2)).dot(Y)
    for z,M in PZ.items():
        if z!=one: fffc[z]+=Q(1,8)*tr2(O,M)/dim(z)
    # f,f,g : slots 0,1 on f, slot 2 on g
    YB=sum(val(y)/(8+C(y))*M for y,M in PP[0,2].items())
    for r,Mr in PP[0,1].items():
        for z in tens(r,rep(e[2])):
            Mz=PZ[z];Prz=Mr.dot(Mz);m=tr(Prz)/dim(z);assert m==1
            o=Q(0)
            if r!=one: o+=2*tr2((d(0,2)+d(1,2)),Prz)/dim(z)*val(r)/C(r)       # Y=(f,f), h=g
            o+=4*tr2((3*val(r)*I+d(0,1)+d(1,2)).dot(YB),Prz)/dim(z)          # Y=(f,g)+(g,f), h=f
            pairc[r,rep(e[2]),z]+=o/8;pairc[rep(e[2]),r,z]+=o/8
FFF=sum(abs(v)*dim(z)**2 for z,v in fffc.items())
PAIR=sum(abs(v)*dim(k[0])*dim(k[1])*dim(k[2]) for k,v in pairc.items())
def sqrt_up(x,K=10**12): v=math.isqrt(x.numerator*K*K//x.denominator)+1;return Q(v,K)
def ratroot(x):
    a,c=math.isqrt(x.numerator),math.isqrt(x.denominator);return Q(a,c) if a*a==x.numerator and c*c==x.denominator else None
FANrat=Q(0);irr=defaultdict(Q)
for e,z,m,w,sq,t1,det in fan:
    r=ratroot(sq)
    if r is not None: FANrat+=w*r
    else: irr[sq]+=w
FANup=FANrat+sum(w*sqrt_up(x) for x,w in irr.items())
print('fff',FFF,float(FFF));print('pair',PAIR,float(PAIR))
print('fan = ',FANrat,'+',[(str(w),'sqrt',str(x)) for x,w in irr.items()],'<=',float(FANup))
S3C=parts['third outer']+FFF+6*PAIR+4*FANup
print('S3 C upper',float(S3C),' third outer',parts['third outer'],float(parts['third outer']))
# diagnosis: the same sums with labels (p,q), p+q>=3, thrown away
low=lambda z:sum(z)<=2
print('if labels with p+q>=3 are dropped: fff',float(sum(abs(v)*dim(z)**2 for z,v in fffc.items() if low(z))),' pair',float(sum(abs(v)*dim(k[0])*dim(k[1])*dim(k[2]) for k,v in pairc.items() if all(map(low,k)))))
# fff again by characters only: dF.dG = (F CG + G CF - C(FG))/2, C = 4 C(r)
def mul(A,B):
    o=defaultdict(Q)
    for r,x in A.items():
        for y,w in B.items():
            for z,m in tens(r,y).items(): o[z]+=m*x*w
    return o
Cc=lambda A:{r:4*C(r)*x for r,x in A.items()}
def grad(A,B):
    o=defaultdict(Q)
    for X,sg in((mul(A,Cc(B)),1),(mul(Cc(A),B),1),(Cc(mul(A,B)),-1)):
        for z,x in X.items(): o[z]+=sg*x/2
    return {z:x for z,x in o.items() if x and z!=one}
S1={f:Q(1,2),fb:Q(1,2)};ss=grad(S1,S1);t2={z:x/(4*C(z)) for z,x in ss.items()};s3={z:2*x for z,x in grad(S1,t2).items()}
chk=sum(abs(x)*dim(z)**2 for z,x in s3.items());print('fff by characters',chk,{str(z):str(x) for z,x in s3.items()});assert chk==FFF
assert sum(abs(x)*dim(z)**2 for z,x in ss.items())==Q(172,3)
S3up=Q(math.ceil(S3C))
def disc(l,s3,s4):
    B=3*l/16;LL=20*B+2*E2*B*B
    if s3==0: return 1-Q(15,2)*l
    return (1-LL)**2-4*b*(s3*B**3+s4*B**4) if LL<1 else Q(-1)
def rdn(x,k=10**6): y=Q(256,9)*x*k*k;return math.isqrt(y.numerator//y.denominator)/k
res={}
for nm,s3,s4 in(('A',Q(0),Q(0)),('claimed C (wrong S3)',Q(5778),S4b),('B',S3B,S4b),('C',S3up,S4b),('C, exact constants',S3C,S4b),('C+, exact qbar in S4',S3up,S4),):
    lo,hi=0,3*10**7
    while hi-lo>1:
        m=(lo+hi)//2
        if disc(Q(m,10**8),s3,s4)>=0: lo=m
        else: hi=m
    fl={t:rdn(disc(Q(t),s3,s4)) for t in('0.0416666','0.0666','0.0779','0.1','0.12','0.133','0.14','0.142','0.145') if disc(Q(t),s3,s4)>0}
    res[nm]=dict(lam=lo/1e8,floors=fl);print(nm,lo/1e8,fl)
json.dump(dict(theta2=str(th2),E2=str(E2),S3B=str(S3B),S4b=str(S4b),S4=str(S4),FFF=str(FFF),PAIR=str(PAIR),fan_rational=str(FANrat),fan_irr=[(str(w),str(x)) for x,w in irr.items()],fan_up=float(FANup),third_outer=str(parts['third outer']),S3C=float(S3C),res=res,
  pair_blocks={str(k):str(v) for k,v in pairc.items()},fan_blocks=[[str(y) for y in x] for x in fan]),open('k1.json','w'),indent=1)
