# SCRIPT: d2_tilt.py
# Tilted doors. Claim to break: best smooth field is w1^x, x=2beta/pi, w1=(1-cn)/sn, energy exactly 4 beta.
# Frame: third axis = normal to both door axes. Half turn about equatorial axis at angle a: w -> e^{2ia}/w.
exec(open('../r2_doors/d0_engine.py').read())
from scipy.special import ellipj,ellipk
m=.5;K=ellipk(m)
def cj(z):
    s,c,d,_=ellipj(z.real,m);s1,c1,d1,_=ellipj(z.imag,1-m);D=c1**2+m*s**2*s1**2
    return (s*d1+1j*c*d*s1*c1)/D,(c*c1-1j*s*d*s1*d1)/D
def w1(L):
    a=(np.arange(L)+.5)/L*2*K;z=a[:,None]+1j*a[None,:];s,c=cj(z);return ((1-c)/s)
def vec(w):
    q=1+abs(w)**2;return np.stack([2*w.real/q,2*w.imag/q,(1-abs(w)**2)/q],-1).reshape(-1,3)
print('arg of w1 stays in [0,90]:',np.degrees(np.angle(w1(40))).min(),np.degrees(np.angle(w1(40))).max())
for deg in (90,80,70,60,45,30,20,10):
    b=np.radians(deg);x=deg/90
    A=half([np.cos(b),np.sin(b),0]);B=half([1,0,0])  # crossing 2K: angle beta ; crossing 2iK': angle 0
    row=[]
    for L in (8,16,32,64):
        g=sheet('square',L,L,A,B);n=vec(w1(L)**x);E0=.5*n.ravel()@(K_of(g)@n.ravel())
        E,v,gr=relax(g,n);E2=min(q[0] for q in floor(g,3,1)) if L<=16 else np.nan
        t=ticks(g,v,3) if L<=32 else [np.nan]
        row.append((L,round(E0,5),round(E,5),round(E2,5),round(abs(v[0,2]),4),'wL',np.round(L*np.sqrt(np.maximum(t,0)),4)))
    print(deg,'4beta=%.5f'%(4*b));[print('   L, sampled, relaxed from it, wild starts, pole share at corner, slow ticks:',r) for r in row]
    d=[4*b-r[1] for r in row];print('   log2 ratios of (4beta-sampled):',[round(np.log2(abs(d[i]/d[i+1])),3) for i in range(3)],' 2x=%.3f'%(2*x),flush=True)
