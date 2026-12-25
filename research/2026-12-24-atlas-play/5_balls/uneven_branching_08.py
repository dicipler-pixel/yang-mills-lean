# SCRIPT: UNEVEN-BRANCHING-08
# Does the wall read the average branching or the poorest run of it? Each node has q_n lines out, drawn at random. Both ends clamped.
import numpy as np
src=open('../5_balls/steps_signs_03.py').read().split('q=5.; G=')[0]; exec(src)
w=lambda q:np.arcsin((q-1)/(q+1)); rng=np.random.default_rng(8)
for vals,pr in (((2,8),(.1,.9)),((2,8),(.5,.5)),((3,5),(.5,.5)),((1,5),(.1,.9)),((4,4),(1,0))):
    gm=np.exp(np.dot(pr,np.log(vals))); med=[]
    for N in (50,200,800,3200):
        S=np.log(np.where(rng.random((40,N))<pr[0],vals[0],vals[1])); med.append(round(float(np.median(lowest(S,np.e))),5))
    print('branches',vals,'shares',pr,'median slowest swing N=50,200,800,3200:',med,'| wall of the average (geometric %.2f): %.5f | wall of the poorest: %.5f'%(gm,w(gm),w(min(vals))))
# two trees, one line between them (glue two copies): still state between two clamps at infinity, exact share from one cell
def run2(L,rho0,T,M):
    rh=np.zeros(L+2*M); rh[M+L-1:]=rho0; rh[:M]=-rho0; N=L+2*M; R=np.zeros(N); Lf=np.zeros(N); R[M]=1; rh[-1]=0; tau=np.sqrt(1-rh**2); h=[]
    for t in range(T):
        h.append((R[M:M+L]**2+Lf[M:M+L]**2).sum()); nR=np.zeros(N); nL=np.zeros(N)
        nR[1:]=tau[:-1]*R[:-1]+rh[:-1]*Lf[1:]; nL[:-1]=-rh[:-1]*R[:-1]+tau[:-1]*Lf[1:]; R,Lf=nR,nL
    return np.mean(h[-600:])
q=5
for L in (1,2,3,6,40): print('two trees joined by L=%d cells: held %.6f   still part alone L/(L+2/(q-1))^2=%.6f   long limit %.5f'%(L,run2(L,2/3,2400,1205),L/(L+2/(q-1))**2,2/np.pi*w(5)))
