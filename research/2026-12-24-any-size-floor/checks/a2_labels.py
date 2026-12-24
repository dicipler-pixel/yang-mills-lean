# SCRIPT: a2_labels.py
# Label lemma qbar(r,s)<= b C(r)C(s): exact checks and the polynomial tails used in the appendix.
import sympy as sp, itertools
from fractions import Fraction as Fr
N,t=sp.symbols('N t')
def dim(l):
    n=len(l); a=Fr(1)
    for i in range(n):
        for j in range(i+1,n): a*=Fr(l[i]-l[j]+j-i,j-i)
    return a
def cas(l):
    n=len(l); m=sum(l); return Fr(1,2)*(sum(x*(x+n+1-2*(i+1)) for i,x in enumerate(l))-Fr(m*m,n))
def qF(l):   # F tensor l, by adding a box of content c: D=(c-|l|/N)/2
    n=len(l); m=sum(l); tot=Fr(0); one=Fr(0); z0=Fr(0)
    for i in range(n):
        if i==0 or l[i-1]>l[i]:
            z=list(l); z[i]+=1; p=dim(z)/(n*dim(l)); D=Fr(1,2)*(l[i]-i-Fr(m,n)); assert D==(cas(z)-cas(l)-cas([1]+[0]*(n-1)))/2
            tot+=p*abs(D); one+=p; z0+=p*D
    assert one==1 and z0==0; return tot
conj=lambda l:[l[0]-x for x in reversed(l)]
worst=[]
for n in range(2,13):
    b=Fr(n+2,n*(n*n-1)); CF=Fr(n*n-1,2*n); mx=0
    for lev in range(1,{2:9,3:9,4:7,5:6,6:5}.get(n,4)+1):
        for cols in itertools.combinations_with_replacement(range(1,n),lev):
            l=[sum(c>i for c in cols) for i in range(n)]
            r=(qF(l)+qF(conj(l)))/2/(b*CF*cas(l))
            if lev==1 and cols[0] in(1,n-1): assert r==1
            else: assert r<1; mx=max(mx,r)
    print('N',n,'F with any other label, largest ratio',float(mx))
# six families
def fam(al,be,n): return [x-(-(be[0]) if be else 0) for x in list(al)+[0]*(n-len(al)-len(be))+[-x for x in reversed(be)]]
print('six families: b C_F C(s) - qbar')
for al,be in [((2,),()),((1,),(1,)),((2,1),()),((1,),(1,1)),((3,),()),((2,),(1,))]:
    den=48*N**4*(N**2-1)*(N+2); pts=[]
    for n in range(4,20):
        l=fam(al,be,n); v=Fr(n+2,2*n*n)*cas(l)-(qF(l)+qF(conj(l)))/2; pts.append((n,sp.Rational(v.numerator,v.denominator)*den.subs(N,n)))
    P=sp.interpolate(pts[:11],N); assert all(sp.expand(P).subs(N,a)==v for a,v in pts)
    e=sp.factor(P/den); nu=sp.Poly(sp.expand(sp.fraction(e)[0].subs(N,4+t)),t); print(al,be,e,'| N=4+t coeffs',nu.all_coeffs()); assert all(c>0 for c in nu.all_coeffs())
k2=(N**2-1)*(N+2)**2/(4*N**4); s2=2*(N-2)/(N-1); s3=3*(N-3)/(N-1)
for nm,e,n0 in [('kappa2-1/4',k2-sp.Rational(1,4),2),('s2^2 k2-1',s2**2*k2-1,5),('2 s2 k2-1',2*s2*k2-1,4),('(1+s3)k2-1',(1+s3)*k2-1,6),('(2+s2)k2-1',(2+s2)*k2-1,4)]:
    nu,de=sp.fraction(sp.factor(e)); c=sp.Poly(sp.expand(nu.subs(N,n0+t)),t).all_coeffs(); print(nm,sp.factor(e),c); assert all(x>=0 for x in c)
print('control: s2 k2 -1 at N=5 (Cauchy-Schwarz alone, F with L2) =',(s2*k2-1).subs(N,5))
