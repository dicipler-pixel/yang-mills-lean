# SCRIPT: t5_tilt.py
# Tilt one door axis; the departure from normality of H = D + A; long bow ties.
import sys; sys.path.insert(0,'../8_flow')
from doors import *
C,S=clock_shift(2); 
print('TILT beta between the two half-turn axes: E- floor')
for b in (0,10,20,30,45,60,70,80,85,90):
    t=np.radians(b); B=np.cos(t)*C+np.sin(t)*S
    print(b,[round(min(solve((L,L),2,1,(C,B),seed=s,maxiter=3000,gtol=1e-7)[0] for s in range(3)),4) for L in (4,8,16)],flush=True)
print('BOW TIE of two loops of N edges, doors sz,sx: 2N(1-cos(pi/2N))')
for N in (3,4,6,12,48): print(N,2*N*(1-np.cos(np.pi/2/N)),'times N',2*N*N*(1-np.cos(np.pi/2/N)))
print('NORMALITY of H = D + A on the sheet; D = P (rank one)')
def H(P,doors):
    a,b=P.shape[:2]; h=np.zeros((a*b*2,a*b*2),complex); id=lambda i,j:2*((i%a)*b+j%b)
    for i in range(a):
        for j in range(b):
            u=id(i,j); h[u:u+2,u:u+2]=P[i,j]
            for ax,U in enumerate(doors):
                v=id(i+(ax==0),j+(ax==1)); W=U if (i==a-1 if ax==0 else j==b-1) else np.eye(2)
                h[u:u+2,v:v+2]+=W; h[v:v+2,u:u+2]-=W.conj().T
    return h
for L in (3,4,6,8,12,16):
    e,P=min((solve((L,L),2,1,(C,S),seed=s) for s in range(3)),key=lambda t:t[0]); h=H(P,(C,S)); k=h@h.conj().T-h.conj().T@h
    lam=np.linalg.eigvals(h); dep=np.sum(abs(h)**2)-np.sum(abs(lam)**2)
    print(L,'|[H,H*]|^2/8 = %.6f  E- = %.6f'%(np.sum(abs(k)**2)/8,e),' departure %.5f  per room %.6f'%(dep,dep/L/L),' Re lam range %.4f %.4f'%(lam.real.min(),lam.real.max()))
