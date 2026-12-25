# SCRIPT: a5_rulers_light
# Independent checks: knots toy 3 (both rulers) and light toys 2, 3.
import numpy as np, math, random, mpmath as mp
from fractions import Fraction as Fr
random.seed(4);rng=np.random.default_rng(4)
def mul(A,B):return [[A[0][0]*B[0][0]+A[0][1]*B[1][0],A[0][0]*B[0][1]+A[0][1]*B[1][1]],[A[1][0]*B[0][0]+A[1][1]*B[1][0],A[1][0]*B[0][1]+A[1][1]*B[1][1]]]
def prod(T):
    A=[[1,0],[0,1]]
    for t in T:A=mul([[t,-1],[1,0]],A)
    return A
# hand by reading the word in S and U, not by Dedekind sums: letters +1 and -1 (U^2) in the cyclically reduced word
def hand(T):
    w=[]
    def push(x):
        if x=='S':
            if w and w[-1]=='S':w.pop()
            else:w.append('S')
        else:
            if w and w[-1]!='S':
                y=(w.pop()+x)%3
                if y:w.append(y)
            else:w.append(x)
    for t in T:
        push(1)
        for _ in range(t-1):push('S');push(1)
    while len(w)>1:
        a,b=w[0],w[-1]
        if a=='S' and b=='S':w=w[1:-1]
        elif a!='S' and b!='S':
            y=(a+b)%3;w=w[1:-1]
            if y:w.append(y)
        else:break
    if len(w)<=1:return 0
    return sum({1:1,2:-1}.get(x,0) for x in w)
def flips(T):
    A=prod(T);tr=A[0][0]+A[1][1]
    if abs(tr)<=2:return None
    d=math.sqrt(tr*tr-4);l=(tr+math.copysign(d,tr))/2
    a,b,c=A[0][0],A[0][1],A[1][0]
    v=(l-A[1][1],c) if abs(l-A[1][1])>abs(l-a) or b==0 else (b,l-a)
    x,y=map(mp.mpf,v);n=0
    for t in T:
        x,y=t*x-y,x
        n+=(x*y<0)
    return n
bad=0;N=0
for _ in range(4000):
    T=[random.choice([1,1,2,2,3,3,4,5,6]) for _ in range(random.randint(1,9))]
    f=flips(T)
    if f is None:continue
    N+=1;bad+=(sum(T)-3*len(T)!=hand(T)-6*f)
print('ruler T-3 with the hand read off the word: ladders',N,'failures',bad)
print('zero hand is not only T=3: T=(1,6)?',hand([1,6]),' (2,4):',hand([2,4]),' trace',prod([2,4])[0][0]+prod([2,4])[1][1],' (2,2,5):',hand([2,2,5]),' (4,):',hand([4]),'T=6 twice',hand([6,6]))
w=0
for _ in range(300):
    n=random.randint(2,9);T=rng.uniform(-1,5,n);A=np.eye(2)
    for t in T:A=np.array([[t,-1],[1,0]])@A
    tr=np.trace(A)
    if abs(tr)<=2.1:continue
    ev,V=np.linalg.eig(A);v=V[:,np.argmax(abs(ev))].real
    x,y=v;l=0;r=0
    for t in T:
        x,y=t*x-y,x
        s=x/y; l+=t-2; r+= (abs(x)-abs(y))**2/abs(x*y) if s>0 else -(abs(x)+abs(y))**2/abs(x*y)
    w=max(w,abs(l-r)/(1+abs(l)+abs(r)))
print('ruler T-2 worst relative miss',w)
# light toy 2: polynomial M11, exact rational arithmetic; also unequal layer thicknesses
def poly(g,th):
    # transmission amplitude 1/M11; phase w per unit thickness; M11 as polynomial in x=w^2
    a=np.array([1.]);b=np.array([0.])   # (a,b)=first row
    for gi,k in zip(g,th):
        # boost
        a,b=a+gi*b,gi*a+b
        b=np.concatenate([b,np.zeros(len(a)-len(b))]) if len(b)<len(a) else b
        b=np.concatenate([np.zeros(k),b]);a=np.concatenate([a,np.zeros(len(b)-len(a))])
        a,b=(a,b)
    return a
for name,mk in [('equal',lambda n:[1]*n),('unequal 1..4',lambda n:list(rng.integers(1,5,n)))]:
    o=[]
    for _ in range(40):
        n=int(rng.integers(2,16));g=rng.uniform(-.9,.9,n);a=poly(g,mk(n)); rt=np.roots(np.trim_zeros(a[::-1],'f'))
        X=np.exp(2j*np.pi*np.arange(1<<14)/(1<<14));val=np.polyval(a[::-1],X)
        led=-np.log(1-g**2).sum(); o.append((abs(np.mean(2*np.log(abs(val)))) , np.min(abs(rt)) if len(rt) else 9))
    o=np.array(o);print('layers',name,': worst |mean ln|M11 poly|^2| %.2e, smallest root size %.4f (all must be >1)'%(o[:,0].max(),o[:,1].min()))
mp.mp.dps=30
z=mp.nsum(lambda n:2*mp.log(1+1/(2*n*(n-1))),[2,mp.inf]);print('shell ledger',mp.nstr(z,15),'closed',mp.nstr(2*mp.log(2*mp.cosh(mp.pi/2)/mp.pi),15))
def Tshell(M,phi):
    A=np.eye(2,dtype=complex)
    for n in range(2,M+1):
        t=2*math.log(n/(n-1));A=A@np.array([[math.cosh(t/2),math.sinh(t/2)],[math.sinh(t/2),math.cosh(t/2)]])@np.diag([np.exp(-1j*phi),np.exp(1j*phi)])
    return 1/abs(A[0,0])**2
for s in (.5,2.,7.):
    print('shell needle s',s,[round(Tshell(M,s/M)*M*M,6) for M in (500,4000)],'formula',round(4*s*s/(1-2*math.sin(s)*math.cos(s)/s+math.sin(s)**2/s**2),6))
for g in (.5,.8):
    zz=(1+g)/(1-g)
    for n in (6,10):
        def T(ph):
            A=np.eye(2,dtype=complex)
            for s in [g]*n+[-g]*n:A=A@(np.array([[1,s],[s,1]])/math.sqrt(1-g*g))@np.diag([np.exp(-1j*ph),np.exp(1j*ph)])
            return 1/abs(A[0,0])**2
        lo,hi=0,40*g*zz**-n
        for _ in range(80):
            m=(lo+hi)/2
            if T(m)>.5:lo=m
            else:hi=m
        print('out and back g',g,'n',n,'T(0)=%.12f half width/z^-n = %.6f  2g=%.2f'%(T(0),lo*zz**n,2*g))
