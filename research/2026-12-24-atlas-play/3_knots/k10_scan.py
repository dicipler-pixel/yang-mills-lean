# SCRIPT: K10_SCAN
# T slides from 3 (figure-eight) to 1 (trefoil) in n steps. Phase kept at the wall T=2; ladder started deep in the gap.
import numpy as np, math
from mpmath import mp, mpf
mp.dps=30
def th(T): return math.acos(T/2) if T<2 else 0.
def phase(n,which):
    T=[mpf(3)-mpf(2)*k/n for k in range(n+1)]   # T_k couples t[k-1],t[k],t[k+1]
    if which=='grow':
        a,b=mpf(1),mpf(3)
        for t in T: a,b=b,t*b-a
        big=None
    # tail solution at T=1: t_j=A cos(j*pi/3+phi); b at index m+1, a at m where m=n; recover phase of b
    c=math.pi/3; A=float(a/max(abs(a),abs(b)));B=float(b/max(abs(a),abs(b)))
    # a=cos(x), b=cos(x+c)
    x=math.atan2((A*math.cos(c)-B)/math.sin(c),A)
    # WKB phase at index m: sum over half-weighted steps
    ks=np.arange(n+1); t=np.array([th(3-2*k/n) for k in ks]); 
    # integral of theta dk from wall k=n/2 to n exactly: n/2*int_0^1 acos(1-u/2)du
    from scipy.integrate import quad
    I=n/2*quad(lambda u:math.acos(1-u/2),0,1)[0]
    return I,x
for n in (20,100,1000,10000,40000):
    I,x=phase(n,'grow'); d=((x-I)/math.pi)%1
    print(n,'phase left at wall / pi (mod 1): %.5f'%d)
print('there and back: T dips below 2, T_k=2+e(x^2)-E, count bound rungs: quantised at (j+1/2)')
for e in (1e-3,1e-4,1e-5):
    # t'' = (s x^2 - E) t : allowed E where ladder dies on both sides, E/sqrt(s)=2j+1
    N=int(12/e**.25); k=np.arange(-N,N+1)
    d=2+e*k*k; from scipy.linalg import eigh_tridiagonal
    w=eigh_tridiagonal(d,-np.ones(2*N),select='i',select_range=(0,3))[0]
    print(e,'phase between the walls / pi =',np.round(w/math.sqrt(e)/2,5))
