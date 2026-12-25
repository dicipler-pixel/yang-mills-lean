# SCRIPT: 02_LINGER
# Chain of N walls (offsets t_j) with N-1 seams (hidden angles phi_j).
# D_j = 2 d(phase of transmitted wave)/d phi_j : how long the carrier lingers at seam j (free crossing = 1).
# Claim to test: D_j = T * (1/T_left + 1/T_right - 1) = T * (cosh tau_left + cosh tau_right)/2
# WHY: finite differences know nothing of the formula. It is a separate road to D_j.
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(7)
def B(t): return np.array([[np.cosh(t/2), np.sinh(t/2)],[np.sinh(t/2), np.cosh(t/2)]], complex)
def R(p): return np.diag([np.exp(1j*p/2), np.exp(-1j*p/2)])
def prod(ts, ph):
    M = B(ts[0])
    for t,p in zip(ts[1:], ph): M = M @ R(p) @ B(t)
    return M
def off(M): return 2*np.arcsinh(abs(M[0,1]))
def seams(ts, ph):
    n=len(ph); L=[off(prod(ts[:j+1], ph[:j])) for j in range(n)]; Rr=[off(prod(ts[j+1:], ph[j+1:])) for j in range(n)]
    T = 1/abs(prod(ts,ph)[1,1])**2
    return T, np.array(L), np.array(Rr)
worst=0
for k in range(300):
    n=rng.integers(1,9); ts=rng.uniform(0,2,n+1); ph=rng.uniform(0,2*np.pi,n)
    T,L,Rr=seams(ts,ph); form=T*(np.cosh(L)+np.cosh(Rr))/2
    for j in range(n):
        h=1e-6; p1=ph.copy();p1[j]+=h;p2=ph.copy();p2[j]-=h
        num=2*np.angle(prod(ts,p2)[1,1]/prod(ts,p1)[1,1])/(2*h)
        worst=max(worst,abs(num-form[j])/max(1,form[j]))
print('linger formula, 300 random chains, worst relative gap (finite difference floor ~1e-9):', worst)
print('--- one seam between two equal walls of offset A: T, D, T/D and sech A')
for A in (1.,3.,5.):
    for f in (0,0.3,1.0,np.pi):
        # resonance sits at phi = pi in this convention; f is the angle away from it
        T,L,Rr=seams([A,A],[np.pi+f]); D=(T*(np.cosh(L)+np.cosh(Rr))/2)[0]
        print('A=%.0f away=%.2f T=%.6f D=%.6f T/D=%.8f sech A=%.8f | sinh(tau/2)=%.6f sinhA*sin(f/2)=%.6f'%(A,f,T,D,T/D,1/np.cosh(A), np.sqrt(1/T-1), np.sinh(A)*np.sin(f/2)))
print('--- the same total wall offset, cut in N slabs, every hidden angle set right, T = 1 demanded')
# With T = 1 the walk of partial chains is a closed polygon in the Smith disk (steps a), and D = sum cosh(distance from start).
# The distances d_j only need |d_j - d_j+1| <= a <= d_j + d_j+1 : straight-line walls, convex cost, so the minimum found is the minimum.
def build(ds,a):
    # rebuild the hidden angles from the distances, then measure T and D with no use of the formula
    P=[0j]; ang=0
    for j in range(len(ds)-1):
        x,y=ds[j],ds[j+1]
        if x>1e-12 and y>1e-12:
            ca=(np.cosh(x)*np.cosh(y)-np.cosh(a))/(np.sinh(x)*np.sinh(y)); ang+=np.arccos(np.clip(ca,-1,1))
        P.append(np.tanh(y/2)*np.exp(1j*ang))
    M=np.eye(2,dtype=complex); ph=[]
    for j in range(len(P)-1):
        A,Bb,C,Dd=M.ravel(); w=P[j+1]; z=(Dd*w-Bb)/(-C*w+A); f=np.angle(z); ph.append(f); M=M@R(f)@B(a)
    ph=np.array(ph[1:]); ts=np.full(len(ds)-1,a); T=1/abs(prod(ts,ph)[1,1])**2; D=0
    for j in range(len(ph)):
        h=1e-6; p1=ph.copy();p1[j]+=h;p2=ph.copy();p2[j]-=h
        D+=2*np.angle(prod(ts,p2)[1,1]/prod(ts,p1)[1,1])/(2*h)
    return T,D
for Ltot in (6.,10.,20.):
    for N in (2,3,4,5,6,8,10,16,20,40):
        a=Ltot/N; n=N-1
        cons=[]; full=lambda x: np.r_[0,x,0]
        cons=[dict(type='ineq',fun=lambda x: np.r_[full(x)[1:]+full(x)[:-1]-a, a-np.diff(full(x)), a+np.diff(full(x))])]
        x0=np.r_[a,np.full(max(n-2,0),0.6*a),a][:n] if n>1 else np.array([a])
        s=minimize(lambda x: np.sum(np.cosh(x)-1)/ (np.cosh(a)-1),x0,constraints=cons,method='SLSQP',options=dict(maxiter=2000,ftol=1e-15))
        d=full(s.x); D=np.sum(np.cosh(s.x)); T,Dm=build(d,a)
        print('Ltot=%2.0f N=%2d  least lateness sum=%12.6f  measured D=%12.6f T=%.8f  empty road=%2d  extra=%.5f  L^2/8N=%.5f offsets %s'%(Ltot,N,D,Dm,T,n,D-n,Ltot**2/(8*N),np.round(d[1:7],3)))
