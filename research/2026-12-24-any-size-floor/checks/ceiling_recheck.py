# SCRIPT: round2_recheck -- referee's own code; nothing imported from A or E.
# KILL (fixed before the run): any printed ceiling of A below my value; any floor above mine; any fraction of the by-product
# different from mine; one- or two-square gap outside [floor, ceiling]; E's table entry on the wrong side; sup|grad Re tr U|^2 > 1.033.
import numpy as np, heapq, math
from fractions import Fraction as F
ok=lambda b:'ok' if b else '**KILL**'
# ---------- by-product from spins (all exact)
def cas(j): return j*(j+1)
def q(r,s):
    z=abs(r-s);t=F(0)
    while z<=r+s: t+=F(2*z+1)/((2*r+1)*(2*s+1))*abs((cas(z)-cas(r)-cas(s))/2); z+=1
    return t
h=F(1,2);o=F(1)
faces=[(x,y,z,a) for x in range(-2,3) for y in range(-2,3) for z in range(-2,3) for a in range(3)]
def links(f):
    p=f[:3];a,b=[i for i in range(3) if i!=f[3]];u=lambda p,i:tuple(p[k]+(k==i) for k in range(3))
    return {(p,a),(p,b),(u(p,a),b),(u(p,b),a)}
f0=(0,0,0,2);L0=links(f0);nb=[links(g) for g in faces if g!=f0 and links(g)&L0]
assert len(nb)==12 and all(len(l&L0)==1 and len(l|L0)==7 for l in nb)
n={h:F(0),o:F(0)}                       # norm sums per link = per face
for z in (F(0),o):                      # 6 unordered pairs per face; 2 grad.grad
    nz=2*q(h,h)*0+2*F(2*z+1,4)*abs((cas(z)-2*cas(h))/2)*16; C=6*cas(h)+cas(z)
    n[h]+=6*6*nz/C
    if z: n[z]+=6*nz/C
n[o]+=4*F(9)/(4*cas(o))                  # one face: 4-K^2=3-chi_1, norm 9
cstar={s:max(q(F(k,2),s)/cas(F(k,2)) for k in range(1,60)) for s in n}
E2=sum(cstar[s]*n[s] for s in n); S3=2*16*sum(q(h,s)*n[s] for s in n); S4=sum(q(r,s)*n[r]*n[s] for r in n for s in n)
print('n',n[h],n[o],'c*',cstar[h],cstar[o],'E2',E2,'S3',S3,'S4',S4, ok((E2,S3,S4)==(F(644,13),F(15456,13),F(1241685,338))))
b=max(q(F(i,2),F(j,2))/(cas(F(i,2))*cas(F(j,2))) for i in range(1,30) for j in range(1,30)); print('label lemma b',b)
def Dx(l,sgn=1): B=F(l)/3; L=2*cstar[h]*16*B+2*E2*B*B; return (1-L)**2-4*b*(S3*B**3+S4*B**4),L
for l in ('0.099747','0.099748'): d,L=Dx(F(l)); print('exact D sign at',l,d>0,'L',float(L),float(d))
def ext2(l): d,L=Dx(F(repr(l)) if not isinstance(l,F) else l); return float(d),(1-float(L)-math.sqrt(d))/(2*float(b))
# ---------- SU(2) theorem 2, certified over chi0 by |d log R/d chi0| <= 16 t
xg,wg=np.polynomial.legendre.leggauss(64)
def R(t,c):
    I=np.zeros(3)
    for u,v in((0,c),(c,np.pi)):
        x=(u+v)/2+(v-u)/2*xg;w=(v-u)/2*wg*np.sin(x)**2*np.exp(-4*t*abs(x-c));K=2*np.cos(x);I+=[w.sum(),w@K,w@K**2]
    m,k=I[1]/I[0],I[2]/I[0];return (1-k/4)/(k-m*m)
def cert(t,target):                      # is 4R<=target for every chi0 (symmetric: [0,pi/2])?
    st=[(0.,np.pi/2)];cnt=0
    while st:
        u,v=st.pop();cnt+=1;r=4*R(t,(u+v)/2)
        if r>target: return False,cnt
        if r*np.exp(16*t*(v-u)/2)>target:
            if cnt>200000: return None,cnt
            st+=[(u,(u+v)/2),((u+v)/2,v)]
    return True,cnt
def one(l,n=80): J=np.arange(n)/2;w=np.linalg.eigvalsh(np.diag(4*J*(J+1)+2*l)-l*(np.eye(n,k=1)+np.eye(n,k=-1)));return w[1]-w[0]
fc=math.factorial
def six(a,b,c,d,e,f):                    # arguments doubled
    def D(a,b,c):
        if (a+b+c)%2 or c>a+b or c<abs(a-b): return 0
        return fc((a+b-c)//2)*fc((a-b+c)//2)*fc((b+c-a)//2)/fc((a+b+c)//2+1)
    p=D(a,b,c)*D(a,e,f)*D(d,b,f)*D(d,e,c)
    if p==0: return 0.
    s=0
    for z in range(max(a+b+c,a+e+f,d+b+f,d+e+c)//2,min(a+b+d+e,b+c+e+f,a+c+d+f)//2+1):
        s+=(-1)**z*fc(z+1)/np.prod([float(fc(y)) for y in(z-(a+b+c)//2,z-(a+e+f)//2,z-(d+b+f)//2,z-(d+e+c)//2,(a+b+d+e)//2-z,(b+c+e+f)//2-z,(a+c+d+f)//2-z)])
    return math.sqrt(p)*s
M=9;st=[(a,b_,z) for a in range(M) for b_ in range(M) for z in range(abs(a-b_),a+b_+1,2) if z<M+3];ix={s:i for i,s in enumerate(st)}
P1=np.zeros((len(st),)*2);P2=P1.copy()
for (a,c,z),i in ix.items():
    for da in(-1,1):
        for dz in(-1,1):
            for tgt,PP,x,y in(((a+da,c,z+dz),P1,a,c),((a,c+da,z+dz),P2,c,a)):
                if tgt in ix: k=ix[tgt];PP[i,k]=math.sqrt((x+1)*(x+da+1)*(z+1)*(z+dz+1))*six(x,z,y,z+dz,x+da,1)**2
low=[i for i,s in enumerate(st) if max(s)<5]; print('two-square basis',len(st),'commutator',abs((P1@P2-P2@P1)[np.ix_(low,low)]).max(),'trU norm',np.linalg.norm(P1,2))
E=np.diag([(3*a*(a+2)+3*c*(c+2)+z*(z+2))/4 for a,c,z in st])
def two(l): w=np.linalg.eigvalsh(E+l*(4*np.eye(len(st))-P1-P2));return w[1]-w[0]
A2={.01:(2.836,3.073),.02:(2.665,3.157),.03:(2.484,3.255),.05:(2.084,3.511),.07:(1.601,3.909),.09375:(.713,4.991),.099747:(.006,6.325)}
for l,(fl,ce) in A2.items():
    d,rho=ext2(l);B=l/3;t=4*B+B*B*(float(n[h])/2**.5+float(n[o]))+2*2**.5/3*rho
    g=np.linspace(0,np.pi,401);v=[4*R(t,c) for c in g];c=cert(t,ce)
    print('SU2 %.6f floor %.5f t %.5f ceil %.5f at %.3fpi cert<=%.3f %s | gaps %.5f %.5f %s'%(l,3*d**.5,t,max(v),g[np.argmax(v)]/np.pi,ce,c,one(l),two(l),ok(fl<=3*d**.5 and max(v)<=ce and fl<=min(one(l),two(l)) and max(one(l),two(l))<=ce and c[0])))
# ---------- SU(3)
G=2400;a=np.arange(G)*2*np.pi/G;m=0
for k in range(G):
    s=np.array([np.full(G,np.sin(a[k])),np.sin(a),np.sin(-a[k]-a)]);m=max(m,(.5*((s**2).sum(0)-s.sum(0)**2/3)).max())
cb=m+.5*9*2*(np.pi/G)**2;print('sup |grad Re tr U|^2 SU3 in [%.6f, %.6f] (Hessian bound 9)'%(m,cb),ok(cb<1.033))
A3={.01:(5.130,5.412),.025:(4.812,5.561),.05:(4.241,5.921),.08:(3.459,6.646),.1:(2.841,7.465),.12:(2.072,8.903),2/15:(1.356,10.817),.1435416:(.016,16.719)}
def g3(l,n=16):
    I={(p,r):i for i,(p,r) in enumerate((p,r) for p in range(n) for r in range(n))};H=np.zeros((n*n,)*2)
    for (p,r),i in I.items():
        H[i,i]=4*(p*p+r*r+p*r+3*p+3*r)/3+3*l
        for dp,dr in((1,0),(-1,1),(0,-1),(-1,0),(1,-1),(0,1)):
            k=I.get((p+dp,r+dr))
            if k is not None:H[i,k]-=l/2
    w=np.linalg.eigvalsh(H);return w[1]-w[0]
for l,(fl,ce) in A3.items():
    B=3*l/16;bb=5/24;L=20*B+2*91247/1122*B*B;d=(1-L)**2-4*bb*(25240616/3927*B**3+82986854996/2622675*B**4);rho=(1-L-d**.5)/2/bb
    t=4*B*1.033**.5+B*B*(44964/187/2**.5+1422/85*(8/3)**.5+1352/99)+3*2**.5/8*rho;c=4*(t+(4/3+t*t)**.5)**2
    th=9*l+1252/3*B*B+rho;y=th*.75;gpt=16/3*(y+(1+y*y)**.5)**2;s=max(0,1-7.5*l)**.5;y=1.8*(1-s);gs=16/3*(y+(1+y*y)**.5)**2
    print('SU3 %.6f floor %.5f ceil %.5f one-square %.5f %s | GPT extended %.4f simple %.4f'%(l,16/3*d**.5,c,g3(l),ok(fl<=16/3*d**.5 and c<=ce and fl<=g3(l)<=ce),gpt,gs))
T={2:[3.070,3.198,3.316,3.509,4.070,4.755,6.511],3:[5.444,5.685,5.939,6.401,7.995,10.337,17.783],4:[7.667,8.091,8.584,9.555,13.362,19.786,43.648],5:[9.798,10.360,11.053,12.476,18.409,29.082,71.328],8:[16.044,17.099,18.541,21.720,36.631,66.866,199.256]}
for N,row in T.items():
    CF=(N*N-1)/2/N;bb=(N+2)/(N*(N*N-1));kap=2**.5*N/(N*N-1) if N<4 else 2/N;my=[];gp=[]
    for x,e in zip((.1,.25,.36,.5,.75,.9,1),row):
        th=(1-(1-x)**.5)/2/bb;ml=2*x*(N*N-1)/(2*N*(N+2));t=ml*{2:1,3:1.033**.5}.get(N,(N/2)**.5)/4/CF+kap*(th-ml*N*N/4)
        my.append(max(4*R(t,c) for c in np.linspace(0,np.pi,401)) if N==2 else 4*(t+(CF+t*t)**.5)**2);y=th/CF;gp.append(4*CF*(y+(1+y*y)**.5)**2)
        if N==2: assert cert(t,e)[0],(x,e)
    print('N',N,[round(v,4) for v in my],ok(all(m<=e+1e-9 and e-m<1.01e-3 for m,e in zip(my,row))),'GPT',[round(v,2) for v in gp])
# ---------- theorem 3
X=np.linspace(0,np.pi,4001)[1:-1];jj=np.arange(400)/2
def Q2(l,m=4):
    best=9e99
    for tau in np.geomspace(.1,50,500):
        w=(2*jj+1)*np.exp(-jj*(jj+1)*tau);mx=(w*(2*jj+1)).sum();mn=(w*(2*jj+1)*(-1)**(2*jj)).sum()
        if mn>1e-8*mx: best=min(best,math.exp(4*m*l*tau)*mx/mn)
    return best
print('Thm3 SU2 4Q^2',[(l,float('%.4g'%(4*Q2(l)**2))) for l in(.001,.01,.09375,.3)])
# ---------- E's written-out formula
for x,f,c in((.001,2.9985,3.000014),(.01,2.984962,3.001364),(.05,2.924038,3.035685),(.1,2.846050,3.154642),(.2,2.683282,3.807572)):
    e=(1-x)**-.5-1-x/2;l=3*x/32;v=(3+9*e)/(1-9*e-(2*l/3+4*e)**2);print('E',x,'%.8f %.8f'%(3*(1-x)**.5,v),'floor',ok(f<=3*(1-x)**.5),'ceil',ok(c>=v),'gaps ok',max(one(l),two(l))<=v,'| exact S1 num needs <chi1>>=-9e')
e=lambda x:(1-x)**-.5-1-x/2;xs=np.linspace(.01,.4,40000);v=[1-9*e(x)-(x/16+4*e(x))**2 for x in xs];print('denominator positive below x=',xs[np.argmax(np.array(v)<=0)])
dif=[(3+9*e(x))/(1-9*e(x)-(x/16+4*e(x))**2)-3*(2-(1-x)**.5) for x in xs];print('beats band ceiling below x=',xs[np.argmax(np.array(dif)>0)])
# E lemma on one square: exact <K>,<chi1> series vs c_k x^k bound (series by finite differences of exact vacuum)
for x in(.1,.36,.9):
    for lc,m in((3/16,1),(3/32,1)):
        l=x*lc;n_=60;J=np.arange(n_)/2;H=np.diag(4*J*(J+1)+2*l)-l*(np.eye(n_,k=1)+np.eye(n_,k=-1));w,V=np.linalg.eigh(H);p=V[:,0];K=(np.eye(n_,k=1)+np.eye(n_,k=-1))
        a=p@K@p;k2=p@K@K@p-1;print('lemma',x,lc,'|<K>-2l/3| %.2e<=%.2e  |chi1| %.2e<=%.2e'%(abs(a-2*l/3),4*e(x),abs(k2),9*e(x)),ok(abs(a-2*l/3)<=4*e(x) and abs(k2)<=9*e(x)))
